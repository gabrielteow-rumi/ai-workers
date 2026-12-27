---
name: style-twin
description: Copy the STYLE of a video, not the video. Use when someone gives a video file or link and says "make mine look like this", "copy this style", "same style, my product" or asks for a style card. Studies the video frame by frame, writes a style card, then makes a new short video for their own topic in that style, drawn in code.
---

# Style twin

They give you a video they like and tell you what they sell. You give back a style card and a new upright video in that style. The person may not be technical: use plain words, and do the work yourself.

`S` below means `node "<this skill's folder>/scripts/twin.mjs"`. Work in a new folder, `style-twin-<name>`, inside the folder they opened, unless they gave you a folder.

## 1. Check the computer
Run `S check`. If something is missing, say what it is in one line and ask before installing it. `yt-dlp` is only needed for links.

## 2. Get the video and the topic
- A file: use it as it is. A link: download it with `yt-dlp -o ref.mp4 -f "mp4/best" <link>`. If the site blocks it, ask them to save the video and drop the file in.
- If they didn't say what the new video is for, ask one question: "What should the new video be about, and is there a price or offer I should show?" If they want you to choose, make up a small demo business and call it a demo.

## 3. Study it
Run `S study ref.mp4 --out study`. Then **open every picture in the study folder and look at it**. The numbers in `report.json` are rough, so check them against the pictures. Longer than a minute: study the best minute with `--from 20 --seconds 60`. If they mean only one part of the video, study only that part. For filmed footage, also save two or three full-size frames (`ffmpeg -ss 2.5 -i ref.mp4 -frames:v 1 big.png`), because the small sheets hide grain, blur and light.

Look for the thing people would remember. Ask yourself: if I took away the words and the people, how would someone still know this style?

## 4. Write the card
Save `card.md` in this format, in simple words. Write "not sure" where you can't tell.

```
STYLE CARD: <short name>
Colours: 3 to 6 hex codes, and the job of each one
Font: thickness, capitals or not, size compared with the screen width, where it sits
Layout: top, middle, bottom, and how much is left empty
Motion: how things come in, how they leave, how many seconds it takes
Pace: about how many seconds between big changes
Signature move: the one thing that makes it easy to recognise
Never do: 3 things that would break the style
Leave behind: footage, people, characters, logos, music and exact words that belong to the maker
```

## 5. Have one idea before you draw
A style with no idea is boring. Think of three tiny stories, 4 to 8 seconds long, where **the product meets the style's own world** and something happens to it. A security camera style: something steals the product. A sky style: the product drops in by parachute. Pick the one that makes you smile and that people understand with the sound off. Write it in one line in `card.md`. If the person gave you an idea, use theirs.

## 6. Draw it
Copy `scripts/stage.html` to `new.html` and build in it.
- Draw everything new in code: SVG, HTML or canvas. The product is the star: big, detailed, with light, shade and an outline that fits the style. A few flat shapes are not enough.
- Fonts: you can't use the maker's font files. Pick the nearest font on this computer or a free one, and name a fallback of the same thickness.
- Something is already moving at 0.0 seconds. No empty opening, no fade from black.
- Follow every line of the card, most of all the signature move.
- Put words above 1560 px, because app buttons cover the bottom. If the original has words lower down, move that part of the layout up. Smallest text 34 px. Tiny labels that nobody has to read get `data-small`. Words that are meant to run off the edge get `data-bleed`.
- If the style is 3D or photographed, build a real 3D scene with WebGL in the same file. Otherwise it will look flat next to the original. Paste three.js into the page as a plain script (imports fail when someone double-clicks the file) and set `preserveDrawingBuffer: true`. For filmed footage, add soft shadows, a little lens blur, noise and greyish blacks, then compare a big crop side by side with the original.
- In a black and white style, only the product may keep its colour.
- If the original's font is not on this computer, use the closest one that is, and tell the person which.
- Everything is drawn from `render(t)`, so the same moment always looks the same.
- Only use facts the person gave you. No made-up reviews, results or prices.

## 7. Check it like an editor
Run `S snap new.html --out snap.jpg`, look at the picture, and fix every line it prints. If a still lands on a flash, pick another time with `--at`. Then put `snap.jpg` next to `study/every_second.jpg` and score each line of the card from 1 to 5. Fix the two lowest. Do this at least twice. The 8 default stills miss fast moments and small faults, so look closely at least once: `S snap new.html --at 1.2,1.3,1.4 --size 800`. The script only checks words. Look yourself for a picture covering the headline. Stop when you'd believe one editor made both videos.

## 8. Give it to them
Run `S render new.html --out new.mp4 --fps 24` (use the frame rate in `report.json`). A heavy 3D scene can take a few minutes. Add `--pages 1` if the computer is slow. Look at a few frames of the finished file. Tell them in a few short lines: where the video is, the style's name and signature move, and one thing you'd improve. The video has no sound, so say that they can add music in the app they post from. Offer: "Say another topic, and I'll use the same card."

To keep a style, save the card in a `styles` folder. When they say "use the <name> style", read that card and start from step 5.

## Lines you don't cross
Copy the style, never the content. No footage, faces, characters, logos, music or sentences from the original. Don't make it look like the original brand made it. If they ask you to copy a video exactly, offer the style version.
