# PREFLIGHT_CHECKLIST

Syfte: hard gate innan build och handoff.

## Required Commands

1. Contract validation (plan stage)
   - `py -3 checks/validate_contracts.py --stage plan`
2. Contract validation (handoff stage)
   - `py -3 checks/validate_contracts.py --stage handoff`
3. Contract validation (full audit)
   - `py -3 checks/validate_contracts.py --stage full`
4. Optional wrapper
   - `powershell -ExecutionPolicy Bypass -File checks/run_preflight.ps1 -Stage plan`

## Required Pass Conditions

1. Contracts parse without errors.
2. Instances validate against schemas.
3. Required keys/fields are present.
4. Plan and handoff goal references exist in goals contract.
5. Coverage contract enforces threshold or approved trade-off.
6. No critical goal has `missing` in coverage/handoff contracts.
7. Prompt security policy exists.
8. Planner regression cases file exists with required sections.
9. Asymmetric edge registry exists with required sections.
10. Counterfactual review template exists with required sections.

## Fail Policy

Om preflight failar:

1. Stoppa transition till `build_in_progress`.
2. Logga issue i decision log.
3. Korrigera artifacts och kor preflight igen.
