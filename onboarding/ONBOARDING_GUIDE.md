# Onboarding Guide

Exakt hur du startar ett nytt projekt med LLM Project Starter Kit i ett nytt workspace.

## Förutsättningar

- Python 3.8+
- Kitet klonat eller kopierat till ditt workspace

## Tre sätt att starta

### 1. Snabbstart med onboarding-generator (rekommenderat)

Kör generatorn interaktivt. Den ställer ~7 frågor och fyller alla kärnfilerna så att preflight passerar direkt.

```powershell
cd <workspace-root>
py -3 onboarding/init_project.py
```

Svara på frågorna. Efteråt:

```powershell
py -3 checks/validate_contracts.py --stage plan
```

Om preflight passerar är du redo att planera och bygga.

### 2. Non-interaktiv med svarfil

Samma onboarding utan manuell input. Användbart för CI, skript eller återanvändning.

Skapa en JSON-fil med svar:

```json
{
  "profile": "standard",
  "project_name": "my-api",
  "project_type": "api_service",
  "primary_user": "developer",
  "deadline": "3_months",
  "compliance": "basic",
  "num_goals": "2"
}
```

Kör:

```powershell
py -3 onboarding/init_project.py --answers-file onboarding/sample_answers.json
```

### 3. Spara svar för återanvändning

Kör interaktivt och spara svaren till fil:

```powershell
py -3 onboarding/init_project.py --output-answers my_answers.json
```

Kör sedan samma onboarding igen med:

```powershell
py -3 onboarding/init_project.py --answers-file my_answers.json
```

## Profiler

| Profil | Beskrivning | Mål | Användning |
|--------|-------------|-----|------------|
| **minimal** | Snabb start, minimal kontext | 1–2 | Prototyper, snabba tester |
| **standard** | Full bootstrap, redo för planering | 2–3 | Vanliga projekt |
| **full** | Rik kontext, detaljerad KB | 3–4 | Större initiativ |

## Frågor och alternativ

| Fråga | Alternativ |
|-------|------------|
| Profil | minimal, standard, full |
| Projektnamn | Fritt (kort, utan mellanslag) |
| Projekttyp | internal_tool, api_service, product, prototype |
| Primär användare | developer, end_user, both |
| Deadline | none, 4_weeks, 3_months, 6_months |
| Compliance | none, basic, strict |
| Antal mål | 1, 2, 3, 4 |

## Vad som genereras

Generatorn fyller ca 15 kärnfilerna:

- `project_bootstrap/` (7 filer)
- `knowledge_base/` (6 filer)
- `context/CONTEXT_MANIFEST.md`
- `traceability/GOAL_COVERAGE_MATRIX.md`
- `contracts/instances/goals.contract.json`
- `contracts/instances/plan.contract.json`
- `contracts/instances/coverage.contract.json`
- `contracts/instances/handoff.contract.json`
- `planner/ROADMAP.md`
- `evals/`, `innovation/`, `quality/`, `security/` (om de saknas)

## Verifiering

Efter onboarding:

```powershell
# Vad blockerar mig? (om preflight failar)
py -3 checks/what_blocks.py --target build

# Plan-stage preflight
py -3 checks/validate_contracts.py --stage plan

# Full preflight (inkl. handoff, drift_report)
py -3 checks/validate_contracts.py --stage full

# Framework dry-run (alla filer + preflight)
powershell -ExecutionPolicy Bypass -File checks/run_framework_dry_run.ps1

# Context receipt (efter agent-session)
py -3 context/generate_receipt.py --manifest context/session_manifest.example.json
```

## Dry-run

Se vad som skulle genereras utan att skriva filer:

```powershell
py -3 onboarding/init_project.py --answers-file onboarding/sample_answers.json --dry-run
```

## Verifieringstester

Kor alla onboarding-tester (dry-run, init, validate_contracts, framework dry-run):

```powershell
py -3 onboarding/verify_onboarding.py
```

## Nästa steg

Efter lyckad onboarding:

1. Öppna `START_HERE.md` och följ steg 3–5.
2. Fyll i de [Fyll i]-platshållarna i `project_bootstrap/` och `knowledge_base/`.
3. Skapa konkreta planer i `planner/`.
4. Kör preflight innan build: `py -3 checks/validate_contracts.py --stage plan`.
5. Följ `execution/WORKFLOW.md` och `execution/STATE_MACHINE.md`.
