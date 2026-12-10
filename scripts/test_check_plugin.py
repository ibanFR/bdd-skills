"""Tests for check_plugin.py, run through its command-line interface.

A fake `claude` stands in for the real CLI: it prints the report the test gives
for each path it validates. Run with: python3 -m unittest discover scripts
"""

import json
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("check_plugin.py")

FAKE_CLAUDE = textwrap.dedent(
    """\
    #!{python}
    import json, os, sys
    from pathlib import Path
    args = sys.argv[1:]
    target = Path(args[2])
    skills_dir = target / "skills"
    seen = sorted(p.name for p in skills_dir.iterdir()) if not (target / ".claude-plugin").exists() else None
    with open(os.environ["FAKE_CLAUDE_LOG"], "a") as log:
        log.write(json.dumps({{"args": args, "skills": seen}}) + "\\n")
    reports = json.loads(Path(os.environ["FAKE_CLAUDE_REPORTS"]).read_text())
    kind = "marketplace" if (target / ".claude-plugin/marketplace.json").is_file() \\
        else "plugin" if (target / ".claude-plugin/plugin.json").is_file() \\
        else "components"
    report = reports.get(kind, {{}})
    print(json.dumps(report))
    sys.exit(0 if report.get("success", True) else 1)
    """
)


def ok_report(**overrides):
    report = {
        "success": True,
        "manifest": {"errors": [], "warnings": []},
        "contents": [],
        "provides": {"skills": ["bdd-skills:bdd-discovery"]},
        "directory": {"findings": []},
    }
    report.update(overrides)
    return report


class CheckPluginTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        tmp = Path(self._tmp.name)
        self.repo = tmp.resolve() / "repo"
        self.write(".claude-plugin/marketplace.json", "{}")
        self.write("skills/.claude-plugin/plugin.json", '{"skills": ["./bdd-discovery"]}')
        self.write("skills/bdd-discovery/SKILL.md", "---\nname: bdd-discovery\n---\n")
        self.fake = tmp / "claude"
        self.fake.write_text(FAKE_CLAUDE.format(python=sys.executable))
        self.fake.chmod(0o755)
        self.reports_file = tmp / "reports.json"
        self.log = tmp / "log"
        self.reports = {
            "marketplace": ok_report(provides=None),
            "plugin": ok_report(),
            "components": ok_report(manifest=None, provides=None),
        }

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, relative_path, text):
        path = self.repo / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def run_checker(self):
        self.reports_file.write_text(json.dumps(self.reports))
        env = dict(
            os.environ,
            CLAUDE=str(self.fake),
            FAKE_CLAUDE_REPORTS=str(self.reports_file),
            FAKE_CLAUDE_LOG=str(self.log),
        )
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.repo)],
            capture_output=True,
            text=True,
            env=env,
        )

    def calls(self):
        return [json.loads(line) for line in self.log.read_text().splitlines()]

    def validated_paths(self):
        return [Path(call["args"][2]) for call in self.calls()]

    def test_valid_plugin_and_marketplace_pass(self):
        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_validates_the_marketplace_and_the_plugin(self):
        self.run_checker()

        paths = self.validated_paths()
        self.assertIn(self.repo, paths)
        self.assertIn(self.repo / "skills", paths)

    def test_plugin_manifest_error_fails_and_is_printed(self):
        self.reports["plugin"] = ok_report(
            success=False,
            manifest={"errors": [{"path": "json", "message": "Invalid JSON syntax"}], "warnings": []},
        )

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Invalid JSON syntax", result.stdout)

    def test_marketplace_manifest_error_fails_and_is_printed(self):
        self.reports["marketplace"] = ok_report(
            success=False,
            provides=None,
            manifest={"errors": [{"path": "plugins", "message": "plugins is required"}], "warnings": []},
        )

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("plugins is required", result.stdout)

    def test_skill_frontmatter_error_fails_and_names_the_skill(self):
        self.reports["components"] = ok_report(
            success=False,
            manifest=None,
            provides=None,
            contents=[
                {
                    "file": "/elsewhere/skills/bdd-discovery/SKILL.md",
                    "errors": [{"path": "allowed-tools", "message": "allowed-tools must be a string"}],
                    "warnings": [],
                }
            ],
        )

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("allowed-tools must be a string", result.stdout)
        self.assertIn("bdd-discovery/SKILL.md", result.stdout)

    def test_skill_frontmatter_is_validated_in_the_default_skills_layout(self):
        self.write("skills/evals/case/prompt.md", "not a skill\n")

        self.run_checker()

        components = [call for call in self.calls() if call["skills"] is not None]
        self.assertEqual([call["skills"] for call in components], [["bdd-discovery"]])
        self.assertFalse(Path(components[0]["args"][2]).exists(), "the copy is removed")

    def test_skill_folders_listed_in_plugin_json_are_the_ones_validated(self):
        self.write("skills/.claude-plugin/plugin.json", '{"skills": ["./nested/listed"]}')
        self.write("skills/nested/listed/SKILL.md", "---\nname: listed\n---\n")

        self.run_checker()

        components = [call for call in self.calls() if call["skills"] is not None]
        self.assertEqual([call["skills"] for call in components], [["listed"]])

    def test_malformed_plugin_json_reports_the_cli_error_without_crashing(self):
        self.write("skills/.claude-plugin/plugin.json", '{"skills": ["./bdd-discovery"],')
        self.reports["plugin"] = ok_report(
            success=False,
            provides=None,
            manifest={"errors": [{"path": "json", "message": "Invalid JSON syntax"}], "warnings": []},
        )

        result = self.run_checker()

        self.assertEqual(result.returncode, 1)
        self.assertNotIn("Traceback", result.stderr)
        self.assertIn("Invalid JSON syntax", result.stdout)

    def test_skill_folders_with_the_same_name_are_all_validated(self):
        self.write("skills/.claude-plugin/plugin.json", '{"skills": ["./a/review", "./b/review"]}')
        self.write("skills/a/review/SKILL.md", "---\nname: review\n---\n")
        self.write("skills/b/review/SKILL.md", "---\nname: review\n---\n")

        result = self.run_checker()

        self.assertNotIn("Traceback", result.stderr)
        components = [call for call in self.calls() if call["skills"] is not None]
        self.assertEqual(sum(len(call["skills"]) for call in components), 2)

    def test_directory_findings_other_than_notes_are_reported(self):
        self.reports["plugin"] = ok_report(
            directory={
                "findings": [
                    {"severity": "error", "file": "README.md", "message": "README missing"},
                    {"severity": "note", "file": "x", "message": "just a note"},
                ]
            },
        )

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("README missing", result.stdout)
        self.assertNotIn("just a note", result.stdout)

    def test_missing_required_skill_fails_and_names_it(self):
        self.reports["plugin"] = ok_report(provides={"skills": ["bdd-skills:other"]})

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("bdd-skills:bdd-discovery", result.stdout)

    def test_warnings_are_printed_but_do_not_fail(self):
        self.reports["plugin"] = ok_report(
            manifest={"errors": [], "warnings": [{"path": "author", "message": "author is recommended"}]},
            directory={
                "findings": [
                    {"severity": "warning", "code": "ICON_MISSING", "file": ".claude-plugin/plugin.json", "message": "No icon found"}
                ]
            },
        )
        self.reports["components"] = ok_report(
            manifest=None,
            provides=None,
            contents=[{"file": "/x/skills/bdd-discovery/SKILL.md", "errors": [], "warnings": [{"path": "frontmatter", "message": "No frontmatter block found"}]}],
        )

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("author is recommended", result.stdout)
        self.assertIn("No icon found", result.stdout)
        self.assertIn("No frontmatter block found", result.stdout)

    def test_failing_cli_without_a_report_fails(self):
        self.fake.write_text(f"#!{sys.executable}\nimport sys\nprint('boom', file=sys.stderr)\nsys.exit(2)\n")

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("boom", result.stdout + result.stderr)

    def test_missing_cli_fails_with_a_clear_message(self):
        self.fake.unlink()

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not found", result.stdout)


if __name__ == "__main__":
    unittest.main()
