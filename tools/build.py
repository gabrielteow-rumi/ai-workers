"""Build every worker into 5 ready-to-paste formats and refresh the landing page data.

One source file per worker (workers/<group>/<role>/worker.md) becomes:
  formats/claude/<name>/SKILL.md   Claude (Claude.ai Skills, Claude Code)
  formats/codex/AGENTS.md          OpenAI Codex
  formats/chatgpt/instructions.md  ChatGPT custom GPT "Instructions" box
  formats/grok/instructions.md     Grok project instructions
  formats/any-chat/prompt.md       paste as the first message in any AI chat

Run:  python tools/build.py
"""
import json, re, shutil, zipfile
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
    slug = worker_dir.name
    site = ROOT / "docs" / slug
    site.mkdir(parents=True, exist_ok=True)
    write(site / "data.js", "window.WORKER = " + json.dumps({"meta": meta, "formats": f}, ensure_ascii=False, indent=1) + ";\n")
    with zipfile.ZipFile(site / f"{name}-sample-pack.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((worker_dir / "samples").rglob("*")):
            if p.is_file():
                z.write(p, Path("sample-pack") / p.relative_to(worker_dir / "samples"))
    with zipfile.ZipFile(site / f"{name}-claude-skill.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(out / "claude" / name / "SKILL.md", Path(name) / "SKILL.md")
    print(f"built {meta['group']}/{slug}: claude, codex, chatgpt ({len(f['chatgpt'])} chars), grok, any-chat")
    return meta


if __name__ == "__main__":
    workers = [build(p.parent) for p in sorted((ROOT / "workers").glob("*/*/worker.md"))]
    write(ROOT / "docs" / "workers.js", "window.WORKERS = " + json.dumps(workers, ensure_ascii=False, indent=1) + ";\n")
