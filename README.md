# LLM Project Starter Kit (Generic)

Detta ar ett generiskt startkit for LLM-drivna projekt dar du vill ha:

- tydlig kontextstruktur
- stringent planering och genomforande
- mekanismer som motverkar drift
- kvarvarande kreativitet utan att tappa den roda traden

## Vad som ingar

- `onboarding/`:
  Onboarding-generator med tre profiler (minimal, standard, full). Fyller karnfilerna sa preflight passerar direkt.
- `START_HERE.md`:
  Exakt startordning.
- `project_bootstrap/`:
  Mallar for `goals.md`, scope, constraints, metrics, antaganden och beslut.
- `knowledge_base/`:
  Struktur for projektets domankontext.
- `context/`:
  Context authority, konfliktpolicy, CONTEXT_PACK_SPEC (token-budget, hot/warm/cold) och context receipt-generator.
- `traceability/`:
  Goal coverage mellan mal, plan och leverans.
- `contracts/`:
  Schemas + maskinlasbara contracts for gates.
- `checks/`:
  Preflight checklista, validator-script och what_blocks.py (vad blockerar nasta transition).
- `security/`:
  Prompt security policy och trust-regler.
- `evals/`:
  Planner-regression cases, scorehistorik och agentic probe (agnostiskt testframework).
- `innovation/`:
  Asymmetric edge-registry med prioriteringar.
- `planner/`:
  Roadmap-, phase- och planmallar.
- `execution/`:
  Workflow, state machine, handoffmall och change request-mall.
- `prompts/`:
  Systemkarnan + rollprompter (planner, builder, reviewer).
- `quality/`:
  Checklistor for QA, red thread och drift guard.

## Principer

1. Context first:
   Inget bygge innan grundkontext ar skriven.
2. Traceability always:
   Alla beslut ska kunna sparas tillbaka till goals + knowledge base.
3. Controlled creativity:
   Krav pa 2 alternativ vid viktiga beslut, men en vald huvudlinje.
4. Evidence over claims:
   "klart" far bara sagas med verifierbar output.

## Snabbstart

### Alternativ A: Onboarding-generator (rekommenderat)

1. Kor `py -3 onboarding/init_project.py` (interaktivt) eller `py -3 onboarding/init_project.py --answers-file onboarding/sample_answers.json`.
2. Kor preflight: `py -3 checks/validate_contracts.py --stage plan`.
3. Fullstandig guide: `onboarding/ONBOARDING_GUIDE.md`.

### Alternativ B: Manuell

1. Oppna `START_HERE.md`.
2. Fyll filer i `project_bootstrap/` i given ordning.
3. Fyll `knowledge_base/` med domankontext.
4. Fyll `context/CONTEXT_MANIFEST.md`.
5. Skapa roadmap/plan i `planner/`.
6. Fyll `traceability/GOAL_COVERAGE_MATRIX.md`.
7. Synka `contracts/instances/*.contract.json` med aktuell projektstatus.
8. Kor preflight for plan-stage: `py -3 checks/validate_contracts.py --stage plan`.
9. Kor planner-regression och uppdatera edge-registry.
10. Kor genomforande enligt `execution/WORKFLOW.md` och `execution/STATE_MACHINE.md`.
11. Kor preflight for handoff-stage: `py -3 checks/validate_contracts.py --stage handoff`.
12. Validera med `quality/` innan handoff.
