# Existing tools: what they do and where this one differs

Researched on 2026-12-08 with the GitHub search API and by reading the files of each repository (cloned read-only). Star counts are as seen that day. We did not run these tools; statements below come from their README and SKILL files.

| Project | Stars | License | Audience and approach | Limits we noticed |
|---|---|---|---|---|
| [evolsb/claude-legal-skill](https://github.com/evolsb/claude-legal-skill) | 529 | MIT | Legal professionals and developers. CUAD risk categories, market benchmarks, negotiation redlines, "position-aware" (buyer or seller) review, installed by `git clone` into a skills folder. | Business-contract oriented (NDAs, SaaS, M&A). Keyword search of its skill file finds no consumer, tenant or renter focus. Install needs a terminal. |
| [zubair-trabzada/ai-legal-claude](https://github.com/zubair-trabzada/ai-legal-claude) | 1,906 | none declared in the API | Claude Code plugin with 14 commands, 5 agents and PDF reporting: review, risks, plain-English translation, NDA and terms generation. Install via `curl ... \| bash`. | Claude Code only. README advertises a table of statistics ("82% of freelancers don't read contracts", "$10,000+ per bad clause") and a "Contract Safety Score" without sources. Install by piping a script to bash is hard for non-technical people. |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (legal / review-contract) | n/a | see repo | In-house legal teams: review against the organisation's own negotiation playbook, redlines, business impact. | Assumes a playbook and legal workflow; not aimed at the general public. |
| [donrami/employment-contract-review](https://github.com/donrami/employment-contract-review) | 1 | MIT | German employment contracts, verified citations of German and EU law, severity ratings, JSON report. | One contract type and one country by design. |
| Consumer "terms of service summariser" browser extensions (several small repos) | 0 to 8 | mixed | Summarise web terms and give a trust score. | Web pages only; scoring methods unclear; not skills. |

## Where Brain972 Fine Print is different (and where it is not)

Differences we can point to in the files:

1. **Written for the general public**, not for lawyers: plain-language output, consequences in the signatory's own numbers, questions to ask, no jargon without explanation.
2. **Exact quotation plus location for every point** as a hard rule, with an automatic checker in the repository.
3. **Three-level scale that forbids "safe"**, and no numeric "safety score".
4. **Country first**: legal statements require an identified country and an official source, otherwise "to verify".
5. **Contract text is data**: embedded instructions to the AI are reported to the user. We found no mention of this in the other skills' files by keyword search, which does not prove they ignore it.
6. **Three ways to use it** including copy-paste in any chat assistant, plus a plain website. No terminal needed.
7. **Published, reproducible tests with their limits**, including the finding that a plain assistant already detects most problems.

What we do **not** claim: better detection than the tools above (not tested head to head), legal accuracy in any country, or support for any assistant we did not test.

## Format reference

Agent Skills specification: <https://agentskills.io/specification>. Rules applied: `SKILL.md` with `name` (lowercase, hyphens, equal to the folder name) and `description` (up to 1,024 characters), body under 500 lines, detail moved to `references/` one level deep, optional `license` and `metadata`.
