# Changelog

## 1.1.0 — "Understand your contract in 30 seconds"

- **New default: a quick answer of about 150 words** (about 30 to 40 seconds of reading): total commitment with the arithmetic (or "not calculable" and what is missing), duration, extra costs, how to leave, the three main points to watch (🔴/🟠, each tied to its clause), three questions to ask, and an offer of the full analysis. If there are more than three major risks, the others are listed in an extra line rather than hidden.
- **Full analysis on request** ("full analysis", "analyse complète"): unchanged depth and rules (exact quotes, obligations, financial and legal risks, contradictions, missing information, questions, wording to negotiate).
- The user writes no prompt: the skill answers as soon as a contract is shared.
- Contradictions between clauses show both figures; incomplete documents are reported as a point to watch; instructions aimed at AI assistants hidden in a document are reported first and never obeyed.
- Website: new promise, three-step path for beginners, interactive demo with a **Quick result** tab and a **Detailed analysis** tab (English and French, taken from a real two-turn run).
- Tests: 13 fictional contracts (3 new: incomplete document, contradictory clauses, hidden instructions), four conditions compared blind, calculation ground truth, reading-time measurement. See `docs/TEST-RESULTS.md`.
- Fix: the copy-paste text contained stray backslashes around a section name (`\"official-sources.md\"`); `tools/check_consistency.py` found it.
- Tools: `tools/check_consistency.py` (folder, ZIP and copy-paste text carry the same instructions), `tools/build_demo.py` (website demo).

## 1.0.1

- Shorter full reports (length target, table as index, details only for 🔴 and 🟠), quotation marks reserved for the contract's exact words.

## 1.0.0

- First public version: full analysis with exact quotes and a three-level scale.
