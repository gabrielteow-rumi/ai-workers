# AI Accountant

**Stops your company paying the same claim twice.**

Give it your staff claims, the receipts and your claim policy. It checks every claim six ways and hands back two lists: **ready to approve** and **flagged, with the reason**. You press approve.

| Check | Catches |
|---|---|
| Receipt | Claims with no receipt, or one it can't read |
| Amount | Claimed amount that doesn't match the receipt |
| Policy | Claims over your limit |
| Duplicate | The same trip, meal or receipt claimed twice, even by different people |
| Late | Claims submitted after your deadline |
| Category | A receipt that doesn't match the claimed category |

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/accounting/claims-checker/ai-accountant-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-accountant` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your claims files. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has 10 made-up claims, 9 receipts and a policy. 5 claims are clean; 5 have a problem. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **5 ready (RM 285.40), 5 flagged (RM 871.40 held back)**, including the duplicate ride (trip #48213, claimed twice).

## Safety

- It never approves or pays anything. You do.
- It never invents numbers, and it shows its working for every flag.
- Check your company's data rules before uploading real receipts to any AI tool.

Want it to run every day with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
