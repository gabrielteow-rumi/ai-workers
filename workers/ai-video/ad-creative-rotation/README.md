# AI Ad Rotator

**Your ad stopped working on day 9. Nobody noticed until day 30. This catches it on day 10.**

Give it your daily ad results from Meta or TikTok Ads Manager, your fatigue rules and a line about each ad. It watches every ad day by day and hands back three things: the ads that are **healthy**, the ads that are **tired (with the day it started and the numbers)**, and **2 fresh creative briefs for each tired ad**, with a prompt you can use in any AI image or video model. You say ROTATE.

| Check | Catches |
|---|---|
| Click rate (CTR) | CTR 30% or more below the ad's own first 3 days, with frequency above 3 |
| Cost per result | Cost per result 50% or more above the ad's own first 3 days |
| Start day | The exact day an ad went tired |
| Fresh creative | 2 briefs per tired ad: keep the hook, change the visual and opening shot |
| Rotate in | Which healthy ad to run while the new creative is made |
| Too little data | Ads under your minimum impressions are flagged, never judged |

The rules above are examples. You set your own lines and minimums.

## Use it in 2 minutes

| Your AI | Do this |
|---|---|
| **Claude** | Download [the skill zip](https://gabrielteow-rumi.github.io/ai-workers/ai-video/ad-creative-rotation/ai-ad-rotator-claude-skill.zip), then in Claude go to Settings → Capabilities → Skills → Upload. In Claude Code, put the `ai-ad-rotator` folder in `.claude/skills/`. |
| **ChatGPT** | Explore GPTs → Create → Configure. Paste [`formats/chatgpt/instructions.md`](formats/chatgpt/instructions.md) into Instructions. |
| **Codex** | Put [`formats/codex/AGENTS.md`](formats/codex/AGENTS.md) in the folder with your ad exports. |
| **Grok** | Create a Project and paste [`formats/grok/instructions.md`](formats/grok/instructions.md) into its instructions. |
| **Any AI chat** | Paste [`formats/any-chat/prompt.md`](formats/any-chat/prompt.md) as your first message. |

## Test it on the sample pack

[`samples/`](samples/) has a made-up Lumi Skin account: 6 ads over 14 days in December 2026, the fatigue rules and the ad details. Run the worker on them and compare with [`answer_key.md`](samples/answer_key.md).

Expected: **3 healthy, 2 tired, 1 not enough data**. The Glow Serum ad went tired on day 9 (CTR 37% below its first 3 days, frequency 3.30). The Sunscreen ad went tired on day 11 (cost per result $12.67 vs $6.36). The Sheet Mask had one bad day and is still healthy. The Travel Set has only 3,250 impressions, so it gets no verdict.

## Safety

- It never pauses, edits or launches an ad. You do.
- It never invents numbers, and it shows its working for every verdict.
- It never judges an ad that is under your minimum impressions.
- It promises no results for the new creative. Test it.
- Check your agency's data rules before uploading client ad data to any AI tool.

Want it to run every morning with no one pasting anything in? See [running it on autopilot](../../../docs/autopilot.md).
