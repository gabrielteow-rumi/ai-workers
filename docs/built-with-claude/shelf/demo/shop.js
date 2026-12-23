// The Corner Shelf: demo shop. All brands are made up. Works on its own, no libraries.
const P=[
 ["Sunny Jam",4.5,"jar","#d7263d","#ffe1e6"],["Moon Coffee",12,"bag","#4a2c1a","#f6d9a8"],["Oat Cloud",3.8,"carton","#2f7fd1","#ffffff"],["Bee Happy",8.9,"jar","#e8a317","#fff3cf"],
 ["Crunchy Bits",5.2,"bag","#f97316","#fff0dc"],["Fizz Pop",2.2,"can","#7c3aed","#efe5ff"],["Butter Bites",6.5,"tin","#c2417c","#ffe3f0"],["Leaf Tea",7.4,"box","#0e7490","#dff6fb"],
 ["Sea Salt",3.1,"bottle","#64748b","#f1f5f9"],["Choco Bar",4.2,"box","#5b3420","#ffd9b0"],["Lemon Fizz",2.4,"can","#eab308","#fffbe0"],["Pasta Bow",3.6,"carton","#dc4c3e","#fff1dd"]];
const money=n=>"$"+n.toFixed(2);
function art([name,,k,c,l]){const w=name.split(" "),lab=(x,y,W,H,fs=13)=>`<rect x="${x}" y="${y}" width="${W}" height="${H}" rx="5" fill="${l}"/><text x="50" y="${y+H/2-2}" font-family="Brico,Arial" font-weight="800" font-size="${fs}" text-anchor="middle" fill="${c}">${w[0]}</text><text x="50" y="${y+H/2+fs-2}" font-family="Brico,Arial" font-weight="800" font-size="${fs}" text-anchor="middle" fill="${c}">${w[1]}</text>`,
 sh=(x,y,W,H)=>`<rect x="${x}" y="${y}" width="${W}" height="${H}" rx="${W/2}" fill="#fff" opacity=".35"/>`;
 const s={
 jar:`<rect x="22" y="14" width="56" height="17" rx="4" fill="${l}" stroke="${c}" stroke-width="2"/><path d="M20 38q0-7 8-7h44q8 0 8 7v78q0 10-10 10H30q-10 0-10-10z" fill="${c}"/>${lab(24,56,52,42)}${sh(25,38,5,70)}`,
 bag:`<path d="M18 16l64 0 4 12-2 92q0 6-6 6H22q-6 0-6-6l-2-92z" fill="${c}"/><path d="M16 14h68v12H16z" fill="${l}"/><path d="M16 26h68" stroke="${c}" stroke-dasharray="4 3"/>${lab(22,48,56,46,12.5)}${sh(22,34,5,78)}`,
 carton:`<path d="M24 34l12-22h28l12 22z" fill="${l}" stroke="${c}" stroke-width="2"/><rect x="34" y="6" width="32" height="9" rx="2" fill="${c}"/><rect x="22" y="34" width="56" height="92" rx="3" fill="${c}"/>${lab(27,54,46,48)}${sh(26,40,4,78)}`,
 can:`<path d="M27 26q0-8 8-8h30q8 0 8 8v90q0 10-8 10H35q-8 0-8-10z" fill="${c}"/><ellipse cx="50" cy="20" rx="19" ry="5" fill="#d7dde6"/><ellipse cx="50" cy="20" rx="6" ry="2" fill="#8b95a5"/>${lab(30,52,40,44,12)}${sh(32,30,5,84)}`,
 tin:`<rect x="8" y="58" width="84" height="68" rx="9" fill="${c}"/><rect x="5" y="48" width="90" height="17" rx="7" fill="${l}" stroke="${c}" stroke-width="2"/>${lab(19,74,62,42,14)}${sh(13,72,4,46)}`,
 box:`<rect x="16" y="34" width="68" height="92" rx="4" fill="${c}"/><path d="M16 34l7-10h54l7 10z" fill="${l}"/>${lab(23,56,54,46)}${sh(20,42,4,76)}`,
 bottle:`<rect x="41" y="4" width="18" height="16" rx="4" fill="${c}"/><path d="M42 20h16v14q16 7 16 22v58q0 12-12 12H38q-12 0-12-12V56q0-15 16-22z" fill="${c}"/>${lab(29,64,42,40)}${sh(31,54,5,60)}`};
 return `<svg viewBox="0 0 100 128" aria-hidden="true">${s[k]}</svg>`}
const BASK=`<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M18 26c0-22 28-22 28 0" fill="none" stroke="#fff" stroke-width="4"/><path d="M8 26h48l-6 30q-1 3-4 3H18q-3 0-4-3z" fill="#f97316"/><path d="M8 26h48v7H9z" fill="#ffb37a"/><path d="M22 38v15M32 38v15M42 38v15" stroke="#0f1b2d" stroke-width="3" stroke-linecap="round" opacity=".55"/></svg>`;
const item=i=>`<button class="pr1" data-i="${i}" aria-label="Add ${P[i][0]}, ${money(P[i][1])}">${art(P[i])}<span class="plus">+</span><span class="tag1">${money(P[i][1])}</span></button>`;
const shelf=a=>`<div class="shelf"><div class="glow"></div><div class="plank"></div><div class="in">${a.map(item).join("")}</div></div>`;
const basket=()=>`<div class="bask">${BASK}<div><div class="cnt" aria-live="polite">0 items</div><div class="tot">$0.00</div></div><button class="pay">Checkout</button></div>`;
