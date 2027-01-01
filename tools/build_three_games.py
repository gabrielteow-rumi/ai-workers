"""python tools/build_three_games.py : makes the FOOTBALL, DOOMSDAY and DUMPLING guide pages. Run build_play_games.py first."""
from pathlib import Path
src=(Path(__file__).parent/"build_battle_feel.py").read_text(encoding="utf8")
head=src[:src.index('page("battle"')]
head=head.replace('(o/"play").mkdir(parents=True,exist_ok=True);n,app=file;shutil.copy(K/n/app,o/"play/index.html");shutil.copy(K/n/app,o/app)','n,vid=file;assert (o/"play/index.html").exists()').replace('RUMI_{n}.mp4','RUMI_{vid}.mp4').replace('COVER_{n}.jpg','COVER_{vid}.jpg').replace('"-t","11"','"-t","10"')
exec(head)
TEST="""Before you say it's done, test it yourself if you can run code: {t} Take pictures at phone size and check nothing covers the buttons. Fix what fails, and tell me what you couldn't test."""
BASE="- One HTML file that runs in a phone browser. Load three.js from a CDN link. Draw everything in code: no pictures to download.\n- Aim for 30 frames a second on a normal phone. If it runs slowly, draw fewer pixels by itself.\n- A Play button first, a clear lose screen that says why, and one tap to try again."
A="Claude Code is best for this, because it can test the game itself. A normal Claude chat can also write it."
def edit(f):return f'Quicker: <a href="{f}" download>download our finished game</a> (one file), give it to Claude Code, then paste this.'
def expect(ex):return ["<b>Yours won't look exactly like ours.</b> We went back and forth with Claude, fixing and testing. Prompt 1 is that work written as one message. We have not yet tried it on a fresh Claude.",f"<b>Something will be off at first.</b> Say what you see: \"{ex}\" Claude fixes it.","<b>What free means.</b> The game, the prompts and our code are free. Claude's free plan has a limit on how much you can use it, so a big game may take more than one sitting.","<b>There is no sound in our version yet.</b> Ask Claude to add it to yours."]
page("football","Kick Off: a football game made with Claude","Last minute, one all. Beat two defenders and score. Free to play in your browser.","Build your own<br><em>football game.</em>","Last minute, one all, and the ball is yours. Play ours first, then copy the prompt and make your own. It opens in your phone's browser, with nothing to install.","Play Kick Off →",0,("FOOT","FOOTBALL"),[
("PROMPT 1","Make your own football game",A,f"""Make me a small 3D football game in a blocky, toy-like style. Invent everything: my own team, players, shirts and stadium. No real clubs, players, badges or music, and nothing copied from another game.

My team: [orange and white stripes, called RUM]
The other team: [all black, called REX]
The stadium: [full of blocky fans, bright daylight]

The game:
- It is the last minute and the score is 1-1. I start with the ball near halfway. The camera follows behind me.
- Phone: a joystick on the left, and SHOOT, PASS and RUN buttons on the right. Computer: arrow keys, A, S and D.
- Two defenders slide at me, one after the other. If I steer sideways in time they miss, and the game says SKILL! If they touch the ball I lose.
- PASS plays a quick one-two with a team mate.
- Hold SHOOT to fill a power bar, let go to shoot. Too little power is saved. The middle scores. Too much hits the crossbar.
- If it hits the crossbar, the ball drops back in slow motion and I get one chance: tap SHOOT at the right moment for an overhead kick.
- A goal shows the net moving, the crowd jumping and a big GOAL! Then a You Win card.

How it should work:
{BASE}

{TEST.format(t="get tackled, shoot too soft, score, hit the crossbar, and score the overhead kick.")}"""),
("PROMPT 2","Or start from ours",edit("football-game.html"),"""This is a finished football game in one HTML file. The code is in the script blocks: "game" is the rules and the picture, "cast" is the players and the stadium. Keep how it plays. Change it for me:

- My team is called: [3 letters], and the shirts are: [blue with a yellow stripe]
- The boards around the pitch should say: [my shop name]
- Make it harder: [add a third defender]

Test it, show me the new file, then tell me how to open it on my phone.""")],
expect("The goalkeeper dives the wrong way."),"Want a game for your brand?","Kick Off is an original game. Not connected to FIFA, EA or Roblox.","body{background:#e4f3ff}h1 em{color:#c2410c}")
page("doomsday","The Last King: a superhero game made with Claude","Four heroes, twenty five seconds, one giant king. Free to play in your browser.","Build your own<br><em>superhero game.</em>","Four heroes, one giant king, twenty five seconds left. Play ours first, then copy the prompt and make your own. It opens in your phone's browser, with nothing to install.","Play The Last King →",14,("DOOM","DOOMSDAY"),[
("PROMPT 1","Make your own hero game",A,f"""Make me a small 3D superhero boss fight in a blocky, toy-like style. Invent everything: my own heroes, powers, names and villain. No characters, names, costumes, logos or music from any film, comic or game.

My four heroes: [a fire runner in orange, an electric girl in blue, a flower healer in pink, a deep-sea diver with an anchor]
My villain: [a giant stone king with lava inside, standing at the end of a burning street]

The game:
- The world ends in 25 seconds. A big clock counts down.
- The camera is behind my hero. I drag to move left and right, and my hero fires alone. On a computer: arrow keys, and hold A to fire.
- The villain throws rocks and smashes his fist. A red circle shows where it will land, one second before. If I am still inside, I lose health. If I just get out, I get a near miss bonus.
- Buttons: DASH, SWAP to the next hero, and ULTIMATE. Each hero fires differently. The healer gives health back.
- Hits and near misses fill the ULTIMATE ring. When it is full, all four heroes fire together and the king falls.
- Then a twist: we think we won, and he stands up again in a new colour.
- I lose if my health or the clock reaches zero.

How it should work:
{BASE}

{TEST.format(t="win, get hit until I lose, let the clock run out, swap through all four heroes, and try ULTIMATE before it is full.")}"""),
("PROMPT 2","Or start from ours",edit("doomsday-game.html"),"""This is a finished hero game in one HTML file. The code is in the script blocks: "game" is the rules and the picture, "cast" is the heroes, the king and the street. Keep how it plays. Change it for me:

- Swap one hero for my own: [a noodle seller who throws hot soup, in red and white]
- The villain is now called: [The Monday King]
- Make the fight longer: [40 seconds]

Use only characters I made up. Test it, show me the new file, then tell me how to open it on my phone.""")],
expect("The red circle is hidden behind my hero."),"Want a game for your brand?","The Last King is an original game with original heroes. Not connected to any film or comic company, or to Roblox.","body{background:#ffe9dc}h1 em{color:#c2410c}")
page("dumpling","The Last Dumpling: a horror game made with Claude","You are the last dumpling on the belt, and everyone is hungry. Free to play in your browser.","Build a horror game<br><em>where you are the food.</em>","You are the last dumpling on the belt, and every lap they lean in closer. Play ours first, then copy the prompt and make your own. It opens in your phone's browser, with nothing to install.","Play The Last Dumpling →",20.5,("DUMP","DUMPLING"),[
("PROMPT 1","Make your own food horror game",A,f"""Make me a small 3D horror game where I am the food. Funny and creepy, no blood. Invent everything: my own characters, place and art. Nothing copied from another game.

I am: [the last dumpling]
The place: [an old restaurant with red lanterns and a round moving belt]
The people: [guests with big heads, stiff smiles and wet black hair, like clay puppets]

The game:
- I ride the belt round and round. The camera follows close behind me. It gets a little faster every lap.
- Three lanes. Phone: tap left, tap right, or tap the middle to jump. Computer: arrow keys and Space.
- Chopsticks stab down on my lane, with a red ring first as a warning. Hands reach across all lanes, so I must jump. Plates block one lane.
- Each lap something changes: a chair is empty, the lights go cold, they stop eating, they lean in closer.
- A chilli turns me red and keeps me safe for three seconds.
- When I get caught, chopsticks lift me up to a huge face with an open mouth. Then EATEN, my laps, and my best score.
- Give me about three quiet seconds at the start.

How it should work:
{BASE}

{TEST.format(t="get caught by each danger, eat a chilli, change lanes in the air, and play at least three laps.")}"""),
("PROMPT 2","Or start from ours",edit("dumpling-game.html"),"""This is a finished horror game in one HTML file. The code is in the script blocks: "game" is the rules and the picture, "cast" is the food, the guests and the room. Keep how it plays. Change it for me:

- I am now: [a curry puff]
- The sign on the wall says: [my restaurant name]
- Add one new danger: [a spoon that sweeps across two lanes]

Test it, show me the new file, then tell me how to open it on my phone.""")],
expect("The chopsticks hit me when I was in the other lane."),"Want a game for your restaurant?","The Last Dumpling is an original game.","body{background:#ffe8cf}h1 em{color:#b3261e}")
def once(p,anchor,new,key):
    s=p.read_text(encoding="utf8")
    if key in s:return
    assert anchor in s;p.write_text(s.replace(anchor,new+anchor,1),encoding="utf8")
card=lambda h,t,a,b:f'<a class="card" style="text-decoration:none;color:inherit" href="built-with-claude/{h}/"><span class="tag g">{t}</span><h3 style="margin-top:10px">{a}</h3><p class="note" style="margin:0">{b}</p></a>'
G=[("football","Kick Off, a football game","Last minute, one all. Beat two defenders and score."),("doomsday","The Last King, a hero game","Four heroes, twenty five seconds, one giant king."),("dumpling","The Last Dumpling, a horror game","You are the food, and everyone is hungry.")]
once(R/"docs/index.html",'<a class="card" style="text-decoration:none;color:inherit" href="built-with-claude/battle/">',"".join(card(h,"Free game + prompt",a,b) for h,a,b in G),"built-with-claude/football/")
u="https://gabrielteow-rumi.github.io/ai-workers/built-with-claude/"
once(R/"README.md",f"- [Fruitlings]({u}battle/)","".join(f"- [{a}]({u}{h}/): {b} Play it, then copy the prompt.\n" for h,a,b in G),"built-with-claude/football/")
