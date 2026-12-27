#!/usr/bin/env node
// style-twin: study a video's style, then check and render a new one. Needs Node 22+, ffmpeg, and Chrome or Edge. No npm packages. MIT, RUMI.
import { spawn, spawnSync, execFileSync } from 'node:child_process';
import { mkdirSync, writeFileSync, existsSync, rmSync, mkdtempSync, readdirSync } from 'node:fs';
import { join, resolve, dirname, basename } from 'node:path';
import { pathToFileURL } from 'node:url';
import { tmpdir } from 'node:os';
const [cmd, ...rest] = process.argv.slice(2), opt = {}, pos = [];
for (let i = 0; i < rest.length; i++) rest[i].startsWith('--') ? (opt[rest[i].slice(2)] = rest[++i]) : pos.push(rest[i]);
const die = m => { console.error('STOP: ' + m); process.exit(1); };
const has = (b, a = ['-version']) => { const r = spawnSync(b, a, { stdio: 'ignore' }); return !r.error && r.status === 0; };
const ff = a => execFileSync('ffmpeg', ['-nostdin', '-v', 'error', '-y', ...a], { maxBuffer: 1 << 30, stdio: ['ignore', 'pipe', 'inherit'] });
function browser() {
  const w = [process.env.PROGRAMFILES, process.env['PROGRAMFILES(X86)'], process.env.LOCALAPPDATA].filter(Boolean);
  const l = [process.env.CHROME_PATH, ...w.flatMap(p => [join(p, 'Google/Chrome/Application/chrome.exe'), join(p, 'Microsoft/Edge/Application/msedge.exe')]),
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge', '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/usr/bin/microsoft-edge'];
  return l.find(p => p && existsSync(p));
}
function check() {
  const v = +process.versions.node.split('.')[0], r = [['Node 22 or newer', v >= 22], ['ffmpeg', has('ffmpeg')], ['ffprobe', has('ffprobe')], ['Chrome or Edge', !!browser()], ['yt-dlp (only for links)', has('yt-dlp', ['--version'])]];
  r.forEach(([n, ok]) => console.log((ok ? 'ok       ' : 'MISSING  ') + n)); return r.slice(0, 4).every(x => x[1]);
}
const info = f => { const s = JSON.parse(execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,avg_frame_rate:format=duration', '-of', 'json', f])); const v = s.streams[0], [a, b] = v.avg_frame_rate.split('/'); return { width: v.width, height: v.height, fps: +(a / b).toFixed(2), seconds: +(+s.format.duration).toFixed(2) }; };
const hex = c => '#' + c.map(x => Math.round(x).toString(16).padStart(2, '0')).join('');

function study() {
  const src = pos[0] && resolve(pos[0]); if (!src || !existsSync(src)) die('give me a video file: study video.mp4 --out study');
  const out = resolve(opt.out || 'study'), from = +(opt.from || 0), m = info(src), len = Math.min(60, +(opt.seconds || 60), m.seconds - from); mkdirSync(out, { recursive: true });
  const cut = ['-ss', String(from), '-t', String(len), '-i', src], W = 48, H = Math.max(8, Math.round(48 * m.height / m.width / 2) * 2), N = W * H * 3, FPS = 12;
  // 1. sheets of stills Claude can read
  const tw = m.height > m.width ? 270 : 420, rows = n => Math.ceil(n / 8);
  ff([...cut, '-vf', `fps=1,scale=${tw}:-2,tile=8x${rows(Math.max(1, Math.floor(len)))}:padding=6`, '-frames:v', '1', '-q:v', '3', join(out, 'every_second.jpg')]);
  const op = Math.min(3, len); ff(['-ss', String(from), '-t', String(op), '-i', src, '-vf', `fps=8,scale=${tw}:-2,tile=8x${rows(Math.ceil(op * 8))}:padding=6`, '-frames:v', '1', '-q:v', '3', join(out, 'opening_8_per_second.jpg')]);
  // 2. how often the picture changes
  const raw = ff([...cut, '-vf', `fps=${FPS},scale=${W}:${H}`, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']), n = Math.floor(raw.length / N), d = [0];
  for (let i = 1; i < n; i++) { let s = 0; for (let k = 0; k < N; k++) s += Math.abs(raw[i * N + k] - raw[(i - 1) * N + k]); d.push(s / N); }
  const sorted = [...d].sort((a, b) => a - b), th = Math.max(5, sorted[Math.floor(n * .5)] * 4), ch = [];
  d.forEach((x, i) => { if (x < th || i < 4) return; const t = +(from + i / FPS).toFixed(2), l = ch[ch.length - 1]; if (l && t - l.at < .6) { if (x > l.size) l.size = +x.toFixed(1); return; } ch.push({ at: t, size: +x.toFixed(1) }); });
  const still = d.filter(x => x < .4).length / n;
  // 3. colours, by share of the screen
  const bin = new Map(); for (let i = 0; i < n; i += 6) for (let k = i * N; k < (i + 1) * N; k += 3) { const q = (raw[k] >> 4) << 8 | (raw[k + 1] >> 4) << 4 | raw[k + 2] >> 4, b = bin.get(q) || [0, 0, 0, 0]; b[0]++; b[1] += raw[k]; b[2] += raw[k + 1]; b[3] += raw[k + 2]; bin.set(q, b); }
  let tot = 0; const cs = [...bin.values()].map(b => (tot += b[0], { n: b[0], c: [b[1] / b[0], b[2] / b[0], b[3] / b[0]] })).sort((a, b) => b.n - a.n), pal = [], acc = [];
  const far = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]);
  for (const x of cs) { const p = pal.find(y => far(x.c, y.c) < 80); if (p) p.n += x.n; else if (pal.length < 14) pal.push({ ...x }); }
  for (const x of cs) { const s = Math.max(...x.c) - Math.min(...x.c); if (s > 105 && x.n / tot > .0008 && !acc.some(y => far(x.c, y.c) < 90)) acc.push(x); if (acc.length > 5) break; }
  const row = x => ({ hex: hex(x.c), share: (100 * x.n / tot).toFixed(1) + '%' });
  const big = ch.length, rep = { file: basename(src), ...m, studied: { from, seconds: +len.toFixed(2) }, bigChanges: ch, secondsPerBigChange: +(len / (big + 1)).toFixed(2), partOfTimeAlmostStill: Math.round(100 * still) + '%', mainColours: pal.sort((a, b) => b.n - a.n).slice(0, 7).map(row), strongColours: acc.map(row), note: 'Changes are counted by pixel difference. Check them against the sheets: a moving camera adds false ones, small text changes are missed.' };
  writeFileSync(join(out, 'report.json'), JSON.stringify(rep, null, 1));
  // 4. close look at the 4 biggest changes
  const top = [...ch].sort((a, b) => b.size - a.size).slice(0, 4).sort((a, b) => a.at - b.at);
  top.forEach((c, i) => ff(['-ss', String(Math.max(0, c.at - .25)), '-t', '0.67', '-i', src, '-vf', `fps=12,scale=${tw}:-2,tile=8x1:padding=6`, '-frames:v', '1', '-q:v', '3', join(out, `change_${i + 1}_at_${c.at}s.jpg`)]));
  console.log(JSON.stringify({ ...rep, bigChanges: ch.map(c => c.at).join(' ') }, null, 1)); console.log('sheets in ' + out + ': ' + readdirSync(out).filter(f => f.endsWith('.jpg')).join(', '));
}

async function stage(file, fn) {
  const b = browser(); if (!b) die('no Chrome or Edge found'); const f = resolve(file); if (!existsSync(f)) die('no such file: ' + f);
  const prof = mkdtempSync(join(tmpdir(), 'twin-')), p = spawn(b, ['--headless=new', '--hide-scrollbars', '--no-first-run', '--allow-file-access-from-files', '--remote-debugging-port=0', '--user-data-dir=' + prof, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  const url = await new Promise((ok, no) => { let s = ''; p.stderr.on('data', d => { s += d; const m = s.match(/ws:\/\/\S+/); if (m) ok(m[0]); }); setTimeout(() => no(new Error('browser did not start')), 20000).unref(); });
  const host = url.match(/ws:\/\/([^/]+)/)[1], open = u => new Promise((ok, no) => { const w = new WebSocket(u); w.onopen = () => ok(w); w.onerror = () => no(new Error('no browser connection')); });
  const page = async () => {
    const tab = await (await fetch(`http://${host}/json/new?about:blank`, { method: 'PUT' })).json(), ws = await open(tab.webSocketDebuggerUrl), wait = new Map(); let id = 0;
    ws.onmessage = e => { const m = JSON.parse(e.data); if (wait.has(m.id)) { wait.get(m.id)(m); wait.delete(m.id); } };
    const send = (method, params = {}) => new Promise((ok, no) => { const i = ++id; wait.set(i, m => m.error || m.result?.exceptionDetails ? no(new Error(m.error?.message || m.result.exceptionDetails.exception?.description || 'page error')) : ok(m.result)); ws.send(JSON.stringify({ id: i, method, params })); });
    const js = async e => (await send('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true })).result.value;
    await send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: pathToFileURL(f).href + '?still=1' });
    for (let i = 0; ; i++) { if (await js("typeof window.render==='function'&&document.readyState==='complete'").catch(() => false)) break; if (i > 60) throw new Error('the page never set window.render(t). Start from scripts/stage.html'); await new Promise(r => setTimeout(r, 200)); }
    await js('document.fonts.ready.then(()=>1)');
    return { js, shot: async (t, q) => { await js(`(async()=>{window.render(${t});await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))})()`); return Buffer.from((await send('Page.captureScreenshot', q ? { format: 'jpeg', quality: q } : { format: 'png' })).data, 'base64'); } };
  };
  try { return await fn(page); } finally { try { const w = await open(url); w.send('{"id":1,"method":"Browser.close"}'); } catch { p.kill(); } await new Promise(r => { p.on('exit', r); setTimeout(() => { p.kill(); r(); }, 5000).unref(); }); try { rmSync(prof, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); } catch {} }
}
const LOOK = `(()=>{const o=[],s=document.getElementById('stage')||document.body;const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(!e||e.closest('[data-bleed]')||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;let a=1;for(let x=e;x;x=x.parentElement)a*=+getComputedStyle(x).opacity;if(a<.3)continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(!b.width)continue;const t=n.textContent.trim().slice(0,30);if(b.left<8||b.right>1072||b.top<8||b.bottom>1912)o.push('cut off: "'+t+'"');else if(b.bottom>1560&&!e.closest('[data-small]'))o.push('too low, app buttons cover it: "'+t+'"');if(b.height<30&&!e.closest('[data-small]'))o.push('too small for a phone: "'+t+'"')}return o})()`;
async function snap() {
  const f = pos[0], out = resolve(opt.out || 'snap.jpg'), dir = mkdtempSync(join(tmpdir(), 'twin-s-'));
  await stage(f, async page => {
    const p = await page(), D = await p.js('window.DURATION'), ts = opt.at ? opt.at.split(',').map(Number) : Array.from({ length: 8 }, (_, i) => +(D * i / 8 + (i ? .05 : 0)).toFixed(2)); let bad = 0;
    for (let i = 0; i < ts.length; i++) { writeFileSync(join(dir, `${String(i).padStart(3, '0')}.png`), await p.shot(ts[i])); for (const m of new Set(await p.js(LOOK))) { bad++; console.log(`${ts[i]}s ${m}`); } }
    ff(['-framerate', '1', '-i', join(dir, '%03d.png'), '-vf', `scale=${+(opt.size || 270)}:-2,tile=${Math.min(8, ts.length)}x${Math.ceil(ts.length / 8)}:padding=6`, '-frames:v', '1', '-q:v', '3', out]); console.log(`${ts.length} stills at ${ts.join(', ')} s -> ${out}` + (bad ? '' : '\nlayout check: nothing cut off, too low or too small'));
  }); rmSync(dir, { recursive: true, force: true });
}
async function render() {
  const f = pos[0], out = resolve(opt.out || 'new_video.mp4'), fps = +(opt.fps || 30), dir = mkdtempSync(join(tmpdir(), 'twin-r-')), t0 = Date.now(); mkdirSync(dirname(out), { recursive: true });
  await stage(f, async page => {
    const p = [], n0 = Math.max(1, +(opt.pages || 2)); for (let i = 0; i < n0; i++) p.push(await page()); const n = Math.round(await p[0].js('window.DURATION') * fps), size = []; let k = 0;
    await Promise.all(p.map(async x => { while (k < n) { const i = k++; const b = await x.shot(i / fps, 95); size[i] = b.length; writeFileSync(join(dir, `${String(i).padStart(5, '0')}.jpg`), b); } }));
    const mid = [...size].sort((a, b) => a - b)[n >> 1], odd = size.map((b, i) => b < mid * .3 ? (i / fps).toFixed(2) : 0).filter(Boolean); if (odd.length) console.log(`LOOK: nearly empty picture at ${odd.join(', ')} s. Fine if it is a planned flash. If not, render again with --pages 1.`);
    ff(['-framerate', String(fps), '-i', join(dir, '%05d.jpg'), '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-vf', 'scale=out_range=tv', '-movflags', '+faststart', out]); console.log(`${n} frames in ${Math.round((Date.now() - t0) / 1000)} s -> ${out}`);
  }); rmSync(dir, { recursive: true, force: true });
}
const run = { check: () => { if (!check()) die('install what is missing first'); }, study, snap, render }[cmd];
if (!run) { console.log('twin.mjs check | study video.mp4 --out study [--from 0 --seconds 60] | snap new.html --out snap.jpg [--at 0,1,2 --size 800] | render new.html --out new.mp4 [--fps 24 --pages 2]'); process.exit(cmd ? 1 : 0); }
try { await run(); } catch (e) { die(e.message); }
