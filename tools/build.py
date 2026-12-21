"""Build every worker into 5 ready-to-paste formats and refresh the landing page data.

One source file per worker (workers/<industry>/<job>/worker.md) becomes:
  formats/claude/<name>/SKILL.md   Claude (Claude.ai Skills, Claude Code)
  formats/codex/AGENTS.md          OpenAI Codex
  formats/chatgpt/instructions.md  ChatGPT custom GPT "Instructions" box
  formats/grok/instructions.md     Grok project instructions
  formats/any-chat/prompt.md       paste as the first message in any AI chat

Run:  python tools/build.py
"""
import json, re, shutil, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GPT_LIMIT = 8000  # ChatGPT custom GPT instructions box


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
    return meta, m.group(2).strip() + "\n"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return text


def build(worker_dir):
    meta, body = parse(worker_dir / "worker.md")
    name, out = meta["name"], worker_dir / "formats"
    if out.exists():
        shutil.rmtree(out)
    f = {}
    f["claude"] = write(out / "claude" / name / "SKILL.md",
                        f"---\nname: {name}\ndescription: {meta['description']}\n---\n\n{body}")
    f["codex"] = write(out / "codex" / "AGENTS.md",
                       f"# AGENTS.md: {meta['title']}\n\nWhen I ask you to check claims, follow these instructions.\n\n{body}")
    f["chatgpt"] = write(out / "chatgpt" / "instructions.md", body)
    f["grok"] = write(out / "grok" / "instructions.md", body)
    f["prompt"] = write(out / "any-chat" / "prompt.md",
                        f"For the rest of this chat, act as the worker below. Reply \"Ready\" and wait for my files.\n\n{body}")
    if len(f["chatgpt"]) > GPT_LIMIT:
        raise SystemExit(f"{name}: ChatGPT instructions are {len(f['chatgpt'])} chars, limit {GPT_LIMIT}")

    # landing page data + downloads
    industry, slug = worker_dir.parent.name, worker_dir.name
    site = ROOT / "docs" / industry / slug
    site.mkdir(parents=True, exist_ok=True)
    write(site / "data.js", "window.WORKER = " + json.dumps({"meta": meta, "formats": f}, ensure_ascii=False, indent=1) + ";\n")
    with zipfile.ZipFile(site / f"{name}-sample-pack.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((worker_dir / "samples").rglob("*")):
            if p.is_file():
                z.write(p, Path("sample-pack") / p.relative_to(worker_dir / "samples"))
    with zipfile.ZipFile(site / f"{name}-claude-skill.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(out / "claude" / name / "SKILL.md", Path(name) / "SKILL.md")
    if (worker_dir / "page.json").exists():
        sys.path.insert(0, str(ROOT / "tools"))
        import page
        write(site / "index.html", page.render(json.loads((worker_dir / "page.json").read_text(encoding="utf-8")), name, industry))
    print(f"built {industry}/{slug}: claude, codex, chatgpt ({len(f['chatgpt'])} chars), grok, any-chat")
    return meta


SITE = "https://gabrielteow-rumi.github.io/ai-workers"


def catalog():
    """Industry folders, README table and website list, all from tools/catalog.json."""
    cat = json.loads((ROOT / "tools" / "catalog.json").read_text(encoding="utf-8"))
    for ind in cat:
        for j in ind["jobs"]:
            j["ready"] = (ROOT / "workers" / ind["slug"] / j["slug"] / "worker.md").exists()
        lines = [f"# {ind['name']}\n", f"{ind['blurb']}\n", "| Worker | The problem it solves | Status |", "|---|---|---|"]
        for j in ind["jobs"]:
            link = f"[{j['title']}]({j['slug']}/)" if j["ready"] else j["title"]
            status = f"✅ [Guide]({SITE}/{ind['slug']}/{j['slug']}/)" if j["ready"] else "Coming soon"
            lines.append(f"| {link} | \"{j['hook']}\" | {status} |")
        lines.append("\nEach worker folder has the worker, 5 ready-to-paste formats and practice files. [How to use one](../../README.md#how-to-use-one).")
        write(ROOT / "workers" / ind["slug"] / "README.md", "\n".join(lines) + "\n")
    rows = ["| Industry | Workers | Ready |", "|---|---|---|"]
    for ind in cat:
        ready = sum(j["ready"] for j in ind["jobs"])
        names = ", ".join(j["title"] for j in ind["jobs"])
        rows.append(f"| **[{ind['name']}](workers/{ind['slug']}/)** | {names} | {ready} of {len(ind['jobs'])} |")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = re.sub(r"<!-- catalog -->.*<!-- /catalog -->", "<!-- catalog -->\n" + "\n".join(rows) + "\n<!-- /catalog -->", text, flags=re.S)
    write(readme, text)
    write(ROOT / "docs" / "workers.js", "window.CATALOG = " + json.dumps(cat, ensure_ascii=False, indent=1) + ";\n")
    print(f"catalog: {len(cat)} industries, {sum(len(i['jobs']) for i in cat)} workers, {sum(j['ready'] for i in cat for j in i['jobs'])} ready")


if __name__ == "__main__":
    for p in sorted((ROOT / "workers").glob("*/*/worker.md")):
        build(p.parent)
    catalog()
