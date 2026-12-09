"""Tests for check_skill_links.py, run through its command-line interface.

Run with: python3 -m unittest discover scripts
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("check_skill_links.py")


def run_checker(skills_dir=None, cwd=None):
    args = [sys.executable, str(SCRIPT)]
    if skills_dir is not None:
        args.append(str(skills_dir))
    return subprocess.run(args, capture_output=True, text=True, cwd=cwd)


class CheckSkillLinksTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.skills = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, relative_path, text):
        path = self.skills / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def test_broken_link_fails_and_names_file_and_link(self):
        self.write("demo/SKILL.md", "See [rules](references/missing.md).\n")

        result = run_checker(self.skills)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("demo/SKILL.md", result.stdout)
        self.assertIn("references/missing.md", result.stdout)

    def test_link_to_existing_file_passes_even_with_a_fragment(self):
        self.write("demo/references/rules.md", "# Rules\n")
        self.write(
            "demo/SKILL.md",
            "See [rules](references/rules.md) and [one](references/rules.md#rules).\n",
        )

        result = run_checker(self.skills)

        self.assertEqual(result.returncode, 0, result.stdout)

    def test_links_that_are_not_relative_files_are_not_checked(self):
        self.write(
            "demo/SKILL.md",
            "[site](https://example.com/x.md) [mail](mailto:a@example.com) "
            "[here](#section)\n",
        )

        result = run_checker(self.skills)

        self.assertEqual(result.returncode, 0, result.stdout)

    def test_broken_reference_style_link_fails(self):
        self.write("demo/SKILL.md", "See [rules][r].\n\n[r]: references/missing.md\n")

        result = run_checker(self.skills)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("references/missing.md", result.stdout)

    def test_without_an_argument_checks_the_repo_skills_and_they_pass(self):
        result = run_checker(cwd=self.skills)

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertRegex(result.stdout, r"Checked [1-9]\d* files")

    def test_link_syntax_inside_code_is_not_checked(self):
        self.write(
            "demo/SKILL.md",
            "Write `[rules](references/missing.md)` like this:\n\n"
            "```markdown\n[rules](references/missing.md)\n```\n",
        )

        result = run_checker(self.skills)

        self.assertEqual(result.returncode, 0, result.stdout)

    def test_angle_bracket_and_percent_encoded_links_to_existing_files_pass(self):
        self.write("demo/references/my file.md", "# Mine\n")
        self.write(
            "demo/SKILL.md",
            "[a](<references/my file.md>) [b](references/my%20file.md) "
            "[c](references/my%20file.md?plain=1)\n\n[d]: <references/my file.md>\n",
        )

        result = run_checker(self.skills)

        self.assertEqual(result.returncode, 0, result.stdout)

    def test_link_to_a_directory_fails(self):
        self.write("demo/references/rules.md", "# Rules\n")
        self.write("demo/SKILL.md", "See [references](references/).\n")

        result = run_checker(self.skills)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("references/", result.stdout)

    def test_link_to_a_file_outside_the_skills_folder_fails(self):
        (self.skills / "README.md").write_text("# Outside\n")
        self.write("skills/demo/SKILL.md", "See [readme](../../README.md).\n")

        result = run_checker(self.skills / "skills")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("../../README.md", result.stdout)


if __name__ == "__main__":
    unittest.main()
