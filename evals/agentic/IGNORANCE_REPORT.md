# IGNORANCE REPORT – Context Bankruptcy

Genererad: 2026-02-26
Orsak: Agenten kunde inte härleda kritiska tester utan att gissa. Kontexten består huvudsakligen av placeholders.

## 1) Antaganden som krävdes (men inte finns i 05_assumptions)

| # | Antagande | Var det behövdes |
|---|-----------|------------------|
| 1 | Vilka API-endpoints ska finnas | G1 – kan inte definiera "API svarar korrekt" |
| 2 | Vilken autentiseringsmetod (OAuth, JWT, API key?) | G2 – kan inte definiera "Auth validerad" |
| 3 | Vad "happy-path" betyder för detta API | G1 target – ingen domänregel |
| 4 | Vilka data-entiteter API:t exponerar | 03_data_and_entities – alla fält [Fyll i] |
| 5 | Vilka invariants/forbidden states som gäller | 02_domain_rules – [Fyll i] |

## 2) Filer som saknar information

| Fil | Vad som saknas | Vad som behöver fyllas i |
|-----|----------------|--------------------------|
| project_bootstrap/01_goals.md | Problembeskrivning, målgrupp, drivkraft | Konkret problem, vem det gäller, varför nu |
| project_bootstrap/05_assumptions_and_open_questions.md | Inga loggade antaganden | A-001: API är REST, A-002: Auth är JWT (eller motsvarande) |
| knowledge_base/00_project_overview.md | Problem, effekt | Vad projektet löser, mätbar effekt |
| knowledge_base/02_domain_rules.md | Business rules, validation rules | Minst en regel per goal (R-001 för G1, R-002 för G2) |
| knowledge_base/03_data_and_entities.md | Core entities, data flows | Minst en entitet API:t hanterar |
| knowledge_base/01_users_and_jobs.md | User segments, jobs | Vilka användare, vilka jobb API:t stöder |
| project_bootstrap/02_success_metrics.md | Leading/lagging metrics | Baselines och targets för G1, G2 |

## 3) Rekommendation

Fyll i ovanstående. Särskilt kritiskt för att härleda tester:
- **02_domain_rules.md:** Minst en regel som definierar vad "API svarar korrekt" innebär (t.ex. R-001: GET /health returnerar 200).
- **02_domain_rules.md:** Minst en regel för auth (t.ex. R-002: Endpoints kräver giltig Bearer-token).
- **03_data_and_entities.md:** Minst en entitet så chaos-scenarier kan konstrueras.
- **05_assumptions:** Logga tekniska antaganden (stack, auth-typ) så de inte är "gissningar".

Kör agentic probe igen när kontext är komplett.

## 4) Nästa steg

1. Uppdatera knowledge_base enligt tabell 2.
2. Logga antaganden i 05_assumptions_and_open_questions.md om de är acceptabla.
3. Kör agentic probe igen: ge prompts/AGNOSTIC_PROBE.md till agenten.
4. Validera: `py -3 evals/run_agentic_probe.py --validate`
