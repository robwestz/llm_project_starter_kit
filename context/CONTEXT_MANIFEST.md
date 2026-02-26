# CONTEXT_MANIFEST

## 1) Source Priority (highest wins)

1. project_bootstrap/01_goals.md
2. project_bootstrap/03_scope_and_non_goals.md
3. project_bootstrap/04_constraints.md
4. knowledge_base/02_domain_rules.md
5. knowledge_base/03_data_and_entities.md
6. planner/ROADMAP.md
7. planner/PLAN_TEMPLATE.md and derived plan docs
8. Other notes

Rule: Vid tvist vinner högre prioritet.

## 2) Source Registry

- Source: project_bootstrap
  Owner: [Fyll i]
  Last reviewed: 2026-02-26
  Freshness SLA (days): 7
  Trust level: high
  Notes: Projektets grundkontext

## 3) Conflict Resolution Policy

1. Logga konflikten i project_bootstrap/07_decision_log.md.
2. Eskalera till owner för högre prioriterad källa.
3. Besluta och dokumentera vald tolkning.
4. Uppdatera alla berörda filer.

## 4) Missing Context Policy

- Markera explicit `unknown`.
- Stoppa implementation som beror på datat.
- Skapa entry i project_bootstrap/05_assumptions_and_open_questions.md.

## 5) Context Update Cadence

- Build phase: review varannan dag
- QA phase: review innan varje release candidate

## 6) Context Freeze Marker

- Freeze state: open
- Freeze date: [N/A]
- Approved by: [N/A]

## 7) Relaterade filer

- `context/CONTEXT_PACK_SPEC.md`: Token-budget och hot/warm/cold-lager per steg.
- `context/generate_receipt.py`: Genererar CONTEXT_RECEIPT.md med vad som skickades till LLM.
