# Execution Workflow

## Stage 0: Context Gate

Checklist:

1. Goals dokumenterade
2. Scope/non-goals klara
3. KB minimistruktur ifylld
4. `context/CONTEXT_MANIFEST.md` ifylld
5. `contracts/instances/goals.contract.json` synkad

Om nej pa nagon punkt: stoppa implementation.

## Stage 1: Plan Gate

1. Plan skapad med `planner/PLAN_TEMPLATE.md`
2. Varje task har verifieringssteg
3. Risks dokumenterade
4. `traceability/GOAL_COVERAGE_MATRIX.md` ifylld och godkand
5. `contracts/instances/plan.contract.json` synkad
6. `contracts/instances/coverage.contract.json` synkad
7. Preflight passerad (`checks/validate_contracts.py --stage plan`)
8. `evals/planner_regression_cases.md` uppdaterad
9. `innovation/ASYMMETRIC_EDGE_REGISTRY.md` uppdaterad

## Stage 2: Build Gate

1. Implementera exakt planens scope
2. Om scope andras: skapa change request
3. Logga viktiga beslut i decision log
4. Hall state transitions enligt `execution/STATE_MACHINE.md`
5. Folj `security/PROMPT_SECURITY_POLICY.md`

## Stage 3: QA Gate

1. Kor `quality/QA_CHECKLIST.md`
2. Kor `quality/RED_THREAD_CHECKLIST.md`
3. Kor `quality/DRIFT_GUARD.md`
4. Kor `quality/COUNTERFACTUAL_REVIEW.md`
5. Kor agentic probe: ge `evals/agentic/AGENTIC_PROBE.md` till agenten -> skriver TEST_LOG eller IGNORANCE_REPORT
6. Validera: `py -3 evals/run_agentic_probe.py --validate`

## Stage 4: Handoff Gate

1. Fyll `execution/HANDOFF_TEMPLATE.md`
2. Bifoga verifiering
3. Lista kvarvarande risker/open questions
4. Satt confidence och explicit uncertainty
5. Synka `contracts/instances/handoff.contract.json`
6. Preflight passerad (`checks/validate_contracts.py --stage handoff`)
