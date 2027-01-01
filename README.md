<p align="center"><img src="docs/assets/rumi-logo.png" height="40" alt="RUMI"></p>

<h1 align="center">AI Workers</h1>

<p align="center"><b>Free AI workers you can copy into Claude, ChatGPT, Codex or Grok in 2 minutes.</b><br>
Each one does one real job: you give it the messy work, it hands back a clean answer for you to approve.</p>

<p align="center">
<a href="https://gabrielteow-rumi.github.io/ai-workers/">Website (no code needed)</a> ·
<a href="#find-your-industry">Find your industry</a> ·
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

## Find your industry

Every industry has its own folder. Open yours, take the workers you need.

<!-- catalog -->
| Industry | Workers | Ready |
|---|---|---|
| **[Accounting firm](workers/accounting/)** | Staff claims check, Overdue invoice chaser, Bank reconciliation, Payroll check | 4 of 4 |
| **[Marketing agency: AI video](workers/ai-video/)** | AI product ad (latest video model), AI presenter content, Cartoon series, Auto video editing, Ad creative rotation and regeneration | 5 of 5 |
| **[Retail shop](workers/retail/)** | CCTV footfall and queue counter, Empty shelf spotter, After-hours alert, Till and cash check | 0 of 4 |
| **[Factory & manufacturing](workers/manufacturing/)** | PPE and safety zone check, Defect detection on the line, Machine downtime log, Shift sheets to report, Supplier and PO chaser | 0 of 5 |
| **[F&B](workers/fnb/)** | AI receptionist (bookings), Google review replies, Table wait-time CCTV, Menu and promo content | 0 of 4 |
| **[Kindergarten & preschool](workers/kindergarten/)** | Daily parent updates, Enquiry to enrolment, Attendance and pickup alerts | 0 of 3 |
| **[Property agency](workers/property/)** | Instant lead reply, Listing writer, Viewing scheduler, Rent collection | 0 of 4 |
<!-- /catalog -->

New workers are added every day. ⭐ Star the repo to see them first.

## Built with Claude

- [Flap River, an old game rebuilt](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/flappy/): See what 8 prompts do to it. Play it, then copy them.
- [Kick Off, a football game](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/football/): Last minute, one all. Beat two defenders and score. Play it, then copy the prompt.
- [The Last King, a hero game](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/doomsday/): Four heroes, twenty five seconds, one giant king. Play it, then copy the prompt.
- [The Last Dumpling, a horror game](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/dumpling/): You are the food, and everyone is hungry. Play it, then copy the prompt.
- [Fruitlings](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/battle/): a small creature-catching game made by AI. Play it, then copy the prompt.
- [Why people come back](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/feel/): three tiny touches for any app, with an example app and the prompt.
- [Your shop, as a game](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/game/): type your shop's name and play, then copy the prompt and build your own.
- [Build your own smart CCTV](https://gabrielteow-rumi.github.io/ai-workers/cctv/build/): turn the cameras you already have into your own monitoring system, running on your computer. [The code](skills/camera-monitor).
- [A shop that feels like a real shelf](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/shelf/): try the demo shop, then copy the prompt.
- [Same street, 7 better words](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/melaka/): 7 prompts that turn a plain 3D street into a movie shot.
- [A Penang night market in 7 words](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/penang/): 7 prompts that add stalls, neon, a crowd and a wet road.
- [Same shop, 7 words later](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/makeover/): 7 prompts to see a new look for your shop before you renovate.
- [See an ad you like? Make one too](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/style/): a free Claude skill. Give it an ad, say what you sell, and it draws yours. [The code](skills/style-twin).

## AI updates

What just launched, shown on one real job.

- [OpenAI Skydive](https://gabrielteow-rumi.github.io/ai-workers/ai-updates/skydive/): say the job, and ChatGPT uses your mouse to do it.
- [Claude Quick Write](https://gabrielteow-rumi.github.io/ai-workers/ai-updates/quick-write/): answer customers by talking instead of typing.

## How to use one

Every worker folder has the same layout:

```
workers/<industry>/<worker>/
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
