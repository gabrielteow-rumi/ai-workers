"""Render docs/<industry>/<job>/index.html from a worker's page.json (same design as the AI Accountant page)."""
import html, json

E = html.escape
TOOLS = [("claude", "Claude"), ("chatgpt", "ChatGPT"), ("codex", "Codex"), ("grok", "Grok"), ("prompt", "Any AI chat")]


def render(p, name, industry_slug):
    inputs, ask, t = E(p["inputs"]), E(p["ask"]), E(p["title"])
    panes = {
     "claude": f"""<li><b>Easiest:</b> in claude.ai, create a <b>Project</b> called "{t}". Copy the text below and paste it into the Project's instructions.</li>
   <li><b>Or as a Skill:</b> <a href="{name}-claude-skill.zip">download the skill zip</a>, then upload it in Claude's settings under Skills. In Claude Code, unzip it into <code>.claude/skills/</code>.</li>
   <li>Start a chat in the Project, attach {inputs}, and say "{ask}".</li>""",
     "chatgpt": f"""<li>Go to <b>GPTs → Create → Configure</b>. Name it "{t}".</li>
   <li>Copy the text below and paste it into <b>Instructions</b>. Save.</li>
   <li>Open your new GPT, attach {inputs}, and say "{ask}".</li></ol>
   <p class="note">Making a custom GPT needs a paid ChatGPT plan. On the free plan, use the "Any AI chat" tab instead.</p><ol style="display:none">""",
     "codex": f"""<li>Put {inputs} in one folder.</li>
   <li>Copy the text below into a file called <code>AGENTS.md</code> in that folder.</li>
   <li>Open Codex in the folder and say "{ask}".</li>""",
     "grok": f"""<li>In Grok, create a new <b>Project</b> called "{t}".</li>
   <li>Copy the text below and paste it into the Project's instructions.</li>
   <li>Upload {inputs}, and say "{ask}".</li>""",
     "prompt": f"""<li>Open a new chat in any AI tool.</li>
   <li>Copy the text below and send it as your first message.</li>
   <li>When it replies "Ready", send {inputs}.</li>""",
    }
    tabs = "".join(f'<button role="tab" data-t="{k}" aria-selected="{str(i == 0).lower()}">{v}</button>' for i, (k, v) in enumerate(TOOLS))
    pane_html = "".join(f'<div class="pane{" on" if i == 0 else ""}" data-p="{k}"><h3>{v}</h3><ol>{panes[k]}</ol></div>' for i, (k, v) in enumerate(TOOLS))
    steps = "".join(f'<div class="card"><h3>{E(a)}</h3><p class="note" style="margin:0">{E(b)}</p></div>' for a, b in p["steps"])
    catches = "".join(f'<div class="card"><span class="tag {c["tone"]}">{E(c["tag"])}</span><p style="margin:10px 0 0">{E(c["text"])}</p></div>' for c in p["catches"])
    colour = {"g": "var(--green)", "r": "var(--red)", "": "var(--ink)"}
    stats = "".join(f'<div><div class="money" style="color:{colour.get(c, "var(--ink)")}">{E(n)}</div><span class="note">{E(l)}</span></div>' for n, l, c in p["stats"])
    head = "".join(f"<th>{E(h)}</th>" for h in p["table_head"])
    rows = "".join("<tr>" + "".join(f"<td>{E(str(c))}</td>" for c in r) + "</tr>" for r in p["table_rows"])
    auto = "".join(f'<div class="card"><h3>{E(a)}</h3><p class="note" style="margin:0">{E(b)}</p></div>' for a, b in p["autopilot"])
    plain_h1 = html.unescape(p["h1_html"].replace('<span class="k">', "").replace("</span>", ""))
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Free {t}: {E(plain_h1)}</title>
<meta name="description" content="{E(p['lead'])}">
<meta property="og:title" content="Free {t}"><meta property="og:image" content="../../assets/rumi-logo.png">
<link rel="icon" href="../../assets/rumi-mark.png"><link rel="stylesheet" href="../../assets/site.css"></head><body>
<div class="wrap">
<nav><a href="../../"><img src="../../assets/rumi-logo.png" alt="RUMI"></a><span class="sp"></span><a class="gh" href="https://github.com/gabrielteow-rumi/ai-workers">★ Star on GitHub</a></nav>
<header>
 <span class="eyebrow">Free AI worker · <a href="../../#{industry_slug}" style="color:inherit">{E(p['industry_name'])}</a></span>
 <h1>{p['h1_html']}</h1>
 <p class="lead">{E(p['lead'])}</p>
 <div class="row"><a class="btn" href="#get">Get the worker →</a><a class="btn ghost" href="#test">Try it on the sample pack</a></div>
</header>
<section><h2>Here's how it works</h2><div class="steps" style="margin-top:22px">{steps}</div></section>
<section><h2>{E(p['catches_title'])}</h2><div class="grid" style="margin-top:18px">{catches}</div></section>
<section id="get"><h2>Get the worker</h2><p class="lead">Pick the AI you already use.</p>
 <div class="tabs" role="tablist">{tabs}</div>
 <div class="card">{pane_html}<div class="copy"><pre id="code">Loading…</pre><button class="btn" id="copybtn">Copy</button></div></div>
</section>
<section id="test"><h2>Test it before you trust it</h2><p class="lead">{E(p['sample_desc'])}</p>
 <div class="row"><a class="btn" href="{name}-sample-pack.zip">Download the sample pack</a></div>
 <div class="card"><p class="eyebrow" style="margin:0 0 12px">What your AI should hand back</p>
  <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:18px">{stats}</div>
  <table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>
  <p class="note" style="margin:14px 0 0">Sample data only, made up for practice. Before you upload real company data to any AI tool, check your company's data rules.</p></div>
</section>
<section><h2>Want it to run by itself?</h2><p class="lead">With this guide, <b>you</b> still collect the files and press go every time. A worker that runs every day with no one managing it also needs:</p>
 <div class="grid" style="margin:18px 0">{auto}</div>
 <div class="row"><a class="btn" href="https://www.rumigroup.co">Let RUMI run it for you →</a><a class="btn ghost" href="https://github.com/gabrielteow-rumi/ai-workers/blob/main/docs/autopilot.md">The full list</a></div>
</section>
<footer><img src="../../assets/rumi-mark.png" alt=""><span>Made by <a href="https://www.rumigroup.co">RUMI</a>. Free and MIT licensed. <a href="https://github.com/gabrielteow-rumi/ai-workers">If it helped, a ⭐ on GitHub helps others find it.</a></span></footer>
</div>
<script src="data.js"></script>
<script>
const F=window.WORKER.formats; const code=document.getElementById("code"), btn=document.getElementById("copybtn");
function show(t){{document.querySelectorAll(".tabs button").forEach(b=>b.setAttribute("aria-selected",b.dataset.t===t));document.querySelectorAll(".pane").forEach(p=>p.classList.toggle("on",p.dataset.p===t));code.textContent=F[t==="claude"?"chatgpt":t];btn.textContent="Copy";}}
document.querySelectorAll(".tabs button").forEach(b=>b.onclick=()=>show(b.dataset.t));
btn.onclick=async()=>{{try{{await navigator.clipboard.writeText(code.textContent)}}catch(e){{const r=document.createRange();r.selectNodeContents(code);getSelection().removeAllRanges();getSelection().addRange(r);document.execCommand("copy")}}btn.textContent="Copied ✓";}};
show("claude");
</script></body></html>
"""
