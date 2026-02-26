# Evals

Syfte: minska planeringsdrift over tid genom aterkommande regressionstester
av planner-kvalitet, samt agentic probe for kontextvalidering.

## Agentic Probe (agnostiskt testframework)

Agenten harleder testerna fran kontext. Om den inte kan – Context Bankruptcy.

- Spec: `evals/agentic/AGENTIC_TEST_SUITE.md`
- Instruktion (allt-i-ett): `evals/agentic/AGENTIC_PROBE.md`
- Kor: Ge `evals/agentic/AGENTIC_PROBE.md` till agenten (+ project_bootstrap, knowledge_base), validera med `py -3 evals/run_agentic_probe.py --validate`
- Output: `evals/agentic/TEST_LOG.md` eller `evals/agentic/IGNORANCE_REPORT.md`

## Planner regression

- Regression cases
- Baseline score
- Senaste score
- Forklarad diff

## Grundregel

Ingen overgang till build utan dokumenterad regressionskoll av planen.
