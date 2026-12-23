"""Check every prompt template. Standard library only.

Usage: python scripts/validate.py [folder]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "skills" / "prompt-architect" / "templates"
FIELDS = ("id", "title", "category", "language", "use_when", "author", "tested_on")
CATEGORIES = {
    "business-analysis", "coding", "customer-support", "data", "education",
    "marketing", "operations", "project-management", "research", "sales", "writing",
}
SECTIONS = ("Variables", "Prompt", "Known weak spot")
VARIABLE = re.compile(r"\[([A-Z][A-Z0-9_]*)\]")


def check(path):
    """Return a list of problems found in one template file."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return ["must start with a header between two '---' lines"]
    head, body = match.groups()
    meta = {}
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip()

    errors = [f"header field '{f}' is missing or empty" for f in FIELDS if not meta.get(f)]
    if meta.get("id") and meta["id"] != path.stem:
        errors.append(f"id '{meta['id']}' must match the file name '{path.stem}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", path.stem):
        errors.append("file name must be lowercase words joined by hyphens")
    if meta.get("category") and meta["category"] not in CATEGORIES:
        errors.append(f"category must be one of: {', '.join(sorted(CATEGORIES))}")
    if meta.get("language") and not re.fullmatch(r"[a-z]{2,3}(-[A-Za-z0-9]+)*", meta["language"]):
        errors.append("language must be a code such as en, hi or pa")

    parts = re.split(r"^## (.+)$", body, flags=re.M)
    sections = {n.strip(): c.strip() for n, c in zip(parts[1::2], parts[2::2])}
    errors += [f"section '## {s}' is missing or empty" for s in SECTIONS if not sections.get(s)]

    prompt = re.fullmatch(r"```text\n(.*?)\n```", sections.get("Prompt", ""), re.S)
    if sections.get("Prompt") and not prompt:
        errors.append("the Prompt section must be exactly one ```text code block")
    if prompt:
        used = set(VARIABLE.findall(prompt.group(1)))
        listed = set(VARIABLE.findall(sections.get("Variables", "")))
        errors += [f"[{v}] is used in the prompt but not listed" for v in sorted(used - listed)]
        errors += [f"[{v}] is listed but never used" for v in sorted(listed - used)]
    return errors


def main(argv):
    folder = Path(argv[1]) if len(argv) > 1 else TEMPLATES
    files = sorted(folder.glob("*.md"))
    if not files:
        print(f"No templates found in {folder}")
        return 1
    bad = 0
    for path in files:
        errors = check(path)
        bad += bool(errors)
        print(f"{'FAIL' if errors else 'ok  '} {path.name}")
        for error in errors:
            print(f"       - {error}")
    print(f"\n{len(files)} checked, {bad} with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
