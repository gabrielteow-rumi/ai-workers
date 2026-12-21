# AI Payroll Checker

**One wrong overtime figure, and the whole payroll is wrong. This catches it first.**

Give it your draft payroll, the timesheets and your pay rules. It recomputes every line and hands back two things: the people who are **OK**, and the people who are **flagged, with the numbers side by side and the corrected figure**. You press LOCK.

| Check | Catches |
|---|---|
| Overtime pay | OT pay that doesn't equal hours x your rate |
| Overtime hours | OT hours in payroll that don't match the timesheet |
| Allowances | An allowance paid to someone who isn't eligible |
| Unpaid leave | Unpaid leave days that were never deducted |
| New joiners and leavers | Part-month staff who weren't pro-rated |
| Arithmetic | Gross or net that doesn't add up |
| People | Anyone in the timesheets but missing from payroll, or the other way round |
| Statutory deductions | Checked only against the rate table you supply |

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/accounting/payroll-check/ai-payroll-checker-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-payroll-checker` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your payroll files. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has a made-up December 2026 payroll for 10 employees, the timesheets and the pay rules. 6 employees are correct; 4 have a problem. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **6 OK, 4 flagged** (Dewi's OT paid at the wrong rate, Emir's OT hours don't match the timesheet, Farah's allowance isn't allowed, Gopal's unpaid leave wasn't deducted). The draft net payroll is **RM 370.13 too high**.

The contribution rate in the sample is a simplified practice rate, not an official one.

## Safety

- It never changes, approves or pays payroll. You do.
- It never invents numbers, and it shows its working for every flag.
- It never uses its own memory of EPF, SOCSO, EIS or tax rates. It checks only against the table you give it. Always confirm statutory rates with the official source.
- Check your company's data rules before uploading real payroll to any AI tool.

Want it to run every month with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
