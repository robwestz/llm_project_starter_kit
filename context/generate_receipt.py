#!/usr/bin/env python3
"""
Context Receipt Generator.

Genererar en kvitto-fil som visar exakt vad som skickades till LLM:
filer, ordning, token-estimat, hot/warm/cold-kategorisering.

Användning:
  py -3 context/generate_receipt.py --stage plan --files project_bootstrap/01_goals.md knowledge_base/00_project_overview.md
  py -3 context/generate_receipt.py --manifest context/session_manifest.json
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = ROOT / "context" / "CONTEXT_RECEIPT.md"

# Heuristik: ~4 tecken per token för blandad text/kod
CHARS_PER_TOKEN = 4

# Mapping från CONTEXT_PACK_SPEC
HOT_FILES = {
    "project_bootstrap/01_goals.md",
    "project_bootstrap/03_scope_and_non_goals.md",
    "project_bootstrap/04_constraints.md",
    "context/CONTEXT_MANIFEST.md",
    "execution/STATE_MACHINE.md",
}


def normalize_path(p: str) -> str:
    return str(Path(p).as_posix())


def estimate_tokens(content: str) -> int:
    return max(1, len(content) // CHARS_PER_TOKEN)


def classify_tier(rel_path: str) -> str:
    norm = normalize_path(rel_path)
    if norm in HOT_FILES:
        return "hot"
    if rel_path.startswith("knowledge_base/") or rel_path.startswith("planner/"):
        return "warm"
    return "cold"


def load_manifest(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def generate_receipt(
    files: list[str],
    stage: str = "unknown",
    output_path: Path = OUTPUT_PATH,
) -> int:
    total_tokens = 0
    rows: list[tuple[str, str, int, str]] = []

    for i, rel_path in enumerate(files):
        full_path = ROOT / rel_path
        if not full_path.exists():
            rows.append((rel_path, "missing", 0, "cold"))
            continue

        try:
            content = full_path.read_text(encoding="utf-8", errors="replace")
        except Exception:
            rows.append((rel_path, "unreadable", 0, classify_tier(rel_path)))
            continue

        tokens = estimate_tokens(content)
        total_tokens += tokens
        tier = classify_tier(rel_path)
        rows.append((rel_path, "ok", tokens, tier))

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    receipt_md = f"""# CONTEXT RECEIPT

Genererad: {timestamp}
Steg: {stage}
Totalt tokens (estimat): {total_tokens}

## Vad som skickades till LLM

| # | Fil | Tokens | Lager | Status |
|---|-----|--------|-------|--------|
"""
    for i, (path, status, tokens, tier) in enumerate(rows, 1):
        receipt_md += f"| {i} | {path} | {tokens} | {tier} | {status} |\n"

    receipt_md += """
## Lager-definitioner

- **hot**: Alltid med, högsta prioritet (CONTEXT_PACK_SPEC)
- **warm**: Steg-specifikt, prioriteras före cold
- **cold**: Vid behov, trunkeras först

## Jämför med spec

Se `context/CONTEXT_PACK_SPEC.md` för budget och rekommenderad ordning.
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(receipt_md, encoding="utf-8")

    print(f"Receipt skriven till {output_path}")
    print(f"Totalt: {total_tokens} tokens (estimat)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generera context receipt – vad skickades till LLM."
    )
    parser.add_argument(
        "--stage",
        default="unknown",
        help="Steg (plan, build, review, handoff).",
    )
    parser.add_argument(
        "--files",
        nargs="*",
        help="Filer som skickades (relativa sökvägar).",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        help="JSON-fil med files-array. Format: {\"files\": [\"path1\", \"path2\"], \"stage\": \"plan\"}",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=OUTPUT_PATH,
        help="Utdatafil (default: context/CONTEXT_RECEIPT.md).",
    )
    args = parser.parse_args()

    files: list[str] = []
    stage = args.stage

    if args.manifest and args.manifest.exists():
        data = load_manifest(args.manifest)
        files = data.get("files", [])
        stage = data.get("stage", stage)
    elif args.files:
        files = list(args.files)
    else:
        print("ERROR: Ange --files eller --manifest")
        return 1

    if not files:
        print("ERROR: Ingen fil att rapportera")
        return 1

    return generate_receipt(files=files, stage=stage, output_path=args.output)


if __name__ == "__main__":
    sys.exit(main())
