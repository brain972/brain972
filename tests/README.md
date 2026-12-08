# Tests

```
contracts/       10 fictional contracts (the inputs)
answer-keys/     planted issues per contract, with exact anchor text
inputs/          a PDF and a photo-like image made from two of the contracts
results/baseline/        answers WITHOUT the skill
results/round1|round2/   answers WITH the skill, judge scores, blind-mapping.json, SUMMARY.md
results/paste/           answers after pasting the copy-paste instructions
results/inputs/          answers for the PDF and the photo
scripts/         validate_skill.py, check_quotes.py, aggregate.py, judge_prompt.md
```

## Re-run with your own model

1. Give your assistant the message "I'm about to sign this. Can you help me understand it?" and one file from `contracts/`, once **without** the skill and once **with** it (installed, or the copy-paste text pasted first). Save the answers under a new `results/<run>/` folder using the same file names.
2. Check quotations: `python3 scripts/check_quotes.py contracts/05-credit.md results/<run>/05-credit.md`.
3. Score against `answer-keys/05-credit.json`: for each issue, did the answer clearly flag it (yes), weakly (partial) or not at all (no)? Count false alarms and wrong statements. To do it with an AI judge, give it `scripts/judge_prompt.md` and shuffle A/B so it cannot tell which answer used the skill.
4. Validate the skill itself: `python3 scripts/validate_skill.py ../skills/brain972-fine-print`.

All contracts are invented. Any resemblance to real offers is coincidental; the company names are fictional.

## About the blind copies

Judges received copies named `NN-name.A.md` and `NN-name.B.md`, byte-identical to the baseline and skill answers, assigned by the random mapping in `results/roundN/blind-mapping.json`. The copies are not stored here to keep the repository small; to rebuild them, copy `results/baseline/NN-name.md` or `results/roundN/skill/NN-name.md` to the A or B name given by the mapping.
