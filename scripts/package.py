"""Build dist/prompt-architect.skill, a zip of the skill folder."""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "prompt-architect"


def build(out=ROOT / "dist" / "prompt-architect.skill"):
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(SKILL.rglob("*.md")):
            archive.write(path, path.relative_to(SKILL.parent).as_posix())
    return out


if __name__ == "__main__":
    print(f"Built {build()}")
