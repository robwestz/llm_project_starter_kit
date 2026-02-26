from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CONTRACTS_DIR = ROOT / "contracts" / "instances"
SCHEMAS_DIR = ROOT / "contracts" / "schemas"

SECURITY_POLICY = ROOT / "security" / "PROMPT_SECURITY_POLICY.md"
REGRESSION_CASES = ROOT / "evals" / "planner_regression_cases.md"
EDGE_REGISTRY = ROOT / "innovation" / "ASYMMETRIC_EDGE_REGISTRY.md"
COUNTERFACTUAL_REVIEW = ROOT / "quality" / "COUNTERFACTUAL_REVIEW.md"
DRIFT_REPORT = ROOT / "quality" / "drift_report.json"
DRIFT_REPORT_SCHEMA = ROOT / "contracts" / "schemas" / "drift_report.schema.json"


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def ensure(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def validate_markdown_sections(path: Path, required_sections: list[str], errors: list[str]) -> None:
    if not path.exists():
        errors.append(f"missing required file: {path.relative_to(ROOT)}")
        return

    try:
        text = path.read_text(encoding="utf-8")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"cannot read markdown file ({path.relative_to(ROOT)}): {exc}")
        return

    for section in required_sections:
        if section not in text:
            errors.append(f"missing required section '{section}' in {path.relative_to(ROOT)}")


def _is_type(value: Any, schema_type: str) -> bool:
    if schema_type == "object":
        return isinstance(value, dict)
    if schema_type == "array":
        return isinstance(value, list)
    if schema_type == "string":
        return isinstance(value, str)
    if schema_type == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if schema_type == "number":
        return (isinstance(value, int) or isinstance(value, float)) and not isinstance(value, bool)
    if schema_type == "boolean":
        return isinstance(value, bool)
    return True


def validate_against_schema(value: Any, schema: dict[str, Any], path: str, errors: list[str]) -> None:
    schema_type = schema.get("type")
    if isinstance(schema_type, str):
        if not _is_type(value, schema_type):
            errors.append(f"{path} expected type '{schema_type}', got '{type(value).__name__}'")
            return

    enum_values = schema.get("enum")
    if isinstance(enum_values, list):
        if value not in enum_values:
            errors.append(f"{path} value '{value}' not in enum {enum_values}")

    if isinstance(value, str):
        min_length = schema.get("minLength")
        if isinstance(min_length, int) and len(value) < min_length:
            errors.append(f"{path} string shorter than minLength {min_length}")
        pattern = schema.get("pattern")
        if isinstance(pattern, str):
            if re.fullmatch(pattern, value) is None:
                errors.append(f"{path} value '{value}' does not match pattern '{pattern}'")

    if isinstance(value, int) and not isinstance(value, bool):
        minimum = schema.get("minimum")
        if isinstance(minimum, (int, float)) and value < minimum:
            errors.append(f"{path} value {value} is below minimum {minimum}")
        maximum = schema.get("maximum")
        if isinstance(maximum, (int, float)) and value > maximum:
            errors.append(f"{path} value {value} is above maximum {maximum}")

    if isinstance(value, list):
        min_items = schema.get("minItems")
        if isinstance(min_items, int) and len(value) < min_items:
            errors.append(f"{path} array shorter than minItems {min_items}")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(value):
                validate_against_schema(item, item_schema, f"{path}[{index}]", errors)

    if isinstance(value, dict):
        required_keys = schema.get("required", [])
        if isinstance(required_keys, list):
            for key in required_keys:
                if isinstance(key, str) and key not in value:
                    errors.append(f"{path} missing required key '{key}'")

        properties = schema.get("properties", {})
        if isinstance(properties, dict):
            for key, prop_schema in properties.items():
                if key in value and isinstance(prop_schema, dict):
                    validate_against_schema(value[key], prop_schema, f"{path}.{key}", errors)

            if schema.get("additionalProperties") is False:
                allowed_keys = set(properties.keys())
                for key in value.keys():
                    if key not in allowed_keys:
                        errors.append(f"{path} has unexpected key '{key}'")


def validate_schema_file(path: Path, errors: list[str]) -> dict[str, Any] | None:
    try:
        payload = load_json(path)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"schema parse error ({path.relative_to(ROOT)}): {exc}")
        return None

    if not isinstance(payload, dict):
        errors.append(f"schema root must be an object: {path.relative_to(ROOT)}")
        return None

    for key in ["$schema", "title", "type"]:
        if key not in payload:
            errors.append(f"schema missing key '{key}': {path.relative_to(ROOT)}")

    if payload.get("type") != "object":
        errors.append(f"schema root type should be object: {path.relative_to(ROOT)}")

    return payload


def validate_semantic_cross_checks(
    goals_contract: dict[str, Any],
    plan_contract: dict[str, Any] | None,
    handoff_contract: dict[str, Any] | None,
    coverage_contract: dict[str, Any] | None,
    stage: str,
    errors: list[str],
) -> tuple[set[str], set[str]]:
    goal_ids: set[str] = set()
    critical_goal_ids: set[str] = set()

    goals = goals_contract.get("goals")
    if not isinstance(goals, list):
        errors.append("goals.contract goals must be a list")
        return goal_ids, critical_goal_ids

    for index, goal in enumerate(goals):
        if not isinstance(goal, dict):
            errors.append(f"goals.contract goals[{index}] must be an object")
            continue
        goal_id = goal.get("id")
        if not isinstance(goal_id, str):
            errors.append(f"goals.contract goals[{index}].id must be a string")
            continue
        if goal_id in goal_ids:
            errors.append(f"duplicate goal id in goals.contract: {goal_id}")
        goal_ids.add(goal_id)
        if goal.get("priority") == "critical":
            critical_goal_ids.add(goal_id)

    if plan_contract is not None:
        plan_goal_links = plan_contract.get("goal_links")
        if isinstance(plan_goal_links, list):
            for goal_id in plan_goal_links:
                if goal_id not in goal_ids:
                    errors.append(f"plan.contract goal_links references unknown goal id: {goal_id}")
        else:
            errors.append("plan.contract goal_links must be a list")

        work_packages = plan_contract.get("work_packages")
        if isinstance(work_packages, list):
            for index, package in enumerate(work_packages):
                if not isinstance(package, dict):
                    continue
                links = package.get("goal_links")
                if isinstance(links, list):
                    for goal_id in links:
                        if goal_id not in goal_ids:
                            errors.append(
                                f"plan.contract work_packages[{index}].goal_links references unknown goal id: {goal_id}"
                            )

    if handoff_contract is not None:
        coverage_rows = handoff_contract.get("goals_covered")
        covered_map: dict[str, str] = {}
        if isinstance(coverage_rows, list):
            for index, row in enumerate(coverage_rows):
                if not isinstance(row, dict):
                    continue
                goal_id = row.get("goal_id")
                status = row.get("status")
                if isinstance(goal_id, str) and goal_id not in goal_ids:
                    errors.append(f"handoff.contract goals_covered[{index}] references unknown goal id: {goal_id}")
                if isinstance(goal_id, str) and isinstance(status, str):
                    covered_map[goal_id] = status

        for critical_goal_id in critical_goal_ids:
            status = covered_map.get(critical_goal_id)
            if status is None:
                errors.append(f"handoff.contract missing critical goal entry: {critical_goal_id}")
            elif status == "missing":
                errors.append(f"critical goal has missing status in handoff.contract: {critical_goal_id}")

    if coverage_contract is not None:
        rows = coverage_contract.get("goal_statuses")
        threshold_percent = coverage_contract.get("threshold_percent")
        tradeoff_approved = coverage_contract.get("tradeoff_approved")
        tradeoff_ref = coverage_contract.get("tradeoff_decision_ref")

        status_map: dict[str, str] = {}
        if isinstance(rows, list):
            for index, row in enumerate(rows):
                if not isinstance(row, dict):
                    continue
                goal_id = row.get("goal_id")
                status = row.get("status")
                if isinstance(goal_id, str):
                    if goal_id in status_map:
                        errors.append(f"duplicate goal id in coverage.contract goal_statuses: {goal_id}")
                    status_map[goal_id] = str(status)
                if isinstance(goal_id, str) and goal_id not in goal_ids:
                    errors.append(f"coverage.contract goal_statuses[{index}] references unknown goal id: {goal_id}")

        for goal_id in goal_ids:
            if goal_id not in status_map:
                errors.append(f"coverage.contract missing status for goal id: {goal_id}")

        covered_count = sum(1 for status in status_map.values() if status == "covered")
        total_goals = len(goal_ids)
        coverage_percent = 0.0
        if total_goals > 0:
            coverage_percent = (covered_count / total_goals) * 100.0

        if isinstance(threshold_percent, int):
            if coverage_percent < float(threshold_percent):
                if tradeoff_approved is True:
                    if not isinstance(tradeoff_ref, str) or not tradeoff_ref.strip():
                        errors.append(
                            "coverage below threshold with approved tradeoff but tradeoff_decision_ref is missing"
                        )
                else:
                    errors.append(
                        f"coverage percent {coverage_percent:.2f}% is below threshold {threshold_percent}% without approved tradeoff"
                    )

        for critical_goal_id in critical_goal_ids:
            if status_map.get(critical_goal_id) == "missing":
                errors.append(f"coverage.contract marks critical goal as missing: {critical_goal_id}")

    if stage in {"plan", "handoff", "full"} and not goal_ids:
        errors.append("no goals found in goals.contract")

    return goal_ids, critical_goal_ids


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate framework contracts and gate artifacts.")
    parser.add_argument(
        "--stage",
        choices=["context", "plan", "handoff", "full"],
        default="plan",
        help="Validation profile based on current lifecycle stage.",
    )
    return parser.parse_args(argv)


def main() -> int:
    args = parse_args(sys.argv[1:])
    stage = args.stage

    errors: list[str] = []
    warnings: list[str] = []

    schema_files = {
        "goals": SCHEMAS_DIR / "goals.schema.json",
        "plan": SCHEMAS_DIR / "plan.schema.json",
        "handoff": SCHEMAS_DIR / "handoff.schema.json",
        "coverage": SCHEMAS_DIR / "coverage.schema.json",
    }
    contract_files = {
        "goals": CONTRACTS_DIR / "goals.contract.json",
        "plan": CONTRACTS_DIR / "plan.contract.json",
        "handoff": CONTRACTS_DIR / "handoff.contract.json",
        "coverage": CONTRACTS_DIR / "coverage.contract.json",
    }

    required_by_stage = {
        "context": ["goals"],
        "plan": ["goals", "plan", "coverage"],
        "handoff": ["goals", "plan", "coverage", "handoff"],
        "full": ["goals", "plan", "coverage", "handoff"],
    }
    required_contract_keys = required_by_stage[stage]

    for key in required_contract_keys:
        contract_path = contract_files[key]
        schema_path = schema_files[key]
        ensure(contract_path.exists(), f"missing required file: {contract_path.relative_to(ROOT)}", errors)
        ensure(schema_path.exists(), f"missing required file: {schema_path.relative_to(ROOT)}", errors)

    ensure(SECURITY_POLICY.exists(), "missing required file: security/PROMPT_SECURITY_POLICY.md", errors)

    if stage in {"plan", "handoff", "full"}:
        validate_markdown_sections(
            REGRESSION_CASES,
            required_sections=["## Regression Cases", "## Scoring"],
            errors=errors,
        )
        validate_markdown_sections(
            EDGE_REGISTRY,
            required_sections=["## Registry", "## Prioritized This Iteration"],
            errors=errors,
        )

    if stage in {"handoff", "full"}:
        validate_markdown_sections(
            COUNTERFACTUAL_REVIEW,
            required_sections=["## Counterfactual Premise", "## Top Failure Paths"],
            errors=errors,
        )
        ensure(DRIFT_REPORT.exists(), "missing required file: quality/drift_report.json", errors)
        ensure(DRIFT_REPORT_SCHEMA.exists(), "missing drift_report schema", errors)
        if DRIFT_REPORT.exists() and DRIFT_REPORT_SCHEMA.exists():
            try:
                drift_payload = load_json(DRIFT_REPORT)
                if isinstance(drift_payload, dict):
                    drift_schema = load_json(DRIFT_REPORT_SCHEMA)
                    validate_against_schema(drift_payload, drift_schema, "drift_report", errors)
                    checks = drift_payload.get("checks")
                    if isinstance(checks, dict):
                        for key in ["scope_drift_checked", "goal_drift_checked", "context_drift_checked", "verification_drift_checked"]:
                            if checks.get(key) is not True:
                                errors.append(f"drift_report.checks.{key} must be true for handoff")
            except Exception as exc:  # noqa: BLE001
                errors.append(f"drift_report parse/validation error: {exc}")

    schemas: dict[str, dict[str, Any]] = {}
    instances: dict[str, dict[str, Any]] = {}

    for key in required_contract_keys:
        schema_path = schema_files[key]
        contract_path = contract_files[key]
        if schema_path.exists():
            schema_payload = validate_schema_file(schema_path, errors)
            if schema_payload is not None:
                schemas[key] = schema_payload
        if contract_path.exists():
            try:
                payload = load_json(contract_path)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"contract parse error ({contract_path.relative_to(ROOT)}): {exc}")
                continue
            if not isinstance(payload, dict):
                errors.append(f"contract root must be an object: {contract_path.relative_to(ROOT)}")
                continue
            instances[key] = payload

    for key in required_contract_keys:
        if key in schemas and key in instances:
            validate_against_schema(instances[key], schemas[key], f"{key}_contract", errors)

    if errors:
        print("PREFLIGHT FAILED")
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    goals_contract = instances.get("goals")
    if not isinstance(goals_contract, dict):
        print("PREFLIGHT FAILED")
        print("ERROR: goals contract was not loaded")
        return 1

    plan_contract = instances.get("plan") if stage in {"plan", "handoff", "full"} else None
    coverage_contract = instances.get("coverage") if stage in {"plan", "handoff", "full"} else None
    handoff_contract = instances.get("handoff") if stage in {"handoff", "full"} else None

    goal_ids, _ = validate_semantic_cross_checks(
        goals_contract=goals_contract,
        plan_contract=plan_contract,
        handoff_contract=handoff_contract,
        coverage_contract=coverage_contract,
        stage=stage,
        errors=errors,
    )

    matrix_path = ROOT / "traceability" / "GOAL_COVERAGE_MATRIX.md"
    if matrix_path.exists():
        matrix_text = matrix_path.read_text(encoding="utf-8")
        for goal_id in goal_ids:
            if goal_id not in matrix_text:
                warnings.append(f"goal id not found in GOAL_COVERAGE_MATRIX.md: {goal_id}")
    else:
        warnings.append("traceability/GOAL_COVERAGE_MATRIX.md not found")

    if errors:
        print("PREFLIGHT FAILED")
        for error in errors:
            print(f"ERROR: {error}")
        if warnings:
            for warning in warnings:
                print(f"WARN: {warning}")
        return 1

    print("PREFLIGHT PASSED")
    print(f"Stage: {stage}")
    print(f"Validated goals: {len(goal_ids)}")
    if warnings:
        for warning in warnings:
            print(f"WARN: {warning}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
