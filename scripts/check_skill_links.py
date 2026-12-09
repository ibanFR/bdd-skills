#!/usr/bin/env python3
"""Check that every relative link in the skills resolves to a file.

Usage: python3 scripts/check_skill_links.py [SKILLS_DIR]

SKILLS_DIR defaults to the repo's skills/. A relative link must point to a file
inside SKILLS_DIR, the only folder the plugin ships. Exits 1 and prints each
broken link, with the file it is in, when one does not, and when SKILLS_DIR
holds no Markdown files. Link syntax inside code spans and fenced code blocks
is not checked; inside indented code blocks it is. Files git ignores are
skipped.
"""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

DEFAULT_SKILLS_DIR = Path(__file__).resolve().parent.parent / "skills"

FENCES = ("```", "~~~")
BLANK_LINE = re.compile(r"(\n[ \t]*\n)")
BACKTICKS = re.compile(r"`+")
LINK_TARGET = r"(<[^>\n]*>|(?:[^()\s]|\([^()\s]*\))+)"
INLINE_LINK = re.compile(r"\]\(\s*" + LINK_TARGET)
REFERENCE_DEFINITION = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*" + LINK_TARGET, re.MULTILINE)
URL_SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")


def link_targets(skill_file):
    text = skill_file.read_text(encoding="utf-8")
    text = strip_code_spans(strip_fenced_code(text))
    for target in INLINE_LINK.findall(text) + REFERENCE_DEFINITION.findall(text):
        yield target[1:-1] if target.startswith("<") else target


def strip_fenced_code(text):
    """Drop fenced code blocks; an unclosed fence runs to the end of the text."""
    kept, fence = [], None
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip(" ")
        opens_or_closes = len(line) - len(stripped) <= 3
        if fence is None and opens_or_closes and stripped.startswith(FENCES):
            fence = stripped[:3]
        elif fence is None:
            kept.append(line)
        elif opens_or_closes and stripped.startswith(fence):
            fence = None
    return "".join(kept)


def strip_code_spans(text):
    """Drop code spans: a backtick run up to the next run of the same length,
    within one paragraph."""
    parts = BLANK_LINE.split(text)
    parts[::2] = [strip_paragraph_code_spans(part) for part in parts[::2]]
    return "".join(parts)


def strip_paragraph_code_spans(paragraph):
    runs = list(BACKTICKS.finditer(paragraph))
    kept, position, index = [], 0, 0
    while index < len(runs):
        opener = runs[index]
        closer = next(
            (
                later
                for later in range(index + 1, len(runs))
                if len(runs[later].group()) == len(opener.group())
            ),
            None,
        )
        if closer is None:
            index += 1
            continue
        kept.append(paragraph[position : opener.start()])
        position = runs[closer].end()
        index = closer + 1
    kept.append(paragraph[position:])
    return "".join(kept)


def broken_links(skill_file, skills_dir):
    for target in link_targets(skill_file):
        if URL_SCHEME.match(target) or target.startswith("/"):
            continue
        path = unquote(re.split(r"[#?]", target, maxsplit=1)[0])
        if not path:
            continue
        resolved = (skill_file.parent / path).resolve()
        if not resolved.is_file() or not resolved.is_relative_to(skills_dir):
            yield target


def main(argv):
    skills_dir = (Path(argv[1]) if len(argv) > 1 else DEFAULT_SKILLS_DIR).resolve()
    if not skills_dir.is_dir():
        print(f"{skills_dir} is not a directory")
        return 1
    skill_files = sorted(skills_dir.rglob("*.md"))
    ignored = ignored_by_git(skill_files)
    skill_files = [path for path in skill_files if path not in ignored]
    if not skill_files:
        print(f"No Markdown files in {relative_to_cwd(skills_dir)}")
        return 1
    broken = [
        (skill_file, target)
        for skill_file in skill_files
        for target in broken_links(skill_file, skills_dir)
    ]
    for skill_file, target in broken:
        print(f"{relative_to_cwd(skill_file)}: broken link {target}")
    if broken:
        print(f"{len(broken)} broken link(s) in {relative_to_cwd(skills_dir)}")
        return 1
    print(
        f"Checked {len(skill_files)} files in {relative_to_cwd(skills_dir)}: "
        "all relative links resolve"
    )
    return 0


def ignored_by_git(paths):
    """The paths git ignores, or none when git or a repository is missing."""
    if not paths:
        return set()
    try:
        result = subprocess.run(
            ["git", "check-ignore", "--stdin"],
            input="\n".join(str(path) for path in paths),
            capture_output=True,
            text=True,
            cwd=paths[0].parent,
        )
    except FileNotFoundError:
        return set()
    if result.returncode not in (0, 1):
        return set()
    return {Path(line) for line in result.stdout.splitlines()}


def relative_to_cwd(path):
    try:
        return path.relative_to(Path.cwd().resolve())
    except ValueError:
        return path


if __name__ == "__main__":
    sys.exit(main(sys.argv))
