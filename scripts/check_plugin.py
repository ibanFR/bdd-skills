#!/usr/bin/env python3
"""Validate the plugin and marketplace manifests and the skills' frontmatter.

Usage: python3 scripts/check_plugin.py [REPO_DIR]

REPO_DIR defaults to the repo root. Runs `claude plugin validate` on the
marketplace (REPO_DIR) and on the plugin (REPO_DIR/skills), and fails when the
plugin no longer provides every skill in REQUIRED_SKILLS. The CLI checks skill
frontmatter only in the default skills/<name>/SKILL.md layout, not in skill
folders plugin.json lists, so each skill is also copied into that layout and
validated there. Exits 1 on any error; warnings are printed but pass. The
CLAUDE environment variable names the CLI to run, `claude` by default.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_REPO_DIR = Path(__file__).resolve().parent.parent
REQUIRED_SKILLS = ["bdd-skills:bdd-discovery"]


def validate(path):
    """Run the CLI on path; return its report, or None and print why."""
    claude = os.environ.get("CLAUDE", "claude")
    try:
        result = subprocess.run(
            [claude, "plugin", "validate", str(path), "--json"],
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        print(f"error: {claude} not found; install the Claude Code CLI")
        return None
    except OSError as error:
        print(f"error: cannot run {claude}: {error}")
        return None
    try:
        report = json.loads(result.stdout)
    except json.JSONDecodeError:
        report = None
    if not isinstance(report, dict):
        print(f"error: {claude} plugin validate {path} exited {result.returncode} without a report")
        print(result.stdout + result.stderr, end="")
        return None
    if result.returncode != 0 and report.get("success", True):
        report["success"] = False
    return report


def problems(report, with_directory=True):
    """The (errors, warnings) in report, each a printable line. Directory
    findings never fail validation, so all but notes are warnings."""
    errors, warnings = [], []
    for part in [report.get("manifest")] + (report.get("contents") or []):
        if part:
            file = part.get("file", "?")
            errors += [describe(file, item) for item in part.get("errors", [])]
            warnings += [describe(file, item) for item in part.get("warnings", [])]
    if with_directory:
        warnings += [
            describe(finding.get("file", "?"), finding)
            for finding in (report.get("directory") or {}).get("findings", [])
            if finding.get("severity") != "note"
        ]
    if not report.get("success", True) and not errors:
        errors.append("validation failed without naming an error")
    return errors, warnings


def describe(file, item):
    file = relative_to_cwd(Path(file)) if Path(file).is_absolute() else file
    where = f" {item['path']}:" if item.get("path") else ""
    code = f" ({item['code']})" if item.get("code") else ""
    return f"{file}:{where} {item.get('message', '')}{code}"


def skill_folders(plugin_dir):
    """The skill folders plugin.json lists, or those in its default skills/.
    Empty when plugin.json can't be read: its validation reports why."""
    try:
        manifest = json.loads((plugin_dir / ".claude-plugin" / "plugin.json").read_text())
    except (OSError, ValueError):
        return []
    listed = manifest.get("skills") if isinstance(manifest, dict) else None
    if isinstance(listed, str):
        listed = [listed]
    if not isinstance(listed, list):
        listed = ["./skills"]
    folders = []
    for entry in listed:
        if not isinstance(entry, str):
            continue
        path = (plugin_dir / entry).resolve()
        folders += [path] if (path / "SKILL.md").is_file() else sorted(
            skill.parent for skill in path.glob("*/SKILL.md")
        )
    return folders


def check_frontmatter(plugin_dir):
    """Validate each skill from a copy in the default skills/<name> layout,
    the only one where the CLI checks frontmatter. None if the CLI fails."""
    folders = skill_folders(plugin_dir)
    if not folders:
        return [], []
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp).resolve()
        originals = {}
        for folder in folders:
            name, count = folder.name, 1
            while (copy / "skills" / name).exists():
                count += 1
                name = f"{folder.name}-{count}"
            shutil.copytree(folder, copy / "skills" / name)
            originals[f"{copy}/skills/{name}/"] = f"{relative_to_cwd(folder)}/"
        report = validate(copy)
        if report is None:
            return None
        found = problems(report, with_directory=False)

    def restore(line):
        for copied, original in originals.items():
            line = line.replace(copied, original)
        return line

    return [[restore(line) for line in lines] for lines in found]


def main(argv):
    repo_dir = (Path(argv[1]) if len(argv) > 1 else DEFAULT_REPO_DIR).resolve()
    plugin_dir = repo_dir / "skills"

    marketplace = validate(repo_dir)
    if marketplace is None:
        return 1
    plugin = validate(plugin_dir)
    if plugin is None:
        return 1
    frontmatter = check_frontmatter(plugin_dir)
    if frontmatter is None:
        return 1
    errors, warnings = [], []
    for found_errors, found_warnings in (problems(marketplace), problems(plugin), frontmatter):
        errors += found_errors
        warnings += found_warnings
    provided = (plugin.get("provides") or {}).get("skills", [])
    errors += [
        f"{relative_to_cwd(plugin_dir)}: the plugin no longer provides {skill}"
        for skill in REQUIRED_SKILLS
        if skill not in provided
    ]

    for line in warnings:
        print(f"warning: {line}")
    for line in errors:
        print(f"error: {line}")
    if errors:
        print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"Plugin and marketplace valid, {len(warnings)} warning(s)")
    return 0


def relative_to_cwd(path):
    try:
        return path.relative_to(Path.cwd().resolve())
    except ValueError:
        return path


if __name__ == "__main__":
    sys.exit(main(sys.argv))
