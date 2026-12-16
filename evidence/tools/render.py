#!/usr/bin/env python3
"""Render issue sources: replace @@FILE <repo> <tag> <path> [lang]@@ with the file content at that git tag."""
import re, subprocess, sys, pathlib
REPOS = {"web": "/home/claude/ref/shop-web", "api": "/home/claude/ref/shop-api"}
LANG = {".ts": "ts", ".tsx": "tsx", ".mjs": "js", ".js": "js", ".json": "json", ".jsonc": "jsonc",
        ".css": "css", ".sql": "sql", ".yml": "yaml", ".md": "md"}
pat = re.compile(r"@@FILE (\w+) (\S+) (\S+)(?: (\w+))?@@")

def show(repo, tag, path):
    out = subprocess.run(["git", "-C", REPOS[repo], "show", f"{tag}:{path}"], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"missing {repo} {tag}:{path}: {out.stderr}")
    return out.stdout.rstrip("\n")

def repl(m):
    repo, tag, path, lang = m.groups()
    if not lang:
        name = pathlib.Path(path).name
        lang = "bash" if name.startswith(".dev.vars") or name.startswith(".env") else LANG.get(pathlib.Path(path).suffix, "")
    prefix = "web/" if repo == "web" else "api/"
    content = show(repo, tag, path)
    if "..." in content and lang in ("ts", "tsx") and "...state" not in content and "...i" not in content:
        pass
    return f"📄 **`{prefix}{path}`**\n\n```{lang}\n{content}\n```"

spat = re.compile(r"@@SCRIPTS (\w+) (\S+)@@")
def srepl(m):
    import json
    repo, tag = m.groups()
    scripts = json.loads(show(repo, tag, "package.json"))["scripts"]
    prefix = "web/" if repo == "web" else "api/"
    return f"📄 **`{prefix}package.json`**: phần `\"scripts\"` (chỉ thay khối này, giữ nguyên các phần khác)\n\n```json\n\"scripts\": " + json.dumps(scripts, indent=2, ensure_ascii=False).replace("\n", "\n") + "\n```"

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for f in sorted(src.glob("*.md")):
    text = spat.sub(srepl, pat.sub(repl, f.read_text()))
    (dst / f.name).write_text(text)
    print(f"{f.name}: {len(text)} chars" + ("  ⚠️ >60000" if len(text) > 60000 else ""))
