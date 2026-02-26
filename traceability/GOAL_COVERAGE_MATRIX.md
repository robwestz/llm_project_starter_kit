# GOAL_COVERAGE_MATRIX

## Coverage Rules

1. Varje goal (Gx) måste ha minst: planerat work package, leveransartefakt, verifieringsbevis.
2. Om någon goal saknar täckning -> build får inte passera gate utan beslutad trade-off.

## Matrix

| Goal ID | Goal Summary | Plan Ref | Artifact Ref | Verification Ref | Status | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| G1 | Leverera fungerande API | WP-001 | artifact | verification | covered | |
| G2 | Säker autentisering | WP-002 | artifact | verification | partial | |

## Status Definitions

- covered: full täckning
- partial: minst ett element saknas
- missing: ingen giltig täckning

## Coverage Summary

- Covered goals: 1
- Partial goals: 1
- Missing goals: 0
- Coverage ratio: 50%

## Gate Decision

- Pass
- Decided by: onboarding
- Date: 2026-02-26
- Comment: Initial setup
