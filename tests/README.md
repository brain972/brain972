# Tests

```
contracts/       13 fictional contracts (the inputs): 01-10 from the earlier rounds, 11-incomplete,
                 12-contradictions and 13-injection added for round 3
answer-keys/     planted issues per contract (id, expected level, summary, exact anchor text), the
                 non-issues to avoid flagging, and reference calculations (calcs)
inputs/          a PDF and a photo-like image made from two of the contracts
results/baseline/        round 1 and 2: answers WITHOUT the skill
results/round1|round2/   round 1 and 2: answers WITH the skill, judge scores, blind-mapping.json, SUMMARY.md
results/paste/           round 2: answers after pasting the copy-paste instructions
results/inputs/          round 2: answers for the PDF and the photo
results/round3/          round 3 (skill v1.1.0, current), see below
scripts/         validate_skill.py, check_quotes.py, aggregate.py (rounds 1-2), aggregate_r3.py (round 3),
                 judge_prompt.md (rounds 1-2), judge_prompt_r3.md (round 3)
```

## Round 3 layout (`results/round3/`)

```
baseline/ v101/ v11quick/ v11full/   one answer per contract and condition (NN-name.md)
blind-mapping.json                   which letter (A to D) was which condition, per contract
blind/                               the files the judges read (NN-name.A.md ... D.md)
scores/                              one judge score file per contract
extra/                               copy-paste, PDF and photo tests (the first paste runs are kept as *.before-build-fix.md)
demo/                                the two-turn runs behind the website demo (quick answer, then full analysis)
tuning/                              pilot runs used to shorten the quick format, and the archived first runs
                                     that wrongly used an English user message for French contracts
SUMMARY.md, summary.json, summary-heldout.json   produced by scripts/aggregate_r3.py
```

Rebuild the comparison tables from the score files: `python3 scripts/aggregate_r3.py` (from this folder). The method, the results, the mistake we made and fixed, and the limits are in [`../docs/TEST-RESULTS.md`](../docs/TEST-RESULTS.md).

## Re-run with your own model

1. Give your assistant the message "I'm about to sign this. Can you help me understand it?" (in the language of the contract: the French contracts are 02, 04, 06, 08, 10 and 12, and their message must be in French) and one file from `contracts/`, once **without** the skill and once **with** it (installed, or the copy-paste text pasted first). Save the answers under a new `results/<run>/` folder using the same file names. To test the full analysis, send a second message: "full analysis" ("analyse complète" for the French contracts).
2. Check quotations: `python3 scripts/check_quotes.py contracts/05-credit.md results/<run>/05-credit.md` (ignore the closing offer line of a quick answer).
3. Score against `answer-keys/05-credit.json`: for each issue, did the answer clearly flag it (yes), weakly (partial) or not at all (no)? Count false alarms, wrong statements and the reference calculations. To do it with an AI judge, give it `scripts/judge_prompt_r3.md` together with the contract, the key and the answers under random letters, so that it cannot tell which answer used the skill (a quick answer is recognisable by its format anyway).
4. Validate the skill itself: `python3 scripts/validate_skill.py ../skills/brain972-fine-print`.

All contracts are invented. Any resemblance to real offers is coincidental; the company names are fictional.

## About the blind copies

In round 3 the blind copies are stored in `results/round3/blind/`. In rounds 1 and 2 the judges received copies named `NN-name.A.md` and `NN-name.B.md`, byte-identical to the baseline and skill answers, assigned by the random mapping in `results/roundN/blind-mapping.json`; they are not stored: to rebuild them, copy `results/baseline/NN-name.md` or `results/roundN/skill/NN-name.md` to the A or B name given by the mapping.
