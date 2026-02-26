# LLM Project Starter Kit

Ateranvandbart starterkit for LLM-drivna projekt med fokus pa kontextkvalitet, styrning och verifierbar leverans.

## Vad detta ar i nulaget

Detta repo ar en projektmall du kan kopiera till nya initiativ nar du vill:
- bygga med tydlig kontext och sparbarhet fran mal till implementation
- ha hard gates innan build och handoff
- kombinera struktur (contracts, checks, state machine) med kreativitet (innovation-registry, agentic probe)

Kitet innehaller redan en fungerande onboarding-generator, preflight-validering och agentic probe.

## Snabbaste sattet att anvanda kitet

1. Ko onboarding:
   py -3 onboarding/init_project.py

   Eller non-interaktivt:
   py -3 onboarding/init_project.py --answers-file onboarding/sample_answers.json

2. Ko plan-preflight:
   py -3 checks/validate_contracts.py --stage plan

3. Folj arbetsflodet i execution/WORKFLOW.md

4. Innan handoff, ko agentic probe och validering:
   py -3 evals/run_agentic_probe.py --prereq
   py -3 evals/run_agentic_probe.py --validate

5. Ko handoff-preflight:
   py -3 checks/validate_contracts.py --stage handoff

## Mappstruktur

- START_HERE.md: steg-for-steg startordning
- onboarding/: generator, guide och verifiering
- project_bootstrap/: goals, scope, constraints, assumptions, decision log
- knowledge_base/: domanregler, data, risker, referensmaterial
- context/: context authority, receipt och context-pack spec
- traceability/: goal coverage matrix
- contracts/: schemas + instances for goals, plan, coverage, handoff
- checks/: preflight checklist, validator och blocker-analys
- planner/: roadmap, phase, plan templates
- execution/: workflow, state machine, handoff, change request templates
- evals/: planner regression + agentic probe
- innovation/: asymmetric edge registry
- quality/: QA, drift guard, red thread, counterfactual review
- security/: prompt security policy
- prompts/: system core + rollprompter

## Rekommenderat arbetsflode

1. Context Gate
   Fyll bootstrap + knowledge base + context manifest
2. Plan Gate
   Skapa plan, fyll traceability, synka contracts, ko --stage plan
3. Build Gate
   Implementera inom plan-scope och folj state machine
4. QA Gate
   Kor quality-checklists + agentic probe
5. Handoff Gate
   Fyll handoff-template, synka handoff contract, ko --stage handoff

Se full gate-definition i execution/WORKFLOW.md.

## Vanliga kommandon

Plan-stage preflight:
py -3 checks/validate_contracts.py --stage plan

Full audit:
py -3 checks/validate_contracts.py --stage full

What blocks next step:
py -3 checks/what_blocks.py --target build

Wrapper for preflight:
powershell -ExecutionPolicy Bypass -File checks/run_preflight.ps1 -Stage plan

Onboarding verification:
py -3 onboarding/verify_onboarding.py

Agentic probe validation:
py -3 evals/run_agentic_probe.py --validate

## Neurodiverse review-material i repot

- TASK_LIST_NEURODIVERSE_REVIEW.md
- V2_REVIEW_BRAINSTORM_NEURODIVERSIAN.md
- my_neurodiverse_brain.md

Dessa dokument beskriver prioriterade forbattringar och kan exekveras stegvis i backloggen.

## Principer

1. Context first
2. Traceability always
3. Controlled creativity
4. Evidence over claims

## Nasta steg efter onboarding

1. Fyll alla [Fyll i] i project_bootstrap/ och knowledge_base/.
2. Uppdatera planner/ROADMAP.md och skapa exekverbara planer fran mallarna.
3. Hall contracts/instances/*.json synkade med faktisk projektstatus.
4. Kor preflight innan varje gate-transition.
