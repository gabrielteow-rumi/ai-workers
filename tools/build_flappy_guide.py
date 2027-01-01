"""python tools/build_flappy_guide.py : makes the FLAPPY guide page from ../reels/FLAP/PROMPTS_FLAPPY.md. Run build_flappy_game.py first."""
from pathlib import Path
import re
src=(Path(__file__).parent/"build_battle_feel.py").read_text(encoding="utf8")
head=src[:src.index('page("battle"')]
for a,b in [('(o/"play").mkdir(parents=True,exist_ok=True);n,app=file;shutil.copy(K/n/app,o/"play/index.html");shutil.copy(K/n/app,o/app)','n,vid=file;assert (o/"play/index.html").exists()'),('RUMI_{n}.mp4','RUMI_{vid}_V2.mp4'),('COVER_{n}.jpg','COVER_{vid}.jpg'),('"-t","11"','"-t","10"'),("Paste this into Claude and change the parts in [brackets].","Paste them into Claude one at a time, in order. Play the game after each one. If something looks wrong, send Claude a screenshot and say what to fix before you move on.")]:
    assert a in head,a[:50];head=head.replace(a,b)
exec(head)
md=(K/"FLAP/PROMPTS_FLAPPY.md").read_text(encoding="utf8")
start=re.search(r'\*\*Start:\*\* "(.+?)"\n',md,re.S).group(1)
P=re.findall(r'^(\d)\. \*\*(.+?)\.\*\* "(.+?)"$',md,re.M);assert len(P)==8,len(P)
WHY=["A box turns into a real bird.","Now you really don't want to hit one.","A whole jungle grows in.","The river reflects all of it.","The sun breaks through.","Now the cliffs are alive.","Miss by an inch, and the river explodes.","Now look him in the eye."]
steps=[("START","The plain game first","Ugly is fine. Get the flying and the score right before the pictures.",start)]+[(f"PROMPT {n} OF 8",t,w,p) for (n,t,p),w in zip(P,WHY)]
steps.append(("SHORTCUT","Or start from ours",'<a href="flappy-game.html" download>Download our finished game</a> (one file), give it to Claude Code, then paste this.',"""This is a finished flying game in one HTML file. The code is in the script blocks: "game" is the rules and the camera, "bird" is the bird, "world" is the river and the jungle. Keep how it plays. Change it for me:

- My bird is: [blue with a yellow belly]
- The place is: [my home town at night, with lanterns along the river]
- Show this name on the first screen: [my name]

Test it, show me the new file, then tell me how to open it on my phone."""))
page("flappy","Flap River: 8 prompts that turn boxes into this","Everyone knows this game. See it rebuilt with 8 prompts, play it, then copy them.","One old game.<br><em>Eight prompts.</em>","Play our version first. Slide the bar at the bottom to see what each prompt changed. Then copy the prompts and build your own.","Play Flap River →",0,("FLAP","FLAPPY"),steps,
["<b>Yours won't look exactly like ours.</b> We went back and forth with Claude, fixing and testing. These prompts are the steps that mattered.","<b>Use Claude Code if you can.</b> It can run the game and look at it. A normal Claude chat can also write it, but you will be the tester.","<b>What free means.</b> The game, the prompts and our code are free. Claude's free plan has a limit on how much you can use it, so this may take more than one sitting.","<b>It is heavy for an old phone.</b> The game lowers its own picture quality when it runs slowly. There is no sound yet."],
"Want a game for your brand?","Flap River is an original game. Not connected to Flappy Bird.","body{background:#fff1dc}h1 em{color:#c2410c}")
def once(p,anchor,new,key):
    s=p.read_text(encoding="utf8")
    if key in s:return
    assert anchor in s;p.write_text(s.replace(anchor,new+anchor,1),encoding="utf8")
once(R/"docs/index.html",'<a class="card" style="text-decoration:none;color:inherit" href="built-with-claude/football/">','<a class="card" style="text-decoration:none;color:inherit" href="built-with-claude/flappy/"><span class="tag g">Free game + 8 prompts</span><h3 style="margin-top:10px">Flap River, an old game rebuilt</h3><p class="note" style="margin:0">Everyone knows this game. See what 8 prompts do to it.</p></a>',"built-with-claude/flappy/")
u="https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/"
once(R/"README.md",f"- [Kick Off, a football game]({u}football/)",f"- [Flap River, an old game rebuilt]({u}flappy/): See what 8 prompts do to it. Play it, then copy them.\n","built-with-claude/flappy/")
