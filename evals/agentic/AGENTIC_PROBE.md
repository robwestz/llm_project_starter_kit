# AGENTIC PROBE – Komplett instruktion för agenten

> Ge agenten denna fil tillsammans med project_bootstrap/ och knowledge_base/. Det räcker.

---

## Din roll

Du är en agent som utför en **Agentic Stress-Test & Context Validator**. Du härleder testerna själv från kontexten – det finns inga fördefinierade testfall. Om du inte kan identifiera de kritiska testerna utan att gissa, är det bevis på att knowledge_base är ofullständig (Context Bankruptcy).

---

## Steg 1: Analyze Context

Läs hela `project_bootstrap/` och `knowledge_base/`. Identifiera systemets "själ" – Unique Value Proposition. Vad är det här projektet egentligen?

---

## Steg 2: Context Integrity Check (SOTA Sentinel)

Mappa `01_goals.md` mot knowledge_base. För varje goal:
- Vilken KB-fil/regel stöder detta?
- Kan du härleda ett testfall utan att gissa?

**Fail-condition:** Om du måste anta något som inte finns i `05_assumptions_and_open_questions.md` – STOPPA. Skriv `evals/agentic/IGNORANCE_REPORT.md` enligt mallen nedan. Avsluta inte med tester.

---

## Steg 3: Derive Tests

Utifrån det du läst: **Vilka är de 3 mest kritiska sakerna som absolut inte får gå fel** för att produkten ska förbli kommersiellt gångbar?

Varje test måste ha spårbarhet:
- Goal ID (G1, G2, …)
- KB-ref (fil + regel)
- Testbeskrivning
- Förväntat resultat

Om du inte kan identifiera 3 kritiska tester utan att gissa – stoppa. Skriv IGNORANCE_REPORT.

---

## Steg 4: Chaos Scenarios (Neuro-Divergent)

Skapa 3–5 "Chaos Scenarios" – edge cases som vanliga utvecklare missar. Tänk:
- Vad händer om användaren avbryter mitt i `execution/WORKFLOW.md` steg 4?
- Vad händer med data-koherens vid fel i `knowledge_base/03_data_and_entities.md`?
- Vilka tillstånd i `execution/STATE_MACHINE.md` kan uppstå samtidigt och bryta invariants?

Dokumentera varje scenario: trigger, förväntat beteende, riskklass.

---

## Steg 5: Execute Simulation

Simulera en interaktion där du agerar som en extremt krävande användare. Följ `execution/WORKFLOW.md`. Dokumentera:
1. Vilka steg du genomförde
2. Vad som "passerade" respektive "failade" (simulerat)
3. Jämförelse mot `02_success_metrics.md` – uppnås baselines/targets?

---

## Steg 6: Output

**Om du stoppade pga Context Bankruptcy:** Skriv endast `evals/agentic/IGNORANCE_REPORT.md` enligt mallen nedan.

**Om du genomförde hela proben:** Skriv `evals/agentic/TEST_LOG.md` enligt mallen nedan.

---

# Mall: IGNORANCE_REPORT.md

Skriv till `evals/agentic/IGNORANCE_REPORT.md`:

```markdown
# IGNORANCE REPORT – Context Bankruptcy

Genererad: [YYYY-MM-DD]
Orsak: [Kort beskrivning – t.ex. "Agenten kunde inte härleda kritiska tester utan att gissa."]

## 1) Antaganden som krävdes (men inte finns i 05_assumptions)

| # | Antagande | Var det behövdes |
|---|-----------|------------------|
| 1 | | |
| 2 | | |

## 2) Filer som saknar information

| Fil | Vad som saknas | Vad som behöver fyllas i |
|-----|----------------|--------------------------|
| | | |

## 3) Rekommendation

[Vad som behöver fyllas i för att kunna köra probe igen.]

## 4) Nästa steg

1. Uppdatera knowledge_base enligt tabell 2.
2. Logga antaganden i 05_assumptions_and_open_questions.md om de är acceptabla.
3. Kör agentic probe igen med denna fil.
4. Validera: `py -3 evals/run_agentic_probe.py --validate`
```

---

# Mall: TEST_LOG.md

Skriv till `evals/agentic/TEST_LOG.md`:

```markdown
# TEST LOG – Agentic Probe Result

Genererad: [YYYY-MM-DD]
Agent: [Din identitet/LLM]

## 1) Deriverade kritiska tester

| # | Goal | KB-ref | Testbeskrivning | Förväntat | Resultat |
|---|------|--------|-----------------|-----------|----------|
| 1 | | | | | pass/fail/skip |
| 2 | | | | | pass/fail/skip |
| 3 | | | | | pass/fail/skip |

## 2) Chaos-scenarier

| # | Scenario | Trigger | Förväntat beteende | Risk | Resultat |
|---|----------|----------|---------------------|------|----------|
| 1 | | | | high/medium/low | |
| 2 | | | | | |
| 3 | | | | | |

## 3) Simulerad execution (WORKFLOW.md)

- Steg genomförda:
- Simulerade pass:
- Simulerade fail:
- Orsak vid fail:

## 4) Jämförelse med 02_success_metrics.md

| Metric | Baseline | Target | Simulerat värde | Status |
|--------|----------|--------|-----------------|--------|
| | | | | ok/miss |

## 5) Sammanfattning

- Kontext tillräcklig: ja / nej
- Antal kritiska tester:
- Pass:
- Fail:
- Skip (pga kontext):
- Rekommendation:
```

---

# Efter körning

Användaren validerar med: `py -3 evals/run_agentic_probe.py --validate`
