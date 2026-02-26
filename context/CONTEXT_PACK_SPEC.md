# CONTEXT_PACK_SPEC

Syfte: styra vad som skickas till LLM per steg, undvika lost-in-the-middle
och slumpartad kontextviktning. Definierar hot/warm/cold-lager och max token-budget.

## 1) Token-budget per steg

| Steg | Max tokens | Kommentar |
|------|-----------|-----------|
| plan | 16 000 | Planering kräver goals, scope, KB 00–02 |
| build | 24 000 | Build kan behöva mer KB + plan |
| review | 20 000 | Review behöver plan + implementation |
| handoff | 16 000 | Handoff fokuserar på evidence + risks |

Regel: Överskrid inte budget. Prioritera hot, sedan warm. Cold trunkeras vid behov.

## 2) Hot-lager (alltid med, högsta prioritet)

Dessa filer ska alltid inkluderas i kontexten i angiven ordning:

1. `project_bootstrap/01_goals.md`
2. `project_bootstrap/03_scope_and_non_goals.md`
3. `project_bootstrap/04_constraints.md`
4. `context/CONTEXT_MANIFEST.md`
5. `execution/STATE_MACHINE.md`

Estimerad storlek: ~3 000–5 000 tokens.

## 3) Warm-lager (steg-specifikt)

### Plan-steg

- `knowledge_base/00_project_overview.md`
- `knowledge_base/02_domain_rules.md`
- `planner/ROADMAP.md`
- `traceability/GOAL_COVERAGE_MATRIX.md`
- `contracts/instances/goals.contract.json`
- `contracts/instances/plan.contract.json`

### Build-steg

- Allt från plan-steg
- `knowledge_base/01_users_and_jobs.md`
- `knowledge_base/03_data_and_entities.md`
- `planner/` (aktiva planer)
- `evals/planner_regression_cases.md`
- `innovation/ASYMMETRIC_EDGE_REGISTRY.md`

### Review-steg

- Allt från build-steg
- `quality/DRIFT_GUARD.md`
- `quality/COUNTERFACTUAL_REVIEW.md`
- Ändrade filer (diff eller full)

### Handoff-steg

- Hot-lager
- `execution/HANDOFF_TEMPLATE.md`
- `contracts/instances/handoff.contract.json`
- `quality/COUNTERFACTUAL_REVIEW.md`
- `project_bootstrap/07_decision_log.md`

## 4) Cold-lager (vid behov, trunkeras först)

- `knowledge_base/04_risks_and_compliance.md`
- `knowledge_base/05_reference_material.md`
- `project_bootstrap/05_assumptions_and_open_questions.md`
- `project_bootstrap/06_domain_glossary.md`
- Äldre planer och historik

## 5) Trunkering-regler

När budget överskrids:

1. Behåll alltid hot-lager fullt.
2. Warm: inkludera i prioriteringsordning tills budget nådd.
3. Cold: trunkera eller utelämna helt.
4. Vid trunkering: inkludera början av filen (rubriker, sammanfattning). Markera `[TRUNKERAD]` i receipt.

## 6) Token-estimering

Heuristik: ~4 tecken per token för blandad text/kod.
För exakt räkning: använd tiktoken eller motsvarande om tillgängligt.

## 7) Koppling till Context Receipt

Efter varje agent-anrop: generera `context/CONTEXT_RECEIPT.md` med vad som faktiskt skickades.
Jämför med denna spec för avvikelser.
