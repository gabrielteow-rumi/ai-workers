// The whole blocky street: used by the game (index.html) and by the reel, so the reel shows the real thing.
import * as T from './three.js';
const C = s => new T.Color(s), R = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647 })();
export const LOT = 12, N = 16, Z0 = -90, ROAD = 9, SHOPZ = Z0 + LOT * 5, PAD = { x: 18, z: SHOPZ };
export const RAMPS = [{ x: -3.5, z: 40, w: 5, l: 9, h: 3 }, { x: 3.5, z: -4, w: 5, l: 9, h: 3 }]; // you go up them riding towards -z
// things to jump over or steer around: x, z, width, kind
export const HAZ = [[3.2, 72, 5, 'bar'], [-6.4, 66, 2, 'cone'], [-7, 57, 3, 'hole'], [4.6, 52, 4, 'bar'], [-6.2, 11, 4, 'bar'], [4.4, 24, 2, 'cone'], [5.6, 15, 3, 'hole'], [5.8, 7, 2, 'cone'], [-6.6, 4, 4, 'bar'], [-5.4, -8, 3, 'hole'], [-3.6, -20, 6, 'bar'], [6.2, -19, 2, 'cone'], [0, -44, 5, 'bar'], [-5, -56, 3, 'hole'], [4, -60, 5, 'bar'], [-3, -72, 5, 'bar'], [3, -84, 3, 'hole']].map(([x, z, w, t]) => ({ x, z, w, t, h: t === 'hole' ? .35 : t === 'cone' ? 1.3 : 1.45, d: t === 'hole' ? 3 : 1.1 }));
export const back = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.2 * Math.pow(x - 1, 3) + 1.2 * Math.pow(x - 1, 2);
export const solids = [];
export function textTex(txt, bg, fg, w = 1024, h = 192, font = 800) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8;
  t.set = (s, b = bg, f = fg) => {
    g.fillStyle = b; g.fillRect(0, 0, w, h); g.fillStyle = f; g.textAlign = 'center'; g.textBaseline = 'middle';
    let z = h * .72; do { g.font = `${font} ${z}px Brico, "Arial Black", Arial, sans-serif`; z -= 4 } while (g.measureText(s).width > w * .92 && z > 20);
    g.fillText(s, w / 2, h * .54); t.needsUpdate = true
  }; t.set(txt); return t
}
export function makeWorld(shop = 'YOUR SHOP') {
  const S = new T.Scene(); S.background = C('#8fdcff'); S.fog = new T.Fog('#b9ebff', 90, 230);
  const boxes = [], planes = []; let grp = 0;
  const B = (x, y, z, w, h, d, col, o = {}) => { // y = bottom
    boxes.push({ p: new T.Vector3(x, y + h / 2, z), s: new T.Vector3(w, h, d), c: C(col), q: new T.Quaternion().setFromEuler(new T.Euler(o.rx || 0, o.ry || 0, o.rz || 0)), g: grp, r: R(), still: o.still });
    if (o.hit) solids.push({ x0: x - w / 2, x1: x + w / 2, z0: z - d / 2, z1: z + d / 2, y0: y, y1: y + h })
  };
  // ground
  B(0, -2, 0, 420, 1.9, 420, '#7ed957', { still: 1 }); B(0, -.1, 0, ROAD * 2, .1, 230, '#5b6275'); 
  for (const s of [-1, 1]) { B(s * 11.5, -.1, 0, 5, .5, 230, '#f3dcc0'); B(s * 9.1, -.1, 0, .35, .52, 230, '#ffffff'); B(s * 30, -.1, 0, 32, .4, 230, '#e8cfae') }
  for (let z = -108; z < 110; z += 8) B(0, 0, z, .35, .03, 4, '#ffd84a');
  for (const z of [SHOPZ + 14, 66]) for (let x = -7.6; x < 8; x += 2.2) B(x, 0, z, 1.2, .035, 5, '#ffffff');
  const wall = ['#ff8a65', '#ffd166', '#5ad1c8', '#ff9ebb', '#9d8cff', '#fff1da', '#7cc6fe'], trim = ['#ffffff', '#fff6e0'];
  const names = ['MAMAK 24 JAM', 'KEDAI RUNCIT', 'GUNTING RAMBUT', 'KLINIK', 'DOBI', 'BENGKEL MOTOR', 'NASI LEMAK', 'BUBBLE TEA', 'KEDAI BUKU', 'ROTI CANAI', 'KEDAI EMAS', 'PASAR MINI', 'KEDAI KASUT', 'DURIAN KING', 'TEH TARIK', 'KEDAI CERMIN'];
  const sg = ['#1f3b8f', '#d62839', '#0f766e', '#6d28d9', '#c2410c', '#1d4ed8', '#be185d'];
  let shopSign;
  for (const s of [-1, 1]) for (let i = 0; i < N; i++) {
    const z = Z0 + i * LOT, mine = s > 0 && i === 5, k = (i * 3 + (s > 0 ? 2 : 0)), col = mine ? '#ff5a1f' : wall[k % 7], tr = trim[i % 2], fl = mine ? 2 : 2 + (i * 7 + (s > 0 ? 3 : 0)) % 2, H = 5.4 + fl * 4.4;
    grp = 10 + i * 2 + (s > 0 ? 1 : 0);
    if (mine) { B(27.4, 0, z, 1, 5.4, LOT, col, { hit: 1 }); for (const e of [-1, 1]) B(20.7, 0, z + e * 5.7, 13.4, 5.4, .6, '#ffb089', { hit: 1 }); B(20.7, .3, z, 13.4, .12, 11, '#fff3d6'); for (let a = 0; a < 6; a++) for (let b = 0; b < 5; b++) if ((a + b) % 2) B(15.2 + a * 2.2, .42, z - 4.4 + b * 2.2, 2.2, .02, 2.2, '#ffd7a0');
      B(24.2, .4, z, 1.8, 2.2, 7, '#8b4a2b', { hit: 1 }); B(24, 2.6, z, 2.3, .25, 7.4, '#fff'); B(26.8, 2.2, z, .3, 3, 9, '#5a2d1a'); for (let b = 0; b < 8; b++) for (const y of [2.5, 3.9]) B(26.4, y, z - 3.8 + b * 1.08, .5, .8, .5, ['#ffd23f', '#fff', '#5ad1c8', '#ff8a65'][(b + (y > 3 ? 1 : 0)) % 4]);
      for (const b of [-2, 0, 2]) { B(24, 2.85, z + b, .7, .9, .7, '#fff'); B(24, 3.75, z + b, .6, .12, .6, '#8b4a2b') } }
    else { B(20.4 * s, 0, z, 13, 5.4, LOT, col, { hit: 1 }); const shut = i % 3;
      if (shut) { B(13.85 * s, .4, z, .2, 4, 8.6, shut === 1 ? '#cfd8e6' : '#7fe0ff'); for (let y = 0; y < (shut === 1 ? 8 : 0); y++) B(13.72 * s, .6 + y * .47, z, .1, .1, 8.6, '#a7b2c6'); if (shut === 2) for (const e of [-4.3, -1.4, 1.4, 4.3]) B(13.7 * s, .4, z + e, .2, 4, .25, '#fff') }
      else { B(13.85 * s, .4, z, .2, 4, 8.6, '#4a2c3a'); for (let a = 0; a < 7; a++) B(13.3 * s, .4, z - 3.7 + a * 1.22, 1.1, 1.1 + (a * 5 % 3) * .35, 1.05, ['#ff5d5d', '#ffd23f', '#6ddc6d', '#ff9f43'][a % 4]) } }
    // five-foot way: upper floor sits over the walkway on pillars
    for (const e of [-1, 1]) B(9.9 * s, .4, z + e * 5.65, .8, 5, .7, tr, { hit: 1 });
    B(18.2 * s, 5.4, z, 17.4, H - 5.4, LOT, col); B(9.3 * s, 5.3, z, .3, .5, LOT, tr);
    for (let f = 0; f < fl; f++) { const y = 8.4 + f * 4.2; if (f === 0 && fl > 2 || f > 0 || 1) for (const e of [-3.6, 0, 3.6]) { B(9.42 * s, y, z + e, .2, 2.4, 2, '#fff'); B(9.3 * s, y + .15, z + e, .2, 2.1, 1.6, '#58b8f0'); B(9.05 * s, y + .15, z + e - 1.35, .3, 2.1, .75, ['#0ea5a3', '#ef476f', '#3a86ff', '#fb8500'][(i + 1) % 4]); B(9.05 * s, y + .15, z + e + 1.35, .3, 2.1, .75, ['#0ea5a3', '#ef476f', '#3a86ff', '#fb8500'][(i + 1) % 4]) } if (i % 2 === f % 2) B(8.9 * s, y - .9, z + 1.9, 1, .8, 1.4, '#f4f7fb') }
    B(18.2 * s, H, z, 18, .6, LOT, tr); if (i % 3 === 1) { B(17 * s, H + .6, z, 2.6, 2.4, 2.6, '#ff6b6b'); B(17 * s, H + 3, z, 2, .4, 2, '#fff') }
    if (!mine && i % 2) for (let a = 0; a < 6; a++) B(8 * s, 5.05, z - 5 + a * 2, 2.6, .16, 2, a % 2 ? '#fff' : sg[(k + 1) % 7], { rz: s * .28 });
    const t = textTex(mine ? shop : names[(i + (s > 0 ? 7 : 0)) % 16], mine ? '#14162b' : sg[k % 7], mine ? '#ffd23f' : '#ffffff'); if (mine) shopSign = t;
    const w = mine ? 11.4 : 10.4, h = mine ? 2.5 : 1.9; B((mine ? 8.75 : 8.95) * s, mine ? 5.5 : 5.75, z, .5, h + .3, w + .3, mine ? '#ffd23f' : '#fff');
    const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map: t })); m.position.set((mine ? 8.75 : 8.95) * s - s * .27, (mine ? 5.5 : 5.75) + h / 2 + .15, z); m.rotation.y = -s * Math.PI / 2; m.userData = { g: grp, r: .9 }; planes.push(m); S.add(m)
  }
  grp = 50; // street life
  for (let i = 0; i < 9; i++) for (const s of [-1, 1]) { const z = -98 + i * 24 + (s > 0 ? 12 : 0); if (Math.abs(z - SHOPZ) < 9 && s > 0) continue; B(8.3 * s, 0, z, .7, 7.5, .7, '#a9713f', { hit: 1 }); B(8.3 * s, 0, z, 1.8, .6, 1.8, '#fff'); for (let a = 0; a < 6; a++) { const r = a * Math.PI / 3; B(8.3 * s + Math.cos(r) * 1.7, 7.4, z + Math.sin(r) * 1.7, 3.6, .3, 1.1, a % 2 ? '#35c46a' : '#2aa85a', { ry: -r, rz: -.3 }) } B(8.3 * s, 7.4, z, 1, .8, 1, '#7a4a22') }
  for (const [x, z] of [[-11.6, 30], [-11.6, 20], [11.6, 8], [-11.6, -52]]) { B(x, .4, z, 1.8, 1.5, 1.8, '#ff4d6d'); B(x, 1.9, z, 2.3, .2, 2.3, '#fff'); for (const [a, b] of [[1.7, 0], [-1.7, 0], [0, 1.7], [0, -1.7]]) B(x + a * .8, .4, z + b, .8, .9, .8, ['#3a86ff', '#ffd23f'][a ? 0 : 1]); B(x + .3, 2.1, z, .4, .7, .4, '#e8a15c') }
  for (const r of RAMPS) { const a = Math.atan2(r.h, r.l), L = Math.hypot(r.h, r.l); for (let k = 0; k < 5; k++) { const f = (k + .5) / 5; boxes.push({ p: new T.Vector3(r.x, r.h * f - .15, r.z + r.l / 2 - r.l * f), s: new T.Vector3(r.w, .3, L / 5), c: C(k % 2 ? '#ffffff' : '#ff3d5a'), q: new T.Quaternion().setFromEuler(new T.Euler(a, 0, 0)), g: 50, r: R() }) } B(r.x, 0, r.z - r.l / 2 + .4, r.w, r.h - .3, .6, '#2b2f45') }
  for (const h of HAZ) { const { x, z, w } = h;
    if (h.t === 'bar') { for (const e of [-1, 1]) { B(x + e * (w / 2 - .3), 0, z, .35, 1.5, .9, '#2b2f45'); B(x + e * (w / 2 - .3), 1.5, z, .5, .4, .5, '#ff9f1c') } const n = Math.round(w / .8); for (let k = 0; k < n; k++) for (const y of [.35, .95]) B(x - w / 2 + (k + .5) * w / n, y, z, w / n, .42, .3, (k + (y > .5 ? 1 : 0)) % 2 ? '#ffffff' : '#ff3d3d') }
    else if (h.t === 'cone') for (const e of [-.75, .75]) { B(x + e, 0, z, 1.1, .16, 1.1, '#ff6b1a'); B(x + e, .16, z, .72, .45, .72, '#ff6b1a'); B(x + e, .61, z, .52, .3, .52, '#ffffff'); B(x + e, .91, z, .34, .45, .34, '#ff6b1a') }
    else { B(x, .001, z, w, .03, 3, '#2a2d3a'); B(x, .01, z, w * .72, .03, 2.1, '#12131c'); for (const [a, b] of [[-.5, -.4], [.5, .3], [-.3, .5], [.42, -.5]]) B(x + a * w, 0, z + b * 3, .7, .22, .6, '#7b8296') } }
  // end walls, towers and clouds far away
  grp = 60; for (let i = -6; i < 7; i++) for (const s of [-1, 1]) B(i * 9, 0, s * 116, 7, 6 + (i * i * 5 % 9), 4, i % 2 ? '#35c46a' : '#2aa85a');
  for (const x of [-13, 13]) for (let k = 0; k < 6; k++) B(x, k * 13, -175, 15 - k * 2.2, 13, 15 - k * 2.2, k % 2 ? '#d7ecff' : '#b7d9f7', { still: 1 }); B(0, 36, -175, 18, 2, 4, '#d7ecff', { still: 1 });
  for (let i = 0; i < 16; i++) { const x = (i % 2 ? 1 : -1) * (45 + i * 9), h = 20 + i * 11 % 35; B(x, 0, -165 - i % 3 * 12, 16, h, 14, ['#c9e6ff', '#ffe3d1', '#e5dcff'][i % 3], { still: 1 }) }
  for (let i = 0; i < 12; i++) { const x = -120 + i * 22, y = 52 + i * 13 % 28, z = -130 + i * 37 % 60; for (let k = 0; k < 3; k++) B(x + k * 7, y + (k === 1 ? 2 : 0), z, 10, 5, 7, '#ffffff', { still: 1 }) }
  const geo = new T.BoxGeometry(1, 1, 1), inst = new T.InstancedMesh(geo, new T.MeshLambertMaterial(), boxes.length); inst.castShadow = inst.receiveShadow = true; inst.frustumCulled = false;
  const M = new T.Matrix4(), P = new T.Vector3(), V = new T.Vector3(), Q = new T.Quaternion(), E = new T.Euler(); boxes.forEach((b, i) => inst.setColorAt(i, b.c)); S.add(inst);
  // k = seconds since the build began; big number = finished
  const delay = (g, r) => g < 10 ? r * .3 : g >= 60 ? .3 + r * .5 : g >= 50 ? 1.9 + r * 1 : .35 + Math.abs((g - 10) / 2 - 9) * .1 + r * .9;
  let built = 0; const build = k => { if (k > 9 && built) return; built = k > 9; boxes.forEach((b, i) => { const a = b.still ? 1 : back((k - delay(b.g, b.r)) / .5); if (a <= 0) M.makeScale(0, 0, 0); else { P.copy(b.p); P.y += (1 - a) * 26; E.set((1 - a) * 2 * b.r, (1 - a) * 3, 0); Q.setFromEuler(E).multiply(b.q); V.copy(b.s).multiplyScalar(Math.min(1, .3 + .7 * a)); M.compose(P, Q, V) } inst.setMatrixAt(i, M) }); inst.instanceMatrix.needsUpdate = true; planes.forEach(p => p.visible = k > delay(p.userData.g, 1) + .55) }; build(99);
  S.add(new T.HemisphereLight('#ffffff', '#ffd9b0', 1.75)); const sun = new T.DirectionalLight('#fff3d6', 2.5); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -48, right: 48, top: 48, bottom: -48, near: 1, far: 190 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .06; S.add(sun, sun.target);
  const light = (x, z) => { sun.target.position.set(x, 0, z - 14); sun.position.set(x - 38, 72, z + 26) }; light(0, 0);
  // your prize pad
  const pad = new T.Group(), ring = new T.Mesh(new T.BoxGeometry(4.6, .2, 4.6), new T.MeshBasicMaterial({ color: '#ffd23f' })), beam = new T.Mesh(new T.CylinderGeometry(2, 2, 30, 24, 1, true), new T.MeshBasicMaterial({ color: '#ffe680', transparent: true, opacity: .28, side: 2, depthWrite: false })); beam.position.y = 15; pad.add(ring, beam); pad.position.set(PAD.x, .5, PAD.z); S.add(pad); beam.visible = false;
  const coins = [], cg = new T.CylinderGeometry(.95, .95, .28, 20).rotateX(Math.PI / 2), cg2 = new T.BoxGeometry(.3, .95, .36), cm = new T.MeshLambertMaterial({ color: '#ffc21a', emissive: '#c97a00', emissiveIntensity: .55 }), cm2 = new T.MeshLambertMaterial({ color: '#fff0a8', emissive: '#c99a30', emissiveIntensity: .5 });
  const coin = (x, y, z) => { const c = new T.Group(), a = new T.Mesh(cg, cm); a.castShadow = true; c.add(a, new T.Mesh(cg2, cm2)); c.position.set(x, y, z); c.userData = { y, got: 0 }; S.add(c); coins.push(c) };
  for (let i = 0; i < 5; i++) coin(-3.5, 1.5, 78 - i * 5); for (let i = 0; i < 5; i++) { const f = i / 4; coin(-3.5, 4.6 + 3 * Math.sin(f * Math.PI), 34 - i * 4) } for (let i = 0; i < 5; i++) coin(Math.sin(i * 1.2) * 5, 1.5, 12 - i * 4); for (let i = 0; i < 4; i++) coin(3.5, 4.8 + 2.4 * Math.sin(i / 3 * Math.PI), -10 - i * 3); for (let i = 0; i < 6; i++) coin(-4 + i * 1.6, 1.5, -50 - i * 6);
  // confetti
  const CN = 160, conf = new T.InstancedMesh(new T.BoxGeometry(.34, .34, .08), new T.MeshBasicMaterial(), CN); conf.frustumCulled = false; const cv = []; for (let i = 0; i < CN; i++) { conf.setColorAt(i, C(['#ffd23f', '#ff5a1f', '#5ad1c8', '#ff9ebb', '#ffffff', '#3a86ff'][i % 6])); const a = R() * 6.28, r = 2 + R() * 6; cv.push([Math.cos(a) * r, 9 + R() * 9, Math.sin(a) * r, R() * 9]) } S.add(conf);
  const confetti = (k, x, y, z) => { conf.visible = k > 0 && k < 4; if (conf.visible) { cv.forEach((c, i) => { E.set(c[3] + k * 6, k * 5 + c[3], k * 4); M.compose(P.set(x + c[0] * k * .8, Math.max(.6, y + c[1] * k - 6.5 * k * k), z + c[2] * k * .8), Q.setFromEuler(E), V.setScalar(1)); conf.setMatrixAt(i, M) }); conf.instanceMatrix.needsUpdate = true } }; confetti(0);
  return { S, build, light, sun, coins, confetti, pad, beam, shop: s => shopSign.set(s || 'YOUR SHOP'), count: boxes.length }
}
// ---------- people, bike, cars, cats ----------
const lam = c => new T.MeshLambertMaterial({ color: c });
const bx = (g, w, h, d, c, x = 0, y = 0, z = 0, rx = 0) => { const m = new T.Mesh(new T.BoxGeometry(w, h, d), typeof c === 'string' ? lam(c) : c); m.position.set(x, y, z); m.rotation.x = rx; m.castShadow = true; g.add(m); return m };
const FACE = {};
function face(kind) { if (FACE[kind]) return FACE[kind]; const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#ffcf9e'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#fff'; for (const x of [78, 178]) { g.beginPath(); g.ellipse(x, 116, 30, 38, 0, 0, 7); g.fill() } g.fillStyle = '#23180f'; for (const x of [82, 174]) { g.beginPath(); g.ellipse(x, 122, 17, 24, 0, 0, 7); g.fill() } g.fillStyle = '#fff'; for (const x of [88, 180]) { g.beginPath(); g.arc(x, 112, 7, 0, 7); g.fill() } g.strokeStyle = '#4a2c17'; g.lineWidth = 12; g.lineCap = 'round'; g.beginPath(); g.moveTo(50, 66); g.lineTo(100, kind === 'wow' ? 50 : 62); g.moveTo(206, 66); g.lineTo(156, kind === 'wow' ? 50 : 62); g.stroke(); g.fillStyle = '#ff9d8a'; for (const x of [40, 216]) { g.beginPath(); g.ellipse(x, 172, 18, 12, 0, 0, 7); g.fill() } g.fillStyle = '#7a1f2b'; g.beginPath(); if (kind === 'wow') g.ellipse(128, 196, 24, 30, 0, 0, 7); else { g.moveTo(82, 178); g.quadraticCurveTo(128, 250, 174, 178); g.closePath() } g.fill(); if (kind !== 'wow') { g.fillStyle = '#fff'; g.fillRect(96, 179, 64, 12) } const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return FACE[kind] = new T.MeshLambertMaterial({ map: t }) }
export function makeHero(shirt = '#ff5a1f', pants = '#2446c8', hat = '#ffd23f') {
  const g = new T.Group(), body = new T.Group(); g.add(body); const sk = '#ffcf9e';
  const limb = (x, y, w, h, c1, c2) => { const l = new T.Group(); l.position.set(x, y, 0); bx(l, w, h * .62, .72, c1, 0, -h * .31); bx(l, w * .96, h * .38, .7, c2, 0, -h * .81); body.add(l); return l };
  const legL = limb(-.4, 1.4, .72, 1.4, pants, '#1b1f33'), legR = limb(.4, 1.4, .72, 1.4, pants, '#1b1f33'), armL = limb(-1.08, 2.8, .62, 1.4, shirt, sk), armR = limb(1.08, 2.8, .62, 1.4, shirt, sk);
  bx(body, 1.55, 1.45, .82, shirt, 0, 2.1); bx(body, 1.57, .3, .84, '#ffffff', 0, 2.05);
  const head = new T.Group(); head.position.y = 2.86; body.add(head); const s = lam(sk), hm = new T.Mesh(new T.BoxGeometry(1.25, 1.15, 1.15), [s, s, s, s, face('smile'), s]); hm.position.y = .58; hm.rotation.y = Math.PI; hm.castShadow = true; head.add(hm);
  bx(head, 1.42, .5, 1.36, hat, 0, 1.12); bx(head, 1.46, .16, .6, hat, 0, .95, -.75); bx(head, .3, .52, 1.38, '#fff', 0, 1.13);
  g.pose = (mode, ph = 0, k = 1) => { const s = Math.sin(ph) * k; body.position.y = 0; body.rotation.set(0, 0, 0); armL.rotation.set(0, 0, 0); armR.rotation.set(0, 0, 0); head.rotation.set(0, 0, 0);
    if (mode === 'ride') { legL.rotation.set(1.25, 0, -.18); legR.rotation.set(1.25, 0, .18); armL.rotation.x = armR.rotation.x = 1.15; body.rotation.x = -.08 } else if (mode === 'air') { legL.rotation.x = .7; legR.rotation.x = -.5; armL.rotation.z = -2.5; armR.rotation.z = 2.5 } else if (mode === 'cheer') { const b = Math.abs(Math.sin(ph)); body.position.y = b * .9; armL.rotation.z = -2.6 - .3 * s; armR.rotation.z = 2.6 + .3 * s; legL.rotation.x = legR.rotation.x = 0 } else if (mode === 'wave') { legL.rotation.x = legR.rotation.x = 0; armR.rotation.z = 2.5 + .45 * Math.sin(ph); head.rotation.z = .08 * Math.sin(ph / 2) } else { legL.rotation.x = s * .95; legR.rotation.x = -s * .95; armL.rotation.x = -s * .9; armR.rotation.x = s * .9; body.position.y = Math.abs(Math.cos(ph)) * .1 * k } };
  g.mood = m => hm.material = [s, s, s, s, face(m), s]; g.head = head; g.pose('walk', 0, 0); return g
}
export function makeBike(col = '#e11d48') {
  const g = new T.Group(), wh = []; const wheel = z => { const w = new T.Group(); const t = new T.Mesh(new T.CylinderGeometry(.82, .82, .34, 18).rotateZ(Math.PI / 2), lam('#20222e')), r = new T.Mesh(new T.CylinderGeometry(.5, .5, .38, 8).rotateZ(Math.PI / 2), lam('#e6ebf5')); t.castShadow = true; w.add(t, r); bx(w, .4, .14, .95, '#8e97ab'); w.position.set(0, .82, z); g.add(w); wh.push(w) }; wheel(-1.75); wheel(1.6);
  bx(g, .6, .5, 2.5, col, 0, 1.15, .35, -.05); bx(g, .74, .34, 1.9, '#20222e', 0, 1.62, .7); bx(g, .7, .34, 1.2, col, 0, 1.35, 1.75, .25); bx(g, 1.25, 1.55, .2, col, 0, 1.5, -.95, -.32); bx(g, 1.05, 1.1, .1, '#fff', 0, 1.55, -1.08, -.32); bx(g, .3, 2, .3, '#c9d1e0', 0, 1.65, -1.45, -.28); bx(g, 1.9, .16, .16, '#20222e', 0, 2.62, -1.05); for (const x of [-.95, .95]) { bx(g, .42, .2, .24, '#ff9f1c', x, 2.62, -1.05); bx(g, .4, .34, .08, '#cfe8ff', x * .85, 3.05, -1.1) }
  bx(g, .75, .55, .5, col, 0, 2.45, -1.35); bx(g, .46, .36, .12, '#fff7c2', 0, 2.45, -1.64); bx(g, 1.1, .7, .8, '#f4f7fb', 0, 1.95, -2.05); bx(g, .3, .22, 1.7, '#aeb7c9', .5, .8, 1); bx(g, .7, .2, .12, '#ff2d2d', 0, 1.5, 2.36); bx(g, .7, .1, .9, col, 0, 1.72, -1.75);
  g.spin = a => wh.forEach(w => w.rotation.x = -a); return g
}
export function makeCar(col) { const g = new T.Group(); bx(g, 3.2, 1.2, 6, col, 0, 1.1); bx(g, 2.8, 1.1, 3.1, '#cdeeff', 0, 2.2, .3); bx(g, 2.9, .2, 3.2, col, 0, 2.82, .3); for (const x of [-1.6, 1.6]) for (const z of [-1.9, 1.9]) { const w = new T.Mesh(new T.CylinderGeometry(.62, .62, .4, 14).rotateZ(Math.PI / 2), lam('#20222e')); w.position.set(x, .62, z); g.add(w) } for (const x of [-1.1, 1.1]) { bx(g, .6, .35, .1, '#fff7c2', x, 1.25, -3.02); bx(g, .6, .35, .1, '#ff2d2d', x, 1.25, 3.02) } return g }
export function makeDurian() { const g = new T.Group(), b = new T.Mesh(new T.IcosahedronGeometry(1, 1), new T.MeshLambertMaterial({ color: '#a8c93a', flatShading: true })); b.castShadow = true; g.add(b); const v = new T.Vector3(), sp = new T.InstancedMesh(new T.ConeGeometry(.2, .42, 4), lam('#d9e85a'), 60), M = new T.Matrix4(), q = new T.Quaternion(), up = new T.Vector3(0, 1, 0); for (let i = 0; i < 60; i++) { const y = 1 - (i + .5) / 30, r = Math.sqrt(1 - y * y), a = i * 2.39996; v.set(Math.cos(a) * r, y, Math.sin(a) * r); q.setFromUnitVectors(up, v); M.compose(v.clone().multiplyScalar(1.05), q, new T.Vector3(1, 1, 1)); sp.setMatrixAt(i, M) } sp.castShadow = true; g.add(sp); bx(g, .22, .6, .22, '#7a4a22', 0, 1.25); return g }
export function makeCat(c = '#ff9f43') { const g = new T.Group(); bx(g, .7, .6, 1.4, c, 0, .75); bx(g, .8, .7, .7, c, 0, 1.2, -.85); for (const x of [-.26, .26]) { bx(g, .2, .28, .16, c, x, 1.65, -.85); bx(g, .14, .18, .05, '#1b1f33', x * .8, 1.3, -1.21) } const l = []; for (const x of [-.22, .22]) for (const z of [-.5, .5]) l.push(bx(g, .2, .5, .2, '#fff', x, .25, z)); const t = bx(g, .18, .95, .18, c, 0, 1.35, .75, .35); g.walk = p => { l.forEach((m, i) => m.position.z = (i % 2 ? .5 : -.5) + Math.sin(p + (i % 3 ? 0 : 3.1)) * .2); t.rotation.z = Math.sin(p * .5) * .35 }; return g }
export const TR = { x: 0, z: 0 };
export function groundAt(x, z) { let y = Math.abs(x) > ROAD ? .4 : 0; for (const r of RAMPS) if (Math.abs(x - r.x) < r.w / 2 && Math.abs(z - r.z) < r.l / 2) y = Math.max(y, r.h * (r.z + r.l / 2 - z) / r.l); return y }
export { T };
