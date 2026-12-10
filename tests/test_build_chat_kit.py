import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import build_chat_kit  # noqa: E402

CHAT_DIR = REPO_ROOT / "chat"
INSTRUCTION_LIMIT = 8000  # ChatGPT custom-GPT instructions cap


class ChatKitUpToDate(unittest.TestCase):
    def test_generated_knowledge_matches_sources(self):
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "tools" / "build_chat_kit.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_instructions_fit_chat_limits(self):
        for name in ("instructions.en.md", "instructions.pt.md"):
            text = (CHAT_DIR / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                self.assertLess(len(text), INSTRUCTION_LIMIT)

    def test_bundled_sources_exist(self):
        for _, sources in build_chat_kit.BUNDLES.values():
            for src in sources:
                with self.subTest(src=src):
                    self.assertTrue((build_chat_kit.SKILL_DIR / src).is_file())

    def test_agent_only_headings_still_exist(self):
        # A renamed heading would silently leak an agent-only section into the kit.
        for src, headings in build_chat_kit.AGENT_ONLY_HEADINGS.items():
            text = (build_chat_kit.SKILL_DIR / src).read_text(encoding="utf-8")
            titles = [
                line.lstrip("#").strip().lower()
                for line in text.splitlines()
                if line.startswith("#")
            ]
            for heading in headings:
                with self.subTest(src=src, heading=heading):
                    self.assertTrue(any(t.startswith(heading.lower()) for t in titles))


class FilterMarkdown(unittest.TestCase):
    def test_drops_section_and_its_children(self):
        text = "# A\nkeep\n## Drop me\ngone\n### Child\ngone too\n## Next\nkept\n"
        out = build_chat_kit.filter_markdown(text, ["Drop me"])
        self.assertNotIn("gone", out)
        self.assertIn("### Next", out)  # headings are demoted one level
        self.assertIn("kept", out)

    def test_drops_agent_fences_keeps_plain_fences(self):
        text = "# A\n```bash\nrm -rf x\n```\n```\n| a | b |\n```\n"
        out = build_chat_kit.filter_markdown(text, [])
        self.assertNotIn("rm -rf", out)
        self.assertIn("| a | b |", out)

    def test_heading_inside_fence_is_not_a_section(self):
        text = "# A\n```\n## Not a heading\n```\nafter\n"
        out = build_chat_kit.filter_markdown(text, ["Not a heading"])
        self.assertIn("## Not a heading", out)
        self.assertIn("after", out)


if __name__ == "__main__":
    unittest.main()
