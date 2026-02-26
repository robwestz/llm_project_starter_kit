# Task List – Neurodiverse Review (SOTA Sentinel + Neuro-Divergent)

Uppdaterad från review med `my_neurodiverse_brain.md` 2026-02-26.

---

## SOTA Sentinel – Systemisk entropi och anomalier

### 1. Integrera persona-filen i processen

- [ ] Flytta `my_neurodiverse_brain.md` till `prompts/NEURODIVERSE_BRAIN.md` (eller `evals/review_personas.md`)
- [ ] Uppdatera WORKFLOW.md: lägg till steg "För review: använd prompts/NEURODIVERSE_BRAIN.md"
- [ ] Uppdatera referenser i README/START_HERE om filen flyttas

### 2. Goals-synk-check i preflight

- [ ] Lägg till validering i `checks/validate_contracts.py`: jämför goal-nycklar i `01_goals.md` med `goals.contract.json`
- [ ] Fail om goal-ID:n skiljer sig mellan filerna
- [ ] Dokumentera i PREFLIGHT_CHECKLIST.md

### 3. Context Linter

- [ ] Skapa `checks/context_linter.py` som parsar goals, scope, KB, plan
- [ ] Flagga: vaga formuleringar, goals utan plan-ref, plan-refs utan goal, motsägelser mellan filer
- [ ] Output: varningar (ej blockerande i v1)
- [ ] Integrera som valfritt steg i preflight eller separat kommando

---

## Neuro-Divergent – Mönster och asymmetrisk fördel

### 4. Persona-injection i AGENTIC_PROBE

- [ ] Inkludera SOTA Sentinel- och Neuro-Divergent-beskrivningarna från `my_neurodiverse_brain.md` i `evals/agentic/AGENTIC_PROBE.md`
- [ ] Placera under "Din roll" – agenten får båda perspektiven i samma fil
- [ ] Uppdatera steg 2 (Context Integrity) och steg 4 (Chaos Scenarios) med persona-referenser

### 5. Ignorance → Onboarding-loop

- [ ] Lägg till `--from-ignorance` i `evals/run_agentic_probe.py`
- [ ] När IGNORANCE_REPORT finns: parsar filen och skapar `evals/agentic/KB_FILL_CHECKLIST.md`
- [ ] Checklistan innehåller konkreta punkter från "Filer som saknar information"
- [ ] Dokumentera i AGENTIC_PROBE.md och evals/README.md

### 6. Review-persona vid onboarding

- [ ] Lägg till fråga i `onboarding/init_project.py`: "Vilken review-lens? 1) SOTA Sentinel 2) Neuro-Divergent 3) Båda"
- [ ] Skapa templates för `prompts/REVIEW_PERSONA.md` per val
- [ ] Generera REVIEW_PERSONA.md vid onboarding baserat på val
- [ ] Uppdatera sample_answers.json och ONBOARDING_GUIDE.md

---

## Övrigt

### 7. Dokumentation

- [ ] Uppdatera START_HERE: "Före handoff: ge evals/agentic/AGENTIC_PROBE.md till agenten"
- [ ] Överväg `run_full_qa.py` som listar alla QA-steg inkl. agentic probe (valfritt)

### 8. Verifiering

- [ ] Kör preflight efter goals-synk-check
- [ ] Kör onboarding efter review-persona-tillägg
- [ ] Kör agentic probe med uppdaterad AGENTIC_PROBE (persona-injection)

---

## Prioritering (rekommenderad ordning)

| # | Task | Effort | Impact |
|---|------|--------|--------|
| 1 | Persona-injection i AGENTIC_PROBE | Låg | Hög |
| 2 | Flytta persona-fil + WORKFLOW | Låg | Medium |
| 3 | Goals-synk-check | Medium | Hög |
| 4 | Ignorance → KB_FILL_CHECKLIST | Medium | Hög |
| 5 | Review-persona vid onboarding | Medium | Medium |
| 6 | Context Linter | Hög | Medium |
| 7 | Dokumentation | Låg | Låg |
