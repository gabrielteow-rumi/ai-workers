# AI Video Editor

**Your editor spends 6 hours cutting one 30-second reel. This plans the cut in minutes.**

Give it a raw-footage transcript with timestamps and a short brief. It finds the best takes, drops the false starts, retakes, filler and dead air, and hands back an **edit decision list**, **re-timed SRT captions** and **b-roll ideas**. You get 3 versions: a 30 s 9:16 reel, a 15 s cutdown and a 1:1 note. You reply EXPORT.

| Step | What it does |
|---|---|
| Finds the best takes | Drops false starts, abandoned takes, "let me redo that", long pauses, filler and off-topic lines |
| Fixes mistakes | If the speaker corrects a mistake, only the corrected take stays |
| Builds the cut | EDL table (clip, in, out, duration, line), SRT captions on the new timeline, b-roll ideas |
| Exports 3 versions | 30 s reel (9:16), 15 s cutdown, 1:1 version note |

## An honest note

The free version **plans** the cut. You, or an editor using CapCut, Premiere or DaVinci Resolve, apply it. It reads the transcript, so it cannot judge picture or sound. The autopilot version (Rumi) does the cutting itself.

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/ai-video/auto-video-editing/ai-video-editor-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-video-editor` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your transcripts. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has a made-up raw transcript for a small cafe brand (27 segments, 4 clip files) and an edit brief. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **7 segments kept, 20 dropped**. The 30 s reel totals **30.0 s**. The 15 s cutdown totals **14.3 s**. The speaker says "twelve hours", then corrects to "sixteen hours". Only the sixteen-hour take stays.

## Safety

- It never invents a line. Every caption is something the speaker said.
- It plans the cut only. You or your editing app applies it.
- It reads text, not video. It tells you what it could not check.
- Check you have the right to use the footage and the speaker's consent before you publish.

Want it to cut the video itself, with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
