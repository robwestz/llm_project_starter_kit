#!/usr/bin/env python3
"""
Agentic Probe Runner.

Validerar prerequisites och TEST_LOG-struktur.
Själva proben körs av agenten (Cursor/Claude/etc) med evals/agentic/AGENTIC_PROBE.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT_BOOTSTRAP = ROOT / "project_bootstrap"
KNOWLEDGE_BASE = ROOT / "knowledge_base"
AGENTIC_DIR = ROOT / "evals" / "agentic"
TEST_LOG = AGENTIC_DIR / "TEST_LOG.md"
IGNORANCE_REPORT = AGENTIC_DIR / "IGNORANCE_REPORT.md"
PROBE_RESULT = AGENTIC_DIR / "AGENTIC_PROBE_RESULT.json"


def check_prerequisites() -> tuple[bool, list[str]]:
    """Kontrollera att nödvändig kontext finns."""
    errors: list[str] = []
    required = [
        PROJECT_BOOTSTRAP / "01_goals.md",
        PROJECT_BOOTSTRAP / "03_scope_and_non_goals.md",
        PROJECT_BOOTSTRAP / "04_constraints.md",
        PROJECT_BOOTSTRAP / "05_assumptions_and_open_questions.md",
        KNOWLEDGE_BASE / "00_project_overview.md",
        KNOWLEDGE_BASE / "02_domain_rules.md",
        ROOT / "execution" / "WORKFLOW.md",
    ]
    for p in required:
        if not p.exists():
            errors.append(f"Saknas: {p.relative_to(ROOT)}")
    return len(errors) == 0, errors


def validate_test_log() -> tuple[bool, list[str]]:
    """Validera att TEST_LOG har förväntad struktur."""
    errors: list[str] = []
    if not TEST_LOG.exists():
        errors.append("evals/agentic/TEST_LOG.md saknas. Kör agentic probe först.")
        return False, errors

    text = TEST_LOG.read_text(encoding="utf-8")
    required_sections = [
        "## 1) Deriverade kritiska tester",
        "## 2) Chaos-scenarier",
        "## 3) Simulerad execution",
        "## 4) Jämförelse med 02_success_metrics",
        "## 5) Sammanfattning",
    ]
    for sec in required_sections:
        if sec not in text:
            errors.append(f"TEST_LOG saknar sektion: {sec}")

    if "[YYYY-MM-DD]" in text or "[Agent" in text:
        errors.append("TEST_LOG innehåller placeholders - fyll i datum och agent.")

    return len(errors) == 0, errors


def validate_ignorance_report() -> tuple[bool, list[str]]:
    """Validera IGNORANCE_REPORT om den finns."""
    if not IGNORANCE_REPORT.exists():
        return True, []

    text = IGNORANCE_REPORT.read_text(encoding="utf-8")
    errors: list[str] = []
    if "## 1) Antaganden" not in text:
        errors.append("IGNORANCE_REPORT saknar antagande-sektion.")
    return len(errors) == 0, errors


def write_probe_result(passed: bool, num_tests: int = 0, num_chaos: int = 0) -> None:
    """Skriv maskinläsbar sammanfattning."""
    data = {
        "date": date.today().isoformat(),
        "passed": passed,
        "num_critical_tests": num_tests,
        "num_chaos_scenarios": num_chaos,
        "ignorance_report_exists": IGNORANCE_REPORT.exists(),
    }
    PROBE_RESULT.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Agentic Probe – validera prerequisites och TEST_LOG."
    )
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validera att TEST_LOG/IGNORANCE_REPORT har korrekt struktur.",
    )
    parser.add_argument(
        "--prereq",
        action="store_true",
        help="Kontrollera att nödvändig kontext finns innan probe.",
    )
    args = parser.parse_args()

    if args.prereq or (not args.validate and not args.prereq):
        ok, errs = check_prerequisites()
        if not ok:
            print("PREREQUISITES FAILED")
            for e in errs:
                print(f"  - {e}")
            print("\nFyll i project_bootstrap/ och knowledge_base/ innan probe.")
            return 1
        print("Prerequisites OK. Kontext tillräcklig för probe.")
        if not args.validate:
            print("\nKör agentic probe:")
            print("  1. Öppna evals/agentic/AGENTIC_PROBE.md")
            print("  2. Ge prompten till din agent tillsammans med project_bootstrap/ och knowledge_base/")
            print("  3. Agenten skriver till evals/agentic/TEST_LOG.md")
            print("  4. Kör: py -3 evals/run_agentic_probe.py --validate")
        if not args.validate:
            return 0

    if args.validate:
        has_ignorance = IGNORANCE_REPORT.exists()
        if has_ignorance:
            ok, errs = validate_ignorance_report()
            if not ok:
                print("IGNORANCE_REPORT validation failed:")
                for e in errs:
                    print(f"  - {e}")
                return 1
            print("IGNORANCE_REPORT finns – Context Bankruptcy. Fyll i KB och kör probe igen.")
            write_probe_result(passed=False)
            return 1

        ok, errs = validate_test_log()
        if not ok:
            print("TEST_LOG VALIDATION FAILED")
            for e in errs:
                print(f"  - {e}")
            write_probe_result(passed=False)
            return 1

        print("TEST_LOG valid. Agentic probe genomförd.")
        write_probe_result(passed=True, num_tests=3, num_chaos=3)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
