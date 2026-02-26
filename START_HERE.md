# START HERE

## Steg 0: Onboarding (valfritt)

Om du startar fran tomt eller vill fa snabb start:

```powershell
py -3 onboarding/init_project.py
```

Svara pa fragorna. Generatorn fyller project_bootstrap, knowledge_base, contracts, traceability och context. Kor sedan preflight:

```powershell
py -3 checks/validate_contracts.py --stage plan
```

Om preflight passerar kan du hoppa till Steg 3. Fullstandig guide: `onboarding/ONBOARDING_GUIDE.md`.

---

## Steg 1: Bootstrapa projektgrunden

Fyll filerna i denna ordning:

1. `project_bootstrap/01_goals.md`
2. `project_bootstrap/02_success_metrics.md`
3. `project_bootstrap/03_scope_and_non_goals.md`
4. `project_bootstrap/04_constraints.md`
5. `project_bootstrap/05_assumptions_and_open_questions.md`
6. `project_bootstrap/06_domain_glossary.md`
7. `project_bootstrap/07_decision_log.md`

## Steg 2: Bygg knowledge base

Fyll `knowledge_base/` sa att teamet och LLM har samma verklighetsbild.

Minimikrav:

- projektoversikt
- användare och jobb-to-be-done
- domanregler och constraints
- data/entiteter
- risker och compliance

## Steg 2.5: Las context authority

Fyll `context/CONTEXT_MANIFEST.md` och satt:

1. source priority (vilken kalla vinner vid konflikt)
2. freshness rules
3. owner per kalla
4. conflict resolution policy

## Steg 3: Planera

1. Kopiera `planner/PHASE_TEMPLATE.md` och `planner/PLAN_TEMPLATE.md`.
2. Definiera roadmap i `planner/ROADMAP.md`.
3. Bryt ner till exekverbara planer med tydlig "definition of done".
4. Fyll `traceability/GOAL_COVERAGE_MATRIX.md` innan build.

## Steg 3.5: Synka contracts + kor preflight

1. Fyll:
   - `contracts/instances/goals.contract.json`
   - `contracts/instances/plan.contract.json`
   - `contracts/instances/coverage.contract.json`
   - `contracts/instances/handoff.contract.json` (kan vara preliminar i plan-stage, maste synkas i Steg 5)
2. Kor preflight for plan-stage:
   - `py -3 checks/validate_contracts.py --stage plan`
   - alternativt `powershell -ExecutionPolicy Bypass -File checks/run_preflight.ps1 -Stage plan`
3. Om preflight failar: stoppa och korrigera innan build.

## Steg 3.8: Regression + edge prioritering

1. Fyll `evals/planner_regression_cases.md` med baseline/current score.
2. Fyll `innovation/ASYMMETRIC_EDGE_REGISTRY.md`.
3. Markera minst en edge som prioriterad for aktuell iteration.
4. Logga stor negativ regressionsdelta i decision log.

## Steg 4: Exekvera med guardrails

- Folj `execution/WORKFLOW.md`
- Folj `execution/STATE_MACHINE.md`
- Anvand rollprompter i `prompts/`
- Folj `security/PROMPT_SECURITY_POLICY.md`
- Kontrollera drift med `quality/DRIFT_GUARD.md`
- Kor `quality/COUNTERFACTUAL_REVIEW.md` innan handoff

## Steg 5: Handoff

Anvand `execution/HANDOFF_TEMPLATE.md` for tydlig overlamning.
Kor sedan handoff-preflight:

- `py -3 checks/validate_contracts.py --stage handoff`
- alternativt `powershell -ExecutionPolicy Bypass -File checks/run_preflight.ps1 -Stage handoff`

## Stop Conditions

Stoppa och samla mer kontext om nagon av dessa ar sann:

1. Goals ar vaga eller motsagelsefulla.
2. Scope saknar tydliga non-goals.
3. Knowledge base saknar kritiska domanregler.
4. Context manifest ar inte ifyllt.
5. Goal coverage matrix visar luckor utan accepterad trade-off.
6. Plan saknar test/verifieringssteg.
7. Contract validation failar.
8. Planner-regression visar blockerande tapp utan godkand trade-off.
9. Coverage contract underskrider threshold utan godkand trade-off.
