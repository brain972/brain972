# Install guide

You do **not** need any technical knowledge. Pick the method that matches your assistant. If you are unsure, use **Method 3 (copy and paste)**, which works in any chat assistant that can read the text you give it.

## Method 3 — Copy and paste (no installation)

1. Open <https://brain972.onrender.com/fine-print/> and press **Copy the instructions** (or open [`brain972-fine-print-prompt.txt`](../downloads/brain972-fine-print-prompt.txt), select everything and copy).
2. Open a new conversation with your assistant (ChatGPT, Claude, Gemini or another) and paste the text. Send it.
3. The assistant replies that it is ready. Now paste your contract, or attach the PDF or a photo if your assistant accepts them.
4. Read the quick answer (about 150 words, about 30 to 40 seconds). Reply "full analysis" for every risk with the exact quotes, or ask a follow-up question such as "How do I cancel?" or "Write the email with these questions."

Notes: the pasted text is long (about 3,600 words). Some free plans or small models may truncate it. If the answer ignores the format (🔴/🟠 points, or the quotations of the full analysis), paste the instructions again and ask: "Follow the Brain972 Fine Print instructions."

## Method 2 — ZIP download

1. Download [`brain972-fine-print.zip`](../downloads/brain972-fine-print.zip). Do not unzip it for upload.
2. In an app that accepts custom skills as a ZIP, upload it where the app asks for a skill. The archive contains one folder named `brain972-fine-print` at its root, with `SKILL.md` inside, which is the layout Anthropic documents for Claude.
3. Enable the skill, then give the assistant your contract.

Anthropic documents this for Claude apps: turn on code execution under Settings, Capabilities, then go to Customize, Skills and upload the ZIP ([Anthropic help center](https://support.claude.com/en/articles/12512198-use-custom-skills)). Menu names change over time; check the vendor's current help page.

## Method 1 — Native install of the folder (coding assistants)

Copy the folder `skills/brain972-fine-print/` into your assistant's skills folder. According to vendor documentation compiled by [Glasp](https://glasp.co/posts/agent-skills-what-they-are-and-where-they-work) (not verified by us):

| Assistant | Folder |
|---|---|
| Claude Code (personal) | `~/.claude/skills/brain972-fine-print/` |
| Claude Code (one project) | `.claude/skills/brain972-fine-print/` |
| Codex | `$HOME/.agents/skills/brain972-fine-print/` |
| Cursor | `~/.cursor/skills/` or `~/.agents/skills/` |
| VS Code with GitHub Copilot | `~/.copilot/skills/` or `.github/skills/` |

Then ask: "Use Brain972 Fine Print on this contract" and attach it.

## What we verified

See the table in the [README](../README.md#what-we-actually-tested-and-what-we-did-not). We have not installed the skill through each vendor's interface, so if a step above differs in your app, follow your app's own help page and tell us.

## Using it well

- Share the **whole** contract, including annexes and general conditions. The skill lists what is missing, but it cannot read what it does not receive.
- Photos: flat, well lit, one page per photo, all four corners visible. The assistant must tell you if something is unreadable.
- Do not share more personal data than needed. You can hide your ID number or IBAN before sharing.
- Tell the assistant your country if the contract does not state it. Without it, the skill stays at the level of the text.
- Never treat the result as a decision. For a large or long commitment, have a professional check the contract.
