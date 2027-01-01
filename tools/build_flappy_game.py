"""python tools/build_flappy_game.py : makes the one-file playable Flap River from ../reels/FLAP. The filmed version stays as it is."""
import base64
from pathlib import Path
R=Path(__file__).resolve().parents[1];K=R.parent/"reels/FLAP";D=R/"docs/built-with-claude/flappy"
rd=lambda f:(K/f).read_text(encoding="utf8")
def sub(s):
    for n in("real","bird","world"):s=s.replace(f"'./{n}.js'",f"'{n}'")
    return s.replace("'./jsm/Reflector.js'","'reflector'")
mods=dict(game=sub(rd("game.js")),bird=sub(rd("bird.js")),world=sub(rd("world.js")),real=sub(rd("real.js")),reflector=rd("jsm/Reflector.js"),three=rd("three.js"))
for k,v in mods.items():assert "</script" not in v and "from './" not in v,k
h=rd("play.html");i=h.index('<script type="importmap">');head=h[:i];js=h[h.index('<script type="module">')+22:h.rindex("</script>")]
head=head.replace("url(brico.woff2)","url(data:font/woff2;base64,"+base64.b64encode((K/"brico.woff2").read_bytes()).decode()+")").replace("<!doctype html>",'<!doctype html>\n<!-- Flap River: a small game made with Claude by RUMI (rumigroup.co). MIT licensed. Uses three.js (MIT). Original art, not connected to Flappy Bird.\nThe code is in the script blocks: "game" = rules, camera and picture, "bird" = the bird, "world" = the river, jungle and bamboo, "real" = drawing helpers. -->\n').replace("<title>",'<meta name="description" content="Fly a feathered bird down a jungle river. Free to play in your browser."><title>')
def r(s,a,b):
    assert s.count(a)==1,(s.count(a),a);return s.replace(a,b)
js=r(js,'from"./game.js"',"from'game'")
js=r(js,'g=await make($("o"),.75)','Q=[.75,.55,.4,.3],ph=matchMedia("(pointer:coarse)").matches,q0=Math.min(3,+(new URLSearchParams(location.search).get("q")??(ph?1:0))),g=await make($("o"),Q[q0]).catch(e=>{$("m").innerHTML="<b>Sorry</b>This phone could not start the 3D game.";throw e})')
# title screen flies by itself; a slow device restarts once or twice with fewer pixels before you press Play
js=r(js,"const f=b=>{requestAnimationFrame(f);","let n=0,sum=0;const f=b=>{requestAnimationFrame(f);const d=b-a;{sum+=Math.min(d,500);n++;if(sum>2500){const fps=n*1000/sum;window.fps=fps|0;n=sum=0;if(!on&&fps<24&&q0<3)location.replace('?q='+(q0+1))}}if(!on){k+=Math.min(.1,d/1000);while(k>1/60){g.step(1/60,g.bot());k-=1/60}if(g.G.dead)g.reset();g.draw({L})}")
tags="".join(f'<script type="text/plain" id="x-{k}">{v}</script>\n' for k,v in mods.items())
boot='''<script>const im={};for(const n of %s)im[n]=URL.createObjectURL(new Blob([document.getElementById('x-'+n).textContent],{type:'text/javascript'}));const mp=document.createElement('script');mp.type='importmap';mp.textContent=JSON.stringify({imports:im});document.head.append(mp);const mn=document.createElement('script');mn.type='module';mn.textContent=document.getElementById('x-main').textContent;document.body.append(mn)</script>'''%list(mods)
out=head+tags+'<script type="text/plain" id="x-main">'+js+"</script>\n"+boot
(D/"play").mkdir(parents=True,exist_ok=True)
for f in(D/"play/index.html",D/"flappy-game.html"):f.write_text(out,encoding="utf8")
print(len(out)//1024,"KB")
