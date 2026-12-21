<p align="center"><img src="docs/assets/rumi-logo.png" height="40" alt="RUMI"></p>

<h1 align="center">AI Workers</h1>

<p align="center"><b>Free AI workers you can copy into Claude, ChatGPT, Codex or Grok in 2 minutes.</b><br>
Each one does one real job: you give it the messy work, it hands back a clean answer for you to approve.</p>

<p align="center">
<a href="https://gabrielteow-rumi.github.io/ai-workers/">Website (no code needed)</a> ·
<a href="#the-workers">The workers</a> ·
<a href="#how-to-use-one">How to use one</a> ·
<a href="docs/autopilot.md">Run it on autopilot</a>
</p>

---

## Why this exists

Most "AI agent" repos teach you to build a system. These don't. Each worker here solves **one problem a real job has every week**, such as claims paid twice, leads not followed up or invoices not chased. You can try it today with the free AI tool you already use.

- **One worker, one job.** Clear input, clear output, a human approves.
- **Works in 5 places:** Claude, ChatGPT, Codex, Grok, or pasted into any AI chat. Same worker, built from one source file.
- **Comes with practice files** and an answer key, so you can see it work before you trust it with real data.
- **Never makes up numbers.** Every worker is told to show its working and to flag anything it isn't sure about.

If one of these saves you an hour, a ⭐ helps other people find it.

## The workers

| Group | Worker | What it does | Status |
|---|---|---|---|
| Operations | [AI Accountant](workers/operations/accountant/) | Checks staff claims against receipts and policy. Catches duplicates, over-limit claims, missing receipts, wrong amounts and late claims before they're paid. | ✅ Ready |
| Operations | Invoice Chaser | Finds overdue invoices and drafts polite reminders. | Coming soon |
| Operations | Stock Checker | Spots low stock and drafts the reorder list. | Coming soon |
| Sales | Lead Qualifier | Sorts new enquiries into hot, warm and cold, and says why. | Coming soon |
| Sales | Follow-up Writer | Drafts the follow-up message for every lead that went quiet. | Coming soon |
| Sales | Quotation Builder | Turns a customer's request into a clean quotation draft. | Coming soon |
| Marketing | Content Planner | Turns one idea into a week of posts. | Coming soon |
| Marketing | Comment Replier | Drafts on-brand replies to comments and DMs. | Coming soon |
| Marketing | Review Responder | Drafts replies to Google reviews, good and bad. | Coming soon |

## How to use one

Every worker folder has the same layout:

```
workers/<group>/<worker>/
  worker.md              the worker itself (one source file)
  formats/
    claude/<name>/SKILL.md   Claude: upload as a Skill, or drop into .claude/skills/
    codex/AGENTS.md          Codex: put in your project folder
    chatgpt/instructions.md  ChatGPT: paste into a custom GPT's Instructions
    grok/instructions.md     Grok: paste into a Project's instructions
    any-chat/prompt.md       Any AI: paste as your first message
  samples/               practice files + answer key
```

Step-by-step pictures for each tool are on the [website](https://gabrielteow-rumi.github.io/ai-workers/).

## Want it to run by itself?

Pasting a worker into a chat means **you** still collect the files and press go. Making it run on its own takes more: an inbox, a scheduler, file storage, an approval button and a link to your accounting system. [Here's the honest list](docs/autopilot.md) of what that takes.

## Build from source

The 5 formats are generated from each `worker.md`. After you edit one:

```
python tools/build.py
```

## License

MIT. Use them, change them, share them.

Made by [RUMI](https://www.rumigroup.co): AI workers that run your business tasks without anyone managing them.
