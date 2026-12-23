import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_site
import package
import validate

GOOD = (validate.TEMPLATES / "code-change-request.md").read_text(encoding="utf-8")


class TemplateChecks(unittest.TestCase):
    def errors(self, text, name="code-change-request.md"):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / name
            path.write_text(text, encoding="utf-8")
            return " | ".join(validate.check(path))

    def test_all_shipped_templates_pass(self):
        for path in validate.TEMPLATES.glob("*.md"):
            self.assertEqual(validate.check(path), [], path.name)

    def test_unlisted_variable(self):
        self.assertIn("[SURPRISE] is used", self.errors(GOOD.replace("<task>", "<task>[SURPRISE]")))

    def test_unused_variable(self):
        self.assertIn("[EXTRA] is listed", self.errors(GOOD.replace("## Prompt", "- `[EXTRA]`: x\n\n## Prompt")))

    def test_id_must_match_file(self):
        self.assertIn("must match the file name", self.errors(GOOD, "other-name.md"))

    def test_unknown_category(self):
        self.assertIn("category must be", self.errors(GOOD.replace("category: coding", "category: misc")))

    def test_missing_header(self):
        self.assertIn("must start with", self.errors("hello"))


class Package(unittest.TestCase):
    def test_contains_skill_and_templates(self):
        with tempfile.TemporaryDirectory() as folder:
            with zipfile.ZipFile(package.build(Path(folder) / "x.skill")) as archive:
                names = archive.namelist()
        self.assertIn("prompt-architect/SKILL.md", names)
        self.assertIn("prompt-architect/templates/code-change-request.md", names)


class Site(unittest.TestCase):
    def test_every_template_reaches_the_page_with_its_variables(self):
        examples = json.loads((build_site.SITE / "examples.json").read_text(encoding="utf-8"))
        ids = set()
        for path in validate.TEMPLATES.glob("*.md"):
            item = build_site.read(path)
            ids.add(item["id"])
            names = {name for name, _ in item["vars"]}
            self.assertEqual(names, set(validate.VARIABLE.findall(item["prompt"])), path.name)
            if item["id"] in examples:
                self.assertEqual(names, set(examples[item["id"]]), path.name)
        self.assertLessEqual(set(examples), ids)


if __name__ == "__main__":
    unittest.main()
