# AI Invoice Chaser

**Gets your overdue invoices paid, without the awkward chasing.**

Give it your invoice list, the payments you've received and your chasing rules. It works out who still owes you, sorts each customer by how late they are, and drafts one polite reminder per customer in your tone. You read them and tap send.

| It handles | What it does |
|---|---|
| Unpaid invoices | Matches your payments, so you never chase someone who already paid |
| Part payments | Chases only the balance and says thank you for what was paid |
| Stages | Friendly at 1 to 14 days, firm at 15 to 44, final notice at 45+ (you can change these) |
| One message per customer | Groups all their overdue invoices into a single message |
| Disputed invoices and do-not-chase customers | Held back and flagged for you, never chased |
| Odd items | Flags payments that match nothing, credit notes, and invoices not yet due |

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/accounting/invoice-chaser/ai-invoice-chaser-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-invoice-chaser` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your invoice files. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has 13 made-up rows (12 invoices and 1 credit note), 5 payments and a set of chasing rules. Today's date for the sample is 23 Dec 2026. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **RM 48,000.00 overdue across 9 invoices**, of which **RM 35,100.00 is chased now: 5 customers** (3 final notice, 1 firm, 1 friendly). Fajar Clinic (disputed) and Gemilang Trading (do not chase) are held back, and the RM 2,000.00 payment from Taman Jaya Enterprise is flagged because it matches no invoice.

## Safety

- It never sends anything. You read every message and you send it.
- It never invents numbers, and it shows its working for every flag.
- It never threatens legal action. That is your decision.
- Check your company's data rules before uploading real customer lists to any AI tool.

Want it to run every day with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
