"""python tools/build_play_games.py : makes the three playable game files (one HTML each) from the filmed games in ../reels.
The filmed versions stay as they are. The playable ones get touch controls, fair win and lose rules, and lighter graphics."""
import base64
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/"docs/built-with-claude";K=R.parent/"reels"
def fix(s,pairs,n):
    for a,b in pairs:
        assert s.count(a)>=1,(n,a[:70]); s=s.replace(a,b)
    return s
# lighter picture: small glow, no blur filters (iPhones do not support them), smaller shadows
FIN='''let gc,vg;export function finish(q,src,x,y,w,h,o={}){q.drawImage(src,x,y,w,h);gc??=document.createElement('canvas');gc.width=108;gc.height=Math.round(108*h/w);const k=gc.getContext('2d');k.drawImage(src,0,0,gc.width,gc.height);k.globalCompositeOperation='multiply';k.drawImage(gc,0,0);q.save();q.imageSmoothingQuality='high';q.globalCompositeOperation='screen';q.globalAlpha=(o.glow||.2)*1.1;q.drawImage(gc,x,y,w,h);q.restore();if(o.vig){if(!vg){vg=q.createRadialGradient(x+w/2,y+h*.5,Math.min(w,h)*.35,x+w/2,y+h*.5,Math.max(w,h)*.68);vg.addColorStop(0,'#0000');vg.addColorStop(1,`rgba(0,0,0,${o.vig})`)}q.fillStyle=vg;q.fillRect(x,y,w,h)}}'''
def real(s):
    i=s.index("export function finish(");s=s[:i]+FIN
    return fix(s,[("r.toneMapping=T.ACESFilmicToneMapping;return r","r.toneMapping=T.ACESFilmicToneMapping;window.RR=r;return r"),("size=4096","size=window.LITE?1024:2048"),
      ("return .5*n3(p)+.25*n3(p*2.07+3.1)+.125*n3(p*4.28+9.5)+.0625*n3(p*8.87+22.8)+.031*n3(p*18.4+50.);","return .53*n3(p)+.27*n3(p*2.07+3.1)${window.LITE?'+.1':'+.13*n3(p*4.28+9.5)+.04*n3(p*8.87+22.8)'};")],"real")
SHELL='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no"><title>%(title)s</title>
<!-- %(title)s: a small game made with Claude by RUMI (rumigroup.co). MIT licensed. Uses three.js (MIT).
The code is in the script blocks below: "game" = rules and picture, "cast" = characters and places, "real" = drawing helpers, "three" = the three.js library. -->
<style>@font-face{font-family:B;src:url(data:font/woff2;base64,%(font)s);font-weight:800}html,body{margin:0;height:100%%;background:%(bg)s;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;font-family:B,system-ui,sans-serif;font-weight:800;color:#fff}canvas{position:fixed;inset:0;margin:auto;touch-action:none}
#c{position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;background:%(cover)s;padding:24px;box-sizing:border-box}#c h1{font-size:clamp(38px,11vw,64px);line-height:1;margin:0}#c p{margin:0;font-size:18px;line-height:1.4;max-width:21em}#c button{font:800 24px B,system-ui,sans-serif;border:0;border-radius:18px;padding:16px 40px;min-height:60px;background:%(btn)s;color:#14162b;cursor:pointer;margin-top:8px}#c button:disabled{opacity:.6}#c button:focus-visible{outline:4px solid #fff;outline-offset:4px}</style></head><body><canvas id="o" width="1080" height="1920" aria-label="%(title)s"></canvas>
<div id="c"><h1>%(title)s</h1><p>%(how)s</p><p style="opacity:.8;font-size:15px">%(keys)s</p><button id="go" disabled>Loading…</button></div>
<script type="text/plain" id="game">%(game)s</script>
<script type="text/plain" id="cast">%(cast)s</script>
<script type="text/plain" id="real">%(real)s</script>
<script type="text/plain" id="three">%(three)s</script>
<script>
window.LITE=matchMedia('(pointer:coarse)').matches;
const $=i=>document.getElementById(i),im={};for(const n of['three','real','cast','game'])im[n]=URL.createObjectURL(new Blob([$(n).textContent],{type:'text/javascript'}));
const m=document.createElement('script');m.type='importmap';m.textContent=JSON.stringify({imports:im});document.head.append(m);
const o=$('o'),fit=()=>{const s=Math.min(innerWidth/1080,innerHeight/1920);o.style.width=1080*s+'px';o.style.height=1920*s+'px'};fit();addEventListener('resize',fit);
const at=e=>{const b=o.getBoundingClientRect();return[(e.clientX-b.left)/b.width*1080,(e.clientY-b.top)/b.height*1920]};
const near=(p,x,y,r)=>Math.hypot(p[0]-x,p[1]-y)<r,T=new Map,K={},i={};let g,on=0;
const main=document.createElement('script');main.type='module';main.textContent=`
import{make}from'game';try{g=await make(o,LITE?.5:.62)}catch(e){$('go').textContent='This phone could not start the 3D game';throw e}window.g=g;
const C=(${$C.toString()})();
let a=performance.now(),k=0;const f=b=>{if(on){k+=Math.min(.1,(b-a)/1000);while(k>1/60){C.input();g.step(1/60,i);C.after?.();k-=1/60}g.draw();tune(b-a)}a=b;requestAnimationFrame(f)};
// slow phone: draw fewer pixels, then refresh the shadows less often
let n=0,sum=0,q=1,W0=RR.domElement.width,H0=RR.domElement.height,sk=0;const tune=d=>{if(RR.shadowMap.autoUpdate===false&&++sk%%4==0)RR.shadowMap.needsUpdate=true;if(d>250)return;n++;sum+=d;if(n<30)return;const av=sum/n;n=sum=0;window.fps=1000/av|0;if(av<36)return;if(q>.55){q*=.8;RR.setSize(Math.round(W0*q),Math.round(H0*q),false)}else if(RR.shadowMap.autoUpdate){RR.shadowMap.autoUpdate=false}};
g.step(1/60,i);g.draw();g.reset();C.reset?.();$('go').disabled=false;$('go').textContent='Play';window.__ready=1;
$('go').onclick=()=>{on=1;$('c').style.display='none';a=performance.now()};
o.addEventListener('pointerdown',e=>{if(!on)return;try{o.setPointerCapture(e.pointerId)}catch{}const p=at(e);if(C.over?.()){g.reset();C.reset?.();T.clear();return}T.set(e.pointerId,{s:p,p});C.down?.(p)});
o.addEventListener('pointermove',e=>{const t=T.get(e.pointerId);if(t)t.p=at(e)});for(const n of['pointerup','pointercancel'])o.addEventListener(n,e=>T.delete(e.pointerId));
addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(!on)return;if(k.startsWith('arrow')||k==' ')e.preventDefault();if(e.repeat)return;if(k==' '&&C.over?.()){g.reset();C.reset?.();return}K[k]=1;C.key?.(k)});addEventListener('keyup',e=>K[e.key.toLowerCase()]=0);addEventListener('blur',()=>{for(const k in K)K[k]=0;T.clear()});
requestAnimationFrame(f)`;
function $C(){%(ctrl)s}
document.body.append(main);
</script></body></html>'''
G={}
G["football"]=dict(src="FOOT",title="Kick Off",bg="#0a1420",cover="rgba(6,16,34,.72)",btn="#ffd23f",
 how="Last minute, one all. Steer past the defenders, then hold SHOOT and let go in the yellow. Too much power hits the bar.",keys="Phone: joystick and buttons. Computer: arrows, D run, S pass, A shoot.",
 ctrl='''const ax=()=>[...T.values()].find(t=>t.s[0]<520&&t.s[1]>1150),hit=(x,y,r)=>[...T.values()].some(t=>near(t.s,x,y,r));let ov=0;return{over:()=>{const G=g.G;return G.ph=='lost'?performance.now()-ov>600:G.ph=='win'&&G.wt>2.3},input(){const G=g.G,j=ax();let x=(K.arrowright?1:0)-(K.arrowleft?1:0),z=(K.arrowdown?.6:0)-(K.arrowup?1:0);if(j){const c=near(j.s,185,1600,170)?[185,1600]:j.s;x=Math.max(-1,Math.min(1,(j.p[0]-c[0])/85));z=Math.max(-1,Math.min(.6,(j.p[1]-c[1])/85))}i.x=x;i.z=z;i.run=K.d||hit(980,1700,72)?1:0;i.pass=K.s||hit(820,1690,78)?1:0;i.shoot=K.a||hit(925,1530,100)?1:0;const b=G.b,p=G.p;if(b.o=='air'&&!G.bk){i.x=Math.max(-1,Math.min(1,(.25-p.x)*2));i.z=0;p.z+=(8.95-p.z)*.045}},after(){if(g.G.ph!='lost')ov=performance.now()}}''',
 rules=[("ev('shot',pw);shot(G.ax=2.1,","ev('shot',pw);shot(G.ax=pw>.5&&p.z<25?2.9:2.1,"),
  # a run into the box without shooting ends with the keeper
  ("if(k.dv){k.dv+=g;","if(own&&!G.hold&&p.z<6.5){b.o='';G.why='TOO LATE';G.ph='lost'}if(own&&G.hold>2.6){b.o='';G.ts=1;G.why='TOO SLOW';G.ph='lost'}if(k.dv){k.dv+=g;"),
  ("else{b.o='';G.ph='lost';ev('miss')}","else{b.o='';G.ts=1;G.why=b.y>=2.66?'OVER!':'SAVED!';G.ph='lost';ev('miss')}"),
  ("if(b.y<.14){G.ph='lost';ev('lost')}","if(b.y<.14){G.ts=1;G.why='MISSED IT';G.ph='lost';ev('lost')}"),
  ("T0('TACKLED',540,900,150,'#ff4a30',20);T0('press Space to try again',540,980,50,'#fff',10)","T0(G.why||'TACKLED',540,900,150,'#ff4a30',20);T0('Tap to try again',540,990,60,'#fff',10)"),
  ("'Make yours',540,390","'Tap to play again',540,390"),("Y,130*(1+","Y,130*(1+") if 0 else ("130*(1+.3*Math.exp(-s*10))","96*(1+.3*Math.exp(-s*10))"),
  ("[2,G.passes,G.beat+1][i]","[2,G.passes,G.beat][i]"),
  ("if(!G.goal&&!win){T0('AI made this',540,372,86,'#fff',16);T0('football game',540,462,86,'#ffd23f',16)}","if(!G.goal&&!win&&G.b.o=='air'&&!G.bk&&G.b.vy<0&&G.b.y<4.2)T0('TAP SHOOT!',540,440,120,'#ffd23f',18);else if(!G.goal&&!win&&G.T<3.2)T0('Steer past them',540,430,84,'#fff',16);else if(!G.goal&&!win&&!G.kickd&&!G.hold&&G.p.z<24&&G.ph=='play')T0('Hold SHOOT',540,430,96,'#ffd23f',16);")])
G["doomsday"]=dict(src="DOOM",title="The Last King",bg="#120a10",cover="rgba(20,6,10,.74)",btn="#ffd23f",
 how="Twenty five seconds to save the world. Get out of the red circle, fill the ULTIMATE ring, then hit it.",keys="Phone: drag to move, your hero fires alone, tap DASH, SWAP, ULTIMATE. Computer: arrows, hold A, S dash, D swap, F ultimate.",
 ctrl='''const Y=()=>0;let q={},ov=0;const btn=p=>p[1]>1480&&p[1]<1720?(Math.abs(p[0]-470)<62?'s':Math.abs(p[0]-600)<66?'d':Math.abs(p[0]-745)<85?'f':''):'';return{over:()=>{const G=g.G;return G.lost&&performance.now()-ov>700||G.E>3},reset(){q={}},down(p){const b=btn(p);if(b)q[b]=1},key(k){if('sdf'.includes(k))q[k]=1},input(){const G=g.G,d=[...T.values()].find(t=>!btn(t.s));i.l=K.arrowleft?1:0;i.r=K.arrowright?1:0;if(d){const w=(d.p[0]-540)/540*3.6;if(w>G.px+.12)i.r=1;if(w<G.px-.12)i.l=1}i.a=K.a||window.LITE||d?1:0;i.s=q.s||0;i.d=q.d||0;i.f=q.f&&G.ult>=100?1:0;i.sd=i.r?1:i.l?-1:0;q.s=q.d=0;if(q.f&&G.ult<100)q.f=0;if(!G.lost)ov=performance.now()}}''',
 rules=[("G.hp=Math.max(9,G.hp-n)","G.hp=Math.max(0,G.hp-n)"),
  ("T0('day 1 of making my',540,268,76,'#fff');T0('doomsday hero game 💀',540,352,76,'#fff');T0('made with AI, no coding',540,420,46,'#ffd23f');","T0(G.ult>99&&!G.U&&!G.E?'HIT ULTIMATE!':G.at&&!G.at.h?'Get out of the circle':'Fill the ULTIMATE ring',540,340,80,G.ult>99&&!G.U?'#ffd23f':'#fff');"),
  ("q.filter='blur(40px) brightness(.7)';",""),
  ("q.drawImage(c,c.width*.2,0,c.width*.6,c.height*.45,-80,-80,W+160,Y0+140);","bgC??=document.createElement('canvas');bgC.width=9;bgC.height=16;bgC.getContext('2d').drawImage(c,0,0,9,16);q.drawImage(bgC,0,0,9,7,-80,-80,W+160,Y0+140);"),
  ("q.drawImage(c,c.width*.2,c.height*.5,c.width*.6,c.height*.5,-80,Y0+Hh-60,W+160,1920-Y0-Hh+160);q.filter='none';","q.drawImage(bgC,0,8,9,8,-80,Y0+Hh-60,W+160,1920-Y0-Hh+160);q.fillStyle='rgba(0,0,0,.35)';q.fillRect(0,0,W,1920);"),
  ("const PZ=1.5;","let bgC;const PZ=1.5;"),
  ("if(E>2.75){q.fillStyle='#000';q.fillRect(0,0,W,1920);T0('day 2?',540,930,170,'#fff');T0('which hero do I add next?',540,1030,58,'#ffd23f')}","if(E>2.75){q.fillStyle='rgba(0,0,0,.86)';q.fillRect(0,0,W,1920);T0('YOU SAVED IT',540,860,130,'#ffd23f');T0('...for now. He is awake.',540,960,62,'#fff');T0('Score '+G.score.toLocaleString('en'),540,1060,70,'#fff');T0('Tap to play again',540,1200,60,'#ffd23f')}if(G.lost){q.fillStyle='rgba(30,0,0,.72)';q.fillRect(0,0,W,1920);T0(G.hp<=0?'YOU FELL':'TIME IS UP',540,900,150,'#ff4a30',20);T0('Tap to try again',540,1000,62,'#fff',10)}")])
G["dumpling"]=dict(src="DUMP",title="The Last Dumpling",bg="#0c0708",cover="rgba(16,6,6,.72)",btn="#ffd23f",
 how="You are the last dumpling. Jump the hands. Dodge or jump the chopsticks. A chilli keeps you safe for three seconds.",keys="Phone: tap left, right, or the middle to jump. Computer: arrow keys and Space.",
 ctrl='''let q={},sv=0;const best=()=>{try{return+localStorage.lastDumpling||0}catch{return 0}};return{over:()=>g.G.dead>1.5,reset(){q={};sv=0;g.G.best=best()},down(p){q[p[0]<360?'l':p[0]>720?'r':'j']=1},key(k){if(k=='arrowleft')q.l=1;if(k=='arrowright')q.r=1;if(k==' '||k=='arrowup')q.j=1},input(){i.l=q.l;i.r=q.r;i.j=q.j;q.l=q.r=0;if(q.j&&(g.G.y<=0||(q.jt=(q.jt||0)+1)>9)){q.j=0;q.jt=0}if(g.G.dead&&!sv){sv=1;const b=+g.G.dl.toFixed(1);if(b>best())try{localStorage.lastDumpling=b}catch{}}}}''',
 rules=[("ob:course()","ob:course().filter(o=>o.a>2.9)"),("'SPACE  to try again'","'Tap to try again'"),("lp>G.best?'NEW BEST':'Best '+G.best","!G.best?'':lp>G.best?'NEW BEST':'Best '+G.best"),
  ("G.dl.toFixed(1)+' laps   ·   '+(G.dl>G.best?'NEW BEST':'Best '+G.best)","G.dl.toFixed(1)+' laps'+(!G.best?'':'   ·   '+(G.dl>G.best?'NEW BEST':'Best '+G.best))"),
  ("'SPACE','JUMP'","window.LITE?'TAP':'SPACE','JUMP'")])
if __name__=="__main__":
    font=base64.b64encode((K/"FOOT/brico.woff2").read_bytes()).decode();three=(K/"FOOT/three.js").read_text(encoding="utf8")
    for n,g in G.items():
        rd=lambda f:(K/g["src"]/f).read_text(encoding="utf8")
        sub=lambda s:s.replace("'./real.js'","'real'").replace("'./cast.js'","'cast'").replace('"./real.js"',"'real'")
        c=dict(g,font=font,three=three,game=fix(sub(rd("game.js")),g["rules"],n),cast=sub(rd("cast.js")),real=real(rd("real.js")))
        for k in("game","cast","real","three"): assert "</script" not in c[k]
        o=D/n;(o/"play").mkdir(parents=True,exist_ok=True);h=SHELL%c
        (o/"play/index.html").write_text(h,encoding="utf8");(o/f"{n}-game.html").write_text(h,encoding="utf8");print(n,len(h)//1024,"KB")
