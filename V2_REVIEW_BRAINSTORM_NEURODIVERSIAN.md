# V2 Review + Brainstorm (Neurodiversian Lens)

Syfte: reviewa v1-kitet och ta fram v2-riktning med hog stringens, lag drift och stark edge.

---

## Pass 1: Nitiska SOTA-Sentinelen (Review)

### Critical Findings

1. Ingen maskinlasbar context contract.
   - Observation: hela kitet ar markdown-baserat utan schema-validering.
   - Konsekvens: planer kan se "korrekta" ut men sakna obligatoriska falt utan att nagon gate failar.
   - V2-fix: lagg till `contracts/*.schema.json` + preflight-check som blockerar execution vid schemafel.

2. Ingen context-manifest med auktoritetsordning.
   - Observation: `START_HERE` och KB beskriver vad som ska fyllas, men inte vilken kalla som vinner vid konflikt.
   - Konsekvens: LLM kan drifta mellan motstridiga filer.
   - V2-fix: `context/CONTEXT_MANIFEST.md` med source priority, freshness, owner och conflict-policy.

3. Ingen token-budget eller context-pack-strategi.
   - Observation: stor KB antas kunna lasas utan styrning.
   - Konsekvens: lost-in-the-middle och slumpartad kontextviktning i langa sessioner.
   - V2-fix: `context/CONTEXT_PACK_SPEC.md` med hot/warm/cold-lager och max-budget per steg.

4. Drift guard ar manuell, inte verifierbar.
   - Observation: `quality/DRIFT_GUARD.md` ar stark text, men saknar hard gate.
   - Konsekvens: processen kan "passta" driftkontroll utan evidens.
   - V2-fix: obligatorisk `drift_report.json` + checklista som parseras av preflight.

### High Findings

5. Ingen explicit prompt-injection/untrusted-source policy.
   - V2-fix: `security/PROMPT_SECURITY_POLICY.md` + trust-level per kalla.

6. Ingen regressionsharness for planner-kvalitet.
   - V2-fix: `evals/planner_regression_cases.md` och scoring mall for consistency over time.

7. Ingen state machine for fasovergangar.
   - V2-fix: `execution/STATE_MACHINE.md` med tillstand, transitions, block conditions.

8. Ingen kravmatris mellan goals -> plans -> leverans.
   - V2-fix: `traceability/GOAL_COVERAGE_MATRIX.md` + pass/fail-regel.

### Medium Findings

9. Kreativ variation ar implicit men inte styrd.
   - V2-fix: "Diverge/Converge"-protokoll (2-3 alternativ krav innan val).

10. Handoff saknar strukturerad confidence-score.
   - V2-fix: lagg till confidence + remaining uncertainty i handoffmallen.

---

## Pass 2: Neuro-Divergenta Arkitekten (Brainstorm)

Fokus: asymmetrisk edge med liten extra kodkostnad.

### 12 High-Edge Ideas

1. Context Linter:
   auto-flaggar vaga goals, motsagelser och saknade kopplingar.

2. Drift Challenge Mode:
   en intern "djavulens advokat"-prompt som attackerar planens logik innan build.

3. Goal Coverage Heatmap:
   visualiserar vilka goals som ar over-/underrepresenterade i tasks.

4. Unknowns Dashboard:
   samlar alla `open questions` och visar blockeringsgrad per plan.

5. Decision Pressure Index:
   markerar var for manga osakerheter kumuleras i samma fas.

6. Novelty Guard:
   krav pa minst ett "non-obvious alternative" vid strategiska beslut.

7. Context Freshness Score:
   varje KB-kalla far "fresh/stale" status med auto varning.

8. Plan Entropy Score:
   detekterar nar planen blir for generell och tappar exekverbar precision.

9. Buyer-Problem Radar:
   tvingar fram en "high-value user pain" koppling innan features accepteras.

10. Asymmetric Edge Registry:
   lista ideer med impact/effort/moat, uppdateras per fas.

11. Handoff Completeness Checker:
   validerar att handoff innehaller evidence, risks, next steps.

12. Counterfactual Review:
   "om detta misslyckas om 90 dagar, varfor?" for att hitta dolda svagheter.

---

## V2 Blueprint (Recommended)

### Wave A (snabb, 1 dag)

1. `context/CONTEXT_MANIFEST.md`
2. `traceability/GOAL_COVERAGE_MATRIX.md`
3. `execution/STATE_MACHINE.md`
4. uppdatera handoff-template med confidence + uncertainty

### Wave B (2-3 dagar)

1. `contracts/` med schemas for:
   - goals
   - plan
   - handoff
2. `checks/PREFLIGHT_CHECKLIST.md` som hard gate
3. `security/PROMPT_SECURITY_POLICY.md`

### Wave C (3-5 dagar)

1. `evals/planner_regression_cases.md`
2. `innovation/ASYMMETRIC_EDGE_REGISTRY.md`
3. `quality/COUNTERFACTUAL_REVIEW.md`

---

## Commercial-Grade Delta From V1 To V2

For att ga fran "bra processmall" till "kommersiellt gangbart framework":

1. Fran textregler -> exekverbara gates.
2. Fran implicit kontext -> explicit context authority.
3. Fran allman kvalitet -> matbar och regressionstestad kvalitet.
4. Fran "undvik drift" -> tvingad anti-drift med evidens.

---

## Suggested Next Move

Bygg `v2-alpha` genom att implementera Wave A fullt ut och validera i ett skarpt pilotprojekt.
