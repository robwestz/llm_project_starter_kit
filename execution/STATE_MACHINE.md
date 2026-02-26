# STATE_MACHINE

Syfte: styra fasovergangar med explicita tillstand, tillatna transitions
och block conditions.

## States

1. `context_ready`
2. `plan_ready`
3. `build_in_progress`
4. `qa_ready`
5. `handoff_ready`
6. `done`
7. `blocked`

## Allowed Transitions

- `context_ready` -> `plan_ready`
- `plan_ready` -> `build_in_progress`
- `build_in_progress` -> `qa_ready`
- `qa_ready` -> `handoff_ready`
- `handoff_ready` -> `done`
- any -> `blocked`
- `blocked` -> previous valid state after fix

## Transition Gates

### context_ready -> plan_ready

- goals + scope + constraints filled
- KB minimum filled
- `context/CONTEXT_MANIFEST.md` filled
- `contracts/instances/goals.contract.json` valid

### plan_ready -> build_in_progress

- roadmap/plan prepared
- `traceability/GOAL_COVERAGE_MATRIX.md` >= agreed threshold
- risks documented
- `contracts/instances/plan.contract.json` valid
- `contracts/instances/coverage.contract.json` valid
- preflight validation pass (`--stage plan`)
- planner regression reviewed (`evals/planner_regression_cases.md`)
- edge prioritization documented (`innovation/ASYMMETRIC_EDGE_REGISTRY.md`)

### build_in_progress -> qa_ready

- planned scope implemented
- change requests logged for deviations
- decision log updated

### qa_ready -> handoff_ready

- QA checklist pass
- red thread checklist pass
- drift guard checks pass
- counterfactual review complete

### handoff_ready -> done

- handoff template complete
- verification evidence included
- residual risks listed
- `contracts/instances/handoff.contract.json` valid
- preflight validation pass (`--stage handoff`)

## Block Conditions

Flytta till `blocked` om:

1. scope changes utan change request
2. goal coverage blir `missing` pa critical goal
3. verification evidence saknas for high-impact changes
4. context conflict saknar beslut i decision log
5. preflight validation failar
6. severe planner regression without approved trade-off

## Recovery Procedure

1. Logga block reason i decision log
2. Atgarda root cause
3. Re-run relevant gate checks
4. Transition tillbaka till senaste giltiga state
