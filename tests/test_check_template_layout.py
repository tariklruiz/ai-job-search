import io
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from tools.check_template_layout import layout_part, main

REPO = Path(__file__).resolve().parent.parent
EXAMPLE = REPO / "templates" / "cv" / "single-column-ats" / "template.tex"

TEMPLATE = "\\documentclass{article}\n\\newcommand{\\cvname}[1]{#1}\n\\begin{document}\n%% CONTENT\n\\cvname{[YOUR_NAME]}\n\\end{document}\n"


class CheckTemplateLayout(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)
        self.template = self.dir / "template.tex"
        self.template.write_text(TEMPLATE, encoding="utf-8")

    def run_check(self, tailored_text: str) -> int:
        tailored = self.dir / "tailored.tex"
        tailored.write_text(tailored_text, encoding="utf-8", newline="")  # keep the exact line endings
        with redirect_stdout(io.StringIO()):
            return main([str(self.template), str(tailored)])

    def test_content_only_change_passes(self):
        self.assertEqual(self.run_check(TEMPLATE.replace("[YOUR_NAME]", "Jane Doe")), 0)

    def test_layout_change_fails(self):
        changed = TEMPLATE.replace("{#1}", "{\\textbf{#1}}").replace("[YOUR_NAME]", "Jane Doe")
        self.assertEqual(self.run_check(changed), 1)

    def test_removed_banner_fails(self):
        self.assertEqual(self.run_check(TEMPLATE.replace("%% CONTENT\n", "")), 1)

    def test_line_endings_and_trailing_spaces_are_ignored(self):
        self.assertEqual(self.run_check(TEMPLATE.replace("\n", "  \r\n")), 0)

    def test_template_without_banner_is_skipped(self):
        self.template.write_text(TEMPLATE.replace("%% CONTENT\n", ""), encoding="utf-8")
        self.assertEqual(self.run_check(TEMPLATE), 2)

    def test_typst_banner_is_recognised(self):
        self.assertEqual(layout_part("#set page()\n// CONTENT\n= Name\n"), ["#set page()"])

    def test_shipped_example_template_has_the_split(self):
        part = layout_part(EXAMPLE.read_text(encoding="utf-8"))
        self.assertIsNotNone(part, "the example template must carry a CONTENT banner")
        self.assertTrue(any("\\documentclass" in l for l in part))
        self.assertTrue(any("\\begin{document}" in l for l in part))


class ExampleTemplateIsProfileAgnostic(unittest.TestCase):
    def test_no_personal_data_in_the_shipped_template(self):
        text = EXAMPLE.read_text(encoding="utf-8")
        self.assertIn("[YOUR_NAME]", text)
        self.assertNotRegex(text, r"[\w.+-]+@[\w-]+\.[\w.]+")  # no literal email address
        self.assertNotRegex(text, r"\+\d{6,}")  # no literal phone number

    def test_dates_are_ascii_ranges(self):
        self.assertNotIn("\u2013", EXAMPLE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()


class LayoutWorkflowWiring(unittest.TestCase):
    """/setup must not swap the candidate's CV design silently; /apply must guard it."""

    SETUP = (REPO / ".claude" / "commands" / "setup.md").read_text(encoding="utf-8")
    APPLY = (REPO / ".claude" / "commands" / "apply.md").read_text(encoding="utf-8")

    def step_2b(self) -> str:
        start = self.SETUP.index("## Step 2b")
        return self.SETUP[start : self.SETUP.index("\n## ", start + 1)]

    def test_setup_keeps_the_original_before_generating(self):
        step = self.step_2b()
        self.assertIn("documents/cv/", step)
        self.assertIn("before generating anything", step)

    def test_setup_names_the_layout_and_offers_the_choice(self):
        step = self.step_2b()
        self.assertIn("ask once", step.lower())
        self.assertIn("Keep your layout", step)
        self.assertIn("/add-template", step)

    def test_both_cv_paths_run_the_layout_step(self):
        path_a = self.SETUP[self.SETUP.index("## Path A") : self.SETUP.index("## Path B")]
        path_b = self.SETUP[self.SETUP.index("## Path B") : self.SETUP.index("## Path C")]
        self.assertIn("Step 2b", path_a)
        self.assertIn("Step 2b", path_b)

    def test_apply_checks_the_layout_part(self):
        self.assertIn("tools/check_template_layout.py", self.APPLY)
