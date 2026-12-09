#!/usr/bin/env python3
"""Check that every relative link in the skills resolves to a file.

Usage: python3 scripts/check_skill_links.py [SKILLS_DIR]

SKILLS_DIR defaults to the repo's skills/. Exits 1 and prints each broken link,
with the file it is in, when a relative link does not resolve.
"""

import re
import sys
from pathlib import Path

DEFAULT_SKILLS_DIR = Path(__file__).resolve().parent.parent / "skills"

INLINE_LINK = re.compile(r"\]\(([^)\s]+)")
REFERENCE_DEFINITION = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(\S+)", re.MULTILINE)
URL_SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")


def broken_links(markdown):
    text = markdown.read_text(encoding="utf-8")
    for target in INLINE_LINK.findall(text) + REFERENCE_DEFINITION.findall(text):
        if URL_SCHEME.match(target):
            continue
        path = target.split("#", 1)[0]
        if path and not (markdown.parent / path).exists():
            yield target


def main(argv):
    skills_dir = Path(argv[1]) if len(argv) > 1 else DEFAULT_SKILLS_DIR
    files = sorted(skills_dir.rglob("*.md"))
    broken = [(markdown, target) for markdown in files for target in broken_links(markdown)]
    for markdown, target in broken:
        print(f"{display(markdown)}: broken link {target}")
    if broken:
        print(f"{len(broken)} broken link(s) in {display(skills_dir)}")
        return 1
    print(f"Checked {len(files)} files in {display(skills_dir)}: all relative links resolve")
    return 0


def display(path):
    try:
        return path.resolve().relative_to(Path.cwd().resolve())
    except ValueError:
        return path


if __name__ == "__main__":
    sys.exit(main(sys.argv))
