# Skills

`skills/` is the plugin root and the only folder that ships: one folder per skill, each a `SKILL.md` plus the
references it loads on demand.

## Licence and credits

- `skills/LICENSE` copies the root `LICENSE`.
- `skills/NOTICE` is the root `NOTICE` reworded for the plugin. Credits for anything under `skills/` go in both.
  Credits for files that don't ship, such as the site's, go only in the root `NOTICE`.

## Links

Every relative link in a skill must resolve to a file inside `skills/`, since nothing else ships. Check with
`python3 scripts/check_skill_links.py`; the `check-skill-links` job runs it on every pull request and push to `main`.
