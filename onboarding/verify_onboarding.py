#!/usr/bin/env python3
"""
Verification tests for onboarding generator.

1. Dry-run: init_project --dry-run does not crash
2. Init + validate: init_project fills files, validate_contracts passes
3. Framework dry-run: run_framework_dry_run.ps1 passes (or equivalent)
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INIT_SCRIPT = ROOT / "onboarding" / "init_project.py"
ANSWERS_FILE = ROOT / "onboarding" / "sample_answers.json"
VALIDATE_SCRIPT = ROOT / "checks" / "validate_contracts.py"
DRY_RUN_SCRIPT = ROOT / "checks" / "run_framework_dry_run.ps1"


def run_py(script: Path, *args: str) -> tuple[int, str]:
    result = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out = (result.stdout or "") + (result.stderr or "")
    return result.returncode, out


def run_powershell(script: Path) -> tuple[int, str]:
    result = subprocess.run(
        ["powershell", "-ExecutionPolicy", "Bypass", "-File", str(script)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out = (result.stdout or "") + (result.stderr or "")
    return result.returncode, out


def test_dry_run() -> bool:
    """Onboarding generator dry-run completes without error."""
    code, out = run_py(INIT_SCRIPT, "--answers-file", str(ANSWERS_FILE), "--dry-run")
    if code != 0:
        print("FAIL: init_project --dry-run")
        print(out)
        return False
    if "DRY-RUN" not in out and "Would generate" not in out:
        print("FAIL: dry-run output unexpected")
        print(out)
        return False
    print("PASS: init_project --dry-run")
    return True


def test_init_and_validate() -> bool:
    """Onboarding generator fills files and validate_contracts passes."""
    code, out = run_py(INIT_SCRIPT, "--answers-file", str(ANSWERS_FILE))
    if code != 0:
        print("FAIL: init_project")
        print(out)
        return False
    print("PASS: init_project")

    code, out = run_py(VALIDATE_SCRIPT, "--stage", "plan")
    if code != 0:
        print("FAIL: validate_contracts --stage plan")
        print(out)
        return False
    if "PREFLIGHT PASSED" not in out:
        print("FAIL: preflight did not pass")
        print(out)
        return False
    print("PASS: validate_contracts --stage plan")

    code, out = run_py(VALIDATE_SCRIPT, "--stage", "full")
    if code != 0:
        print("FAIL: validate_contracts --stage full")
        print(out)
        return False
    print("PASS: validate_contracts --stage full")
    return True


def test_framework_dry_run() -> bool:
    """Framework dry-run script passes."""
    if not DRY_RUN_SCRIPT.exists():
        print("SKIP: run_framework_dry_run.ps1 not found")
        return True

    code, out = run_powershell(DRY_RUN_SCRIPT)
    if code != 0:
        print("FAIL: run_framework_dry_run.ps1")
        print(out)
        return False
    if "FRAMEWORK DRY-RUN PASSED" not in out:
        print("FAIL: framework dry-run did not pass")
        print(out)
        return False
    print("PASS: run_framework_dry_run.ps1")
    return True


def main() -> int:
    print("=== Onboarding verification ===\n")

    ok = True
    ok &= test_dry_run()
    ok &= test_init_and_validate()
    ok &= test_framework_dry_run()

    print()
    if ok:
        print("All verification tests passed.")
        return 0
    print("Some verification tests failed.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
