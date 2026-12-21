# AI Product Ad Director

**This ad was never filmed. Your product photos and one brief are enough.**

Give it your product brief and your product photos. It writes a ready-to-generate **15-second ad**: the script, a 5-6 shot list with one prompt per shot for any image-to-video model, and the edit plan. You say GENERATE.

| Part | What you get |
|---|---|
| Script | A hook in the first 2 seconds, one claim per shot, a call to action at the end |
| Shot list | 5-6 shots that add up to exactly 15 seconds, each with subject, action, camera, light, START / MOTION / END |
| Reference photo | Every product shot says which real photo to attach, so the label stays right |
| Edit plan | Cut order, on-screen text, voiceover lines, music mood |
| AI label | An "AI-generated ad" line for the screen and the caption |

It works with any image-to-video model, for example Seedance/Dreamina, Veo or Kling.

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/ai-video/ai-product-ad/ai-product-ad-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-product-ad` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your product photos. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has a made-up product, Senja Cold Brew: a brief, a description of 3 product photos and an answer key. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **6 shots, 15 seconds in total, a hook within 2 seconds, only the 3 allowed claims, and no "sugar-free" or "No. 1"**. The answer key has a 14-point checklist and one example ad.

## Safety

- It uses only the claims in your brief. It never adds halal, sugar-free, No. 1, awards or prices.
- It never uses a real person's face or another brand.
- It never posts or publishes anything. You generate, check and post.
- Check every clip against your real photo before you use it. Video models can get a label wrong.
- Label the ad as AI-generated where the platform or the law asks for it.

Want it to run on every new product with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
