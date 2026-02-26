# AGENTIC TEST SUITE

Syfte: Ett agnostiskt testframework där LLM själv härleder testerna från kontext.
Om agenten inte kan identifiera de kritiska testerna utan att gissa, är det bevis på att knowledge_base är ofullständig.

## Koncept: "The Agentic Stress-Test & Context Validator"

Detta är inte vanliga enhetstester. Det är **Agentic Probes** – sonder som validerar både systemet och kontextens kvalitet.

## Fas 1: Context Integrity Check (SOTA Sentinel)

**Uppdrag:** Mappa `project_bootstrap/01_goals.md` mot `knowledge_base/`.

**Krav:**
- Varje testfall måste ha direkt spårbarhet till en domänregel i KB.
- Om agenten tvingas göra ett antagande som inte finns i `05_assumptions_and_open_questions.md` → **Context Bankruptcy**.

**Fail-condition:** Avbryt med `evals/agentic/IGNORANCE_REPORT.md` om antaganden krävs.

**Output:** Lista över testfall med traceability (Goal ID → KB-ref → Test).

## Fas 2: Chaos Scenarios (Neuro-Divergent Arkitekten)

**Uppdrag:** Skapa 3–5 "Chaos Scenarios" baserade på mönsterigenkänning i data-modellen och `execution/WORKFLOW.md`.

**Exempel:** "Vad händer med systemets koherens om en köpstark användare avbryter flödet mitt i steg 4?"

**Krav:**
- Scenarier som vanliga utvecklare missar.
- Koppling till `knowledge_base/03_data_and_entities.md` och `04_risks_and_compliance.md`.

**Output:** Chaos-scenarier med förväntat beteende och riskklass.

## Fas 3: Derive & Execute

**Uppdrag:** Identifiera de 3 mest kritiska sakerna som absolut inte får gå fel.

**Ignorance Report:** Om du inte kan identifiera dessa 3 utan att gissa – stoppa. Rapportera exakt vilka filer i knowledge_base som saknar information.

**Execute Simulation:** Simulera en interaktion som extremt krävande användare. Följ `execution/WORKFLOW.md`. Dokumentera i `evals/agentic/TEST_LOG.md`. Jämför mot `02_success_metrics.md`.

## Output-filer

| Fil | När | Innehåll |
|-----|-----|----------|
| `evals/agentic/IGNORANCE_REPORT.md` | Kontext otillräcklig | Vilka filer saknar vad, vilka antaganden krävdes |
| `evals/agentic/TEST_LOG.md` | Efter genomförd probe | Deriverade tester, resultat, jämförelse med metrics |
| `evals/agentic/AGENTIC_PROBE_RESULT.json` | Efter genomförd probe | Maskinläsbar sammanfattning (pass/fail, antal tester) |

## Körning

1. Ge `evals/agentic/AGENTIC_PROBE.md` till din agent tillsammans med project_bootstrap/ och knowledge_base/.
2. Agenten skriver till evals/agentic/TEST_LOG.md (eller IGNORANCE_REPORT.md vid Context Bankruptcy).
3. Validera: `py -3 evals/run_agentic_probe.py --validate`

## Självläkande feedback-loop

- **Kontext för svag** → IGNORANCE_REPORT → Fyll i KB, kör igen.
- **Tester passerar** → Kontext tillräcklig, process verifierad.
- **Tester failar** → Antingen implementation eller kontext (mål vs verklighet) behöver justeras.
