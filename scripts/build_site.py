"""Build the web page in dist/site from the templates. Standard library only."""
import json
import re
import shutil
from pathlib import Path

import validate

SITE = validate.ROOT / "site"


def read(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    _, head, body = text.split("---\n", 2)
    meta = dict((part.strip() for part in line.split(":", 1)) for line in head.splitlines() if ":" in line)
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    section = {n.strip(): c.strip() for n, c in zip(parts[1::2], parts[2::2])}
    prompt = re.fullmatch(r"```text\n(.*?)\n```", section["Prompt"], re.S).group(1)
    variables = re.findall(r"^- `\[([A-Z][A-Z0-9_]*)\]`: (.+)$", section["Variables"], re.M)
    return {"id": meta["id"], "title": meta["title"], "category": meta["category"], "use": meta["use_when"],
            "vars": variables, "prompt": prompt, "weak": section["Known weak spot"]}


def build(out=validate.ROOT / "dist" / "site"):
    templates = [read(p) for p in sorted(validate.TEMPLATES.glob("*.md"))]
    templates.sort(key=lambda t: t["id"] != "meeting-notes-to-actions")
    examples = json.loads((SITE / "examples.json").read_text(encoding="utf-8"))
    data = json.dumps({"templates": templates, "examples": examples}, ensure_ascii=False).replace("<", "\\u003c")
    out.mkdir(parents=True, exist_ok=True)
    page = (SITE / "index.html").read_text(encoding="utf-8").replace("/*DATA*/", data)
    (out / "index.html").write_text(page, encoding="utf-8")
    if (SITE / "preview.png").exists():
        shutil.copyfile(SITE / "preview.png", out / "preview.png")
    return out


if __name__ == "__main__":
    print(f"Built {build()}")
