"""python tools/build_battle_feel.py : makes the BATTLE and FEEL pages from the finished reels."""
import html,re,shutil,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/"docs/built-with-claude";K=R.parent/"reels"
src=(D/"game/index.html").read_text(encoding="utf8");CSS=src[src.index("<style>")+7:src.index("</style>")]
def page(slug,title,desc,h1,lead,play,ss,file,steps,expect,cta,foot,css):
    o=D/slug;(o/"play").mkdir(parents=True,exist_ok=True);n,app=file;shutil.copy(K/n/app,o/"play/index.html");shutil.copy(K/n/app,o/app)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t","11","-i",str(K/n/f"RUMI_{n}.mp4"),"-an","-vf","scale=540:-2","-c:v","libx264","-crf","27","-pix_fmt","yuv420p","-movflags","+faststart",str(o/"clip.mp4")],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(o/"clip.mp4"),"-frames:v","1",str(o/"clip.jpg")],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(K/n/f"COVER_{n}.jpg"),"-vf","scale=540:-2",str(o/"cover.jpg")],check=True)
    st="".join(f'<article class="step"><div class="tp">{a}</div><h3>{b}</h3><p>{c}</p>'+(f'<div class="copy"><button class="btn" data-c="p{i}">Copy</button><pre id="p{i}" tabindex="0">{html.escape(p)}</pre></div>' if p else "")+"</article>" for i,(a,b,c,p) in enumerate(steps))
    js="const $=i=>document.getElementById(i);"+src[src.index("const v=document.querySelector('video')"):src.index("</script></body>")]
    (o/"index.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · free, built with Claude</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/{slug}/cover.jpg">
<link rel="icon" href="../../assets/rumi-mark.png"><link rel="stylesheet" href="../../assets/site.css"><style>{CSS}{css}</style></head><body><div class="wrap">
<nav><a href="../../"><img src="../../assets/rumi-logo.png" alt="RUMI"></a><span class="sp"></span><a class="gh" href="https://github.com/gabrielteow-rumi/ai-workers">★ Star on GitHub</a></nav>
<header class="hero"><div><span class="eyebrow">Free · Built with Claude</span><h1>{h1}</h1><p class="lead">{lead}</p><div class="row"><a class="btn" href="play/">{play}</a><a class="btn ghost" href="#make">Make your own</a></div></div>
<video src="clip.mp4" poster="clip.jpg" muted loop playsinline preload="none" width="540" height="960" aria-label="{desc}"></video></header>
<section id="make"><h2>Make your own</h2><p class="lead">Paste this into Claude and change the parts in [brackets].</p>{st}</section>
<section><h2>What to expect</h2><div class="card"><ul style="padding-left:20px;margin:0">{"".join(f"<li>{x}</li>" for x in expect)}</ul></div></section>
<section><h2>{cta}</h2><div class="row"><a class="btn" href="https://www.rumigroup.co">Let RUMI build it for you →</a></div></section>
<footer><img src="../../assets/rumi-mark.png" alt=""><span>Made by <a href="https://www.rumigroup.co">RUMI</a>. Free and MIT licensed. Uses <a href="https://threejs.org">three.js</a> (MIT). {foot}</span></footer></div><script>{js}</script></body></html>''',encoding="utf8")
page("battle","Fruitlings: a game AI made","Walk around, meet wild fruit, fight and catch. Free to play in your browser.","AI made<br><em>this whole game.</em>","Walk through the village, meet a wild fruit, fight it, then catch it. It opens in your phone's browser, with nothing to install.","Play Fruitlings →",4,("BATTLE","fruitlings.html"),[
("PROMPT 1","Make your own creature game","Claude Code is best for this, because it can test the game itself. A normal Claude chat can also write it.","""Make me a small 3D creature-catching game in one HTML file that runs in a phone browser. Invent everything: my own creatures, names, moves, map and art. Do not use characters, names, music or designs from any existing game.

My world: [a small village with a coffee shop, paths and tall grass]
My creatures: [fruit with faces: a spiky durian, a hairy rambutan, a pineapple, a coconut]
What I catch them with: [a woven basket]

The game:
- I walk with a joystick on a phone, or arrow keys on a computer. My first creature follows me.
- Walking in tall grass sometimes starts a battle. Show a big close-up of the wild creature first.
- Battles take turns. I have 4 moves with funny names. Some moves work better on some creatures. Both sides have a health bar.
- When the wild creature is tired I can throw the basket. It wobbles three times, then I catch it or it jumps out.
- A caught creature follows me in a line. If I lose, I wake up at the coffee shop with full health.
- Bright, chunky, friendly 3D drawn in code. No pictures to download. Load three.js from a CDN link.

Before you say it's done, test it yourself if you can run code: walk into things, win a battle, lose a battle, catch one, fail to catch one. Take pictures at phone size and check nothing covers the buttons. Fix what fails, and tell me what you couldn't test."""),
("PROMPT 2","Or start from ours",'Quicker: <a href="fruitlings.html" download>download our finished game</a> (one file), give it to Claude Code, then paste this.',"""This is a finished game in one HTML file. Keep how it plays. Change it for me:

- The shop sign should say: [your shop name]
- Add one new creature: [a grumpy mangosteen], with 4 funny moves
- Change the village to look like: [my town at sunset]

Show me the new file. Then tell me how to test it on my phone.""")],
["<b>Yours won't look exactly like ours.</b> We went back and forth with Claude, fixing and testing. Prompt 1 is that work written as one message. We have not yet tried it on a fresh Claude.","<b>Something will be off at first.</b> Say what you see: \"The basket went through the pineapple.\" Claude fixes it.","<b>Make your own characters.</b> Famous game characters belong to their owners, so don't publish a game that uses them."],"Want a game for your shop?","Fruitlings is an original game, not connected to any other game or company.","body{background:#e9f7d2}h1 em{color:#c2410c}")
page("feel","Why people come back: 3 tiny touches","Progress, a celebration and a reward card. Try the example app, then copy the prompt.","Why people<br><em>come back.</em>","Three tiny touches for any app. Book a pretend haircut to feel all three, then copy the prompt.","Try the app →",13,("FEEL","feel.html"),[
("TOUCH 1","Show them they're almost done","One question per screen, and a bar that moves with every tap. The last screen says \"One tap left\".",""),
("TOUCH 2","Celebrate when they finish","Don't just write \"Booked\". Give one second of joy: a character, confetti, a warm line.",""),
("TOUCH 3","Give them something they don't want to lose","A stamp card, a saved spot, a streak. Show how close they are. The reward must be real, and you must honour it.",""),
("THE PROMPT","Add all three to your app","Paste it into Claude with your own page.","""Here is my app: [paste your page, or describe it]. Improve it in three steps and show me each one.

1. One question per screen, with a progress bar that moves on every tap. The last screen says "One tap left".
2. A one second celebration when the customer finishes, with an original character in my brand colours: [colours].
3. A reward card that shows how many visits are left until [my real reward].

Keep it in one HTML file that works on a phone. Do not copy another app's characters, screens or art. Before you say it's done, try every choice and check the last screen shows what I picked. Tell me what you couldn't test.""")],
["<b>The example app is a demo.</b> It doesn't save bookings or stamps. Ask Claude to connect yours to your calendar and customer list.","<b>We can't promise more sales.</b> Watch your own numbers: how many people finish a booking, and how many book again within 60 days. Compare before and after.","<b>Be fair.</b> No fake timers, and no stamps that vanish without warning."],"Want these in your real app?","Aisha Hair Studio is made up. Not connected to Duolingo.","body{background:#fff1d6}h1 em{color:#c2410c}")
def once(p,anchor,new,key):
    s=p.read_text(encoding="utf8")
    if key in s:return
    assert anchor in s;p.write_text(s.replace(anchor,new+anchor,1),encoding="utf8")
card=lambda h,t,a,b:f'<a class="card" style="text-decoration:none;color:inherit" href="built-with-claude/{h}/"><span class="tag g">{t}</span><h3 style="margin-top:10px">{a}</h3><p class="note" style="margin:0">{b}</p></a>'
once(R/"docs/index.html",'<a class="card" style="text-decoration:none;color:inherit" href="built-with-claude/game/">',card("battle","Free game + prompt","Fruitlings, a game AI made","Walk, fight and catch wild fruit in your browser.")+card("feel","Free app + prompt","Why people come back","Three tiny touches that make an app feel good."),"built-with-claude/battle/")
u="https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/"
once(R/"README.md","- [Your shop, as a game]",f"- [Fruitlings]({u}battle/): a small creature-catching game made by AI. Play it, then copy the prompt.\n- [Why people come back]({u}feel/): three tiny touches for any app, with an example app and the prompt.\n","built-with-claude/battle/")
