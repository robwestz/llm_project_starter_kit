# Agentic Probe

Agnostiskt testframework dar LLM sjalv harleder testerna fran kontext.

## Filer

- `AGENTIC_TEST_SUITE.md` – Spec och protokoll
- `TEST_LOG.md` – Mall och output for testresultat
- `IGNORANCE_REPORT.md` – Output vid Context Bankruptcy
- `AGENTIC_PROBE_RESULT.json` – Maskinlasbar sammanfattning

## Korning

Ge `evals/agentic/AGENTIC_PROBE.md` till agenten tillsammans med project_bootstrap/ och knowledge_base/. Validera med `py -3 evals/run_agentic_probe.py --validate`.
