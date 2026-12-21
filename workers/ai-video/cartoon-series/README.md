# AI Cartoon Studio

**Brands with a mascot get remembered. Drawing one every week costs a fortune.**

Give it your mascot sheet, your brand sheet and this week's brief. It locks the mascot's look into one exact sentence, writes a 30 to 45 second episode with 6 scenes, and hands back an image prompt and a motion prompt for every scene. You paste them into your AI image and video tool, and the mascot stays the same. You reply DRAW.

| Step | What you get |
|---|---|
| Character lock | One sentence with 5 to 7 fixed traits, pasted word for word into every prompt |
| Reference images | The image files to attach every time |
| Episode | 6 scenes, setup, problem, twist, payoff, one brand message |
| Dialogue | Short lines, 12 words or fewer |
| Image prompts | One first-frame prompt per scene |
| Motion prompts | One image-to-video prompt per scene |
| Continuity notes | What carries over from the last scene |

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/ai-video/cartoon-series/ai-cartoon-studio-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-cartoon-studio` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your mascot files. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has a made-up mascot, Duri the durian, for a made-up dessert shop, with a brand sheet and this week's brief. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md), which is a checklist plus one example answer.

Expected: **6 scenes, 38 seconds**, the same character sentence and style line in every prompt, both reference images named in every prompt, every line 12 words or fewer, no health claims, and a last line asking you to reply DRAW.

The mascot, the shop and the brief are all made up. No real brand is used.

## Safety

- It never draws, posts or publishes anything. You do.
- It uses only the claims on your brand sheet and never invents facts, prices or results.
- It never copies a famous cartoon character. Every design is original and family-safe.
- Check your tool's rules before uploading a real mascot or brand file.

Want it to run every week with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
