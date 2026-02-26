#!/usr/bin/env python3
"""
Vad blockerar mig? Listar konkret vad som hindrar nästa transition.

Användning:
  py -3 checks/what_blocks.py --target build   # vad blockerar plan_ready -> build
  py -3 checks/what_blocks.py --target handoff # vad blockerar qa_ready -> handoff
  py -3 checks/what_blocks.py --target done    # vad blockerar handoff_ready -> done
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATE_SCRIPT = ROOT / "checks" / "validate_contracts.py"

TARGET_TO_STAGE = {
    "build": ("plan", "plan_ready -> build_in_progress"),
    "handoff": ("handoff", "qa_ready -> handoff_ready"),
    "done": ("handoff", "handoff_ready -> done"),
}


def run_validation(stage: str) -> tuple[int, str]:
    result = subprocess.run(
        [sys.executable, str(VALIDATE_SCRIPT), "--stage", stage],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out = (result.stdout or "") + (result.stderr or "")
    return result.returncode, out


def parse_errors(output: str) -> list[str]:
    errors: list[str] = []
    for line in output.splitlines():
        line = line.strip()
        if line.startswith("ERROR:"):
            errors.append(line[6:].strip())
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lista vad som blockerar nästa transition."
    )
    parser.add_argument(
        "--target",
        choices=["build", "handoff", "done"],
        default="build",
        help="Vilken transition du vill nå.",
    )
    args = parser.parse_args()

    stage, transition = TARGET_TO_STAGE[args.target]

    code, output = run_validation(stage)

    if code == 0:
        print(f"Inget blockerar dig för {transition}.")
        print("Preflight passerar. Du kan gå vidare.")
        return 0

    errors = parse_errors(output)
    if not errors:
        errors = ["Preflight failade (se output ovan för detaljer)"]

    print(f"Följande blockerar {transition}:\n")
    for i, err in enumerate(errors, 1):
        print(f"  {i}. {err}")
    print("\nÅtgärda ovanstående och kör preflight igen:")
    print(f"  py -3 checks/validate_contracts.py --stage {stage}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
