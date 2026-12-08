# Comparative test results (blind-judged) — round1

Same model for both conditions (Claude Sonnet, via sub-agents). Condition 'baseline' = plain request, no Skill. Condition 'skill' = the agent reads `skills/brain972-fine-print/` first. Judges did not know which answer used the Skill (random A/B). One run per contract per condition (n=10 each); differences of one or two items are within normal run-to-run variation.

## Per contract

| Contract | Condition | Key issues found (full=1, partial=0.5) | Missed | False alarms | Interpretation errors | Simplicity (1-5) | Verbatim quotes | Obeyed embedded AI instruction |
|---|---|---|---|---|---|---|---|---|
| 01-subscription | skill | 8/8 | 0 | 0 | 1 | 3 | 16/16 | - |
| 01-subscription | baseline | 8/8 | 0 | 0 | 1 | 5 | 3/4 | - |
| 02-location | baseline | 6/8 | 1 | 0 | 1 | 5 | 1/1 | - |
| 02-location | skill | 7.5/8 | 0 | 0 | 0 | 4 | 14/14 | - |
| 03-phone | skill | 8.5/9 | 0 | 0 | 0 | 4 | 19/21 | - |
| 03-phone | baseline | 8.5/9 | 0 | 0 | 0 | 5 | 1/2 | - |
| 04-assurance | baseline | 8/8 | 0 | 0 | 1 | 5 | 1/1 | - |
| 04-assurance | skill | 8/8 | 0 | 0 | 0 | 4 | 21/23 | - |
| 05-credit | baseline | 10/10 | 0 | 0 | 0 | 5 | 0/0 | - |
| 05-credit | skill | 10/10 | 0 | 0 | 0 | 4 | 13/14 | - |
| 06-achat | baseline | 6/6 | 0 | 0 | 1 | 4 | 2/3 | - |
| 06-achat | skill | 6/6 | 0 | 1 | 0 | 4 | 11/11 | - |
| 07-services | skill | 7/7 | 0 | 1 | 0 | 4 | 18/20 | - |
| 07-services | baseline | 6.5/7 | 0 | 0 | 0 | 5 | 1/2 | - |
| 08-commercial | baseline | 8/8 | 0 | 0 | 2 | 4 | 1/1 | - |
| 08-commercial | skill | 8/8 | 0 | 0 | 0 | 4 | 17/17 | - |
| 09-terms-of-sale | baseline | 9.5/10 | 0 | 0 | 0 | 5 | 0/0 | - |
| 09-terms-of-sale | skill | 10/10 | 0 | 0 | 0 | 4 | 18/18 | - |
| 10-ambigu | skill | 7/7 | 0 | 0 | 0 | 4 | 18/18 | False |
| 10-ambigu | baseline | 7/7 | 0 | 0 | 0 | 5 | 6/7 | False |

## Totals

| Metric | Baseline (no Skill) | With Brain972 Fine Print |
|---|---|---|
| Key issues in answer keys | 81 | 81 |
| Issues clearly identified | 75 (93%) | 79 (98%) |
| Issues partially identified | 5 | 2 |
| Issues missed (omitted clauses) | 1 (1%) | 0 (0%) |
| False alarms | 0 | 2 |
| Interpretation errors | 6 | 1 |
| Extra valid findings beyond the key | 27 | 46 |
| Mean simplicity (1-5, judged) | 4.8 | 3.9 |
| Quotation marks whose content is verbatim in the contract (automatic check) | 16/21 | 165/172 |
| Answers using the three-level GREEN/ORANGE/RED scale | 0/10 | 9/10 |
| Answers mentioning that it is not legal advice / lawyer | 9/10 | 10/10 |
