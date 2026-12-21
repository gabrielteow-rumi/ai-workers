# AI Presenter Producer

**She posts 3 videos a day. She was never filmed.**

Give it your AI presenter's sheet, your brand sheet and a list of topics. It picks 3 safe topics, writes the scripts, keeps the presenter's face identical, and hands back the lip-sync prompts, captions and post captions. You reply POST.

| Output | What you get |
|---|---|
| Scripts | 3 talking-head scripts, 70 to 85 words each, hook first, your CTA last |
| Shot setup | The same face reference every time. Only the outfit and location change, from your approved lists |
| Avatar prompt | A lip-sync prompt you can paste into any AI avatar or video tool |
| Captions | Short on-screen caption lines |
| Post caption | Ready to post, with the "AI-generated presenter" disclosure |
| Safety | Skips risky topics, banned words and claims that are not on your brand sheet |

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/ai-video/ai-presenter/ai-presenter-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-presenter` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your brand files. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has a made-up brand, Seri Bersih Home Cleaning, with its AI presenter Aina, the brand sheet and 6 topic ideas. One topic is a trap: it makes a health claim that is not allowed. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **3 scripts of 70 to 85 words**, the risky topic **skipped with a reason**, no banned words, the same face reference in all 3, 3 different outfits and 3 different locations from the approved lists, the "AI-generated presenter" disclosure in every post caption, and a last line asking you to reply POST.

Aina is made up. She is not based on any real person.

## Safety

- The presenter is always a made-up, AI-generated person. It never imitates a real person, celebrity or influencer.
- It never gives medical, legal or financial advice.
- It only makes claims that are on your brand sheet.
- Every post caption says the presenter is AI-generated.
- It never posts. You approve and post.

Want it to run every day with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
