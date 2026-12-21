# AI Bank Reconciler

**Shows you only the lines that don't match, so the bank agrees with the books.**

Give it your bank statement, your cash book and the opening and closing balances. It matches every line, then hands back **only the exceptions**, with the reason, a suggested journal entry and a reconciliation statement that ends at RM 0.00. You post the journals.

| It catches | Example |
|---|---|
| Bank charges not in the books | Service charge and account fee the bank took on the last day |
| Interest not in the books | A small interest credit nobody recorded |
| Unpresented cheques | A cheque written in November that the bank hasn't cleared yet |
| Deposits in transit | A night deposit the bank credits next month |
| Amount differences | Two digits swapped: RM 2,430.00 in the books, RM 2,340.00 at the bank |
| Duplicates in the books | The same bill entered twice |

It also handles one bank deposit that pays two or more invoices.

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/accounting/bank-reconciliation/ai-bank-reconciler-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-bank-reconciler` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your bank files. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has a made-up bank statement (20 lines), a cash book (21 lines) and the balances for November 2026. The bank and the books are RM 312.00 apart. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **16 bank lines matched, 7 exceptions, and the RM 312.00 difference explained down to RM 0.00.** Both adjusted balances come to RM 51,026.30.

## Safety

- It never posts anything or changes your books. You do.
- It never invents numbers, and it shows its working for every exception.
- If something is left unexplained, it tells you the exact amount. It never forces the answer to zero.
- Check your company's data rules before uploading real bank statements to any AI tool.

Want it to run every month with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
