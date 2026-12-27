# Style twin: any video's style, your product

Give Claude a video you like and tell it what you sell. It studies the style frame by frame, then draws a brand new video for you.

## What you get

- **A new short video**, upright and ready for Reels or TikTok. Everything in it is drawn from scratch.
- **A style card.** The colours, the font, the motion, the pace and the one move that makes the style special. Use it again for your next video.

## Install it

Open Claude Code (the Code tab in the Claude app) and paste this:

```
Install the style-twin skill from https://github.com/gabrielteow-rumi/ai-workers for me, then check my computer is ready.
```

## Use it

Drop a video into the chat and say:

```
Copy this style. It's for my café's kaya toast set, $3.50. Idea: a cat steals the toast.
```

Give it an idea if you have one. A small funny story works better than a list of features.

## What you need

- Claude Code, which comes with a paid Claude plan
- Node.js 22 or newer, ffmpeg, and Chrome or Edge. Claude checks these and tells you what's missing.
- yt-dlp, only if you want to paste links. A video file always works.

## Good to know

- Your video stays on your computer, except the still pictures Claude looks at.
- The new video has no sound. Add music in the app you post from.
- It's a strong first version, not magic. Say what you'd change, like "make the cat bigger" or "faster", and it fixes it.
- Not on Claude Code? The [free guide](https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/style/) has prompts for ChatGPT, Codex, Grok and normal Claude chats.

## Copy the style, not the video

It never uses the footage, people, characters, logos, music or words from the video you give it. Please keep it that way.

## For Claude: installing this

1. Get this repo: `git clone --depth 1 https://github.com/gabrielteow-rumi/ai-workers`, or download the zip from GitHub if there's no git.
2. Ask first, then copy the folder `skills/style-twin` to the user's skills folder, `~/.claude/skills/style-twin`.
3. Run `node ~/.claude/skills/style-twin/scripts/twin.mjs check` and explain anything that's missing in plain words.

Made by [RUMI](https://www.rumigroup.co). MIT licensed.
