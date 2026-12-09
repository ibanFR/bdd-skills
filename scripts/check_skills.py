#!/usr/bin/env python3
"""Run every skills check: relative links, then plugin validation.

Usage: python3 scripts/check_skills.py

Needs the Claude Code CLI; see check_plugin.py. Exits 1 when either check fails.
"""

import sys

import check_plugin
import check_skill_links


def main():
    links = check_skill_links.main(["check_skill_links.py"])
    plugin = check_plugin.main(["check_plugin.py"])
    return 1 if links or plugin else 0


if __name__ == "__main__":
    sys.exit(main())
