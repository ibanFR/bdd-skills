# Skills

`skills/` is the plugin root and the only folder that ships: one folder per skill, each a `SKILL.md` plus the
references it loads on demand.

## Licence and credits

- `skills/LICENSE` copies the root `LICENSE`.
- `skills/NOTICE` is the root `NOTICE` reworded for the plugin. Credits for anything under `skills/` go in both.
  Credits for files that don't ship, such as the site's, go only in the root `NOTICE`.

## Site pages that follow a skill

A skill's facts are restated on the site, so a change to a skill's `SKILL.md` or references changes these in the same
pull request:

- `site/reference/skills/<skill>.md`, which must match the skill's `SKILL.md` (the rule is in
  `site/_templates/skill-reference.md`).
- The how-to its Purpose section links to.
