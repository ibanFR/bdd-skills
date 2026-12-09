# Skills

`skills/` is the plugin root and the only folder that ships: one folder per skill, plus `evals/`. `evals/` ships
because `claude plugin eval` reads cases only from below the plugin root.

## Adding a skill

List the skill's folder in `skills` in `skills/.claude-plugin/plugin.json`. The manifest names skill folders, not the
plugin root, so `evals/` isn't loaded as a skill.

## Checks

Run `python3 scripts/check_skills.py` before pushing; CI runs it on every pull request and push to `main`. It checks
relative links and runs `claude plugin validate` on both manifests and every skill's frontmatter, so it needs the Claude
Code CLI but no sign-in. Errors fail it; warnings don't. Renaming or moving a skill fails it too: update
`REQUIRED_SKILLS` in `scripts/check_plugin.py` when you add or rename one.

## Evals

- One case per scenario, in a folder named `<skill>-<scenario>/`.
- Graders judge behaviour: a pass holds under any phrasing of the same response.
- Run from the repo root with `claude plugin eval skills --trust-plugin`; the flag answers the trust prompt.
- Set `arm: both` on each case's `skill-used` grader. Without it, a `tool_used: Skill` grader is unscored, so the case
  passes even when the skill never fires.
- The baseline always fails `skill-used`, so report the score difference on the behaviour graders alone next to the
  overall one.

## Licence and credits

- `skills/LICENSE` copies the root `LICENSE`.
- `skills/NOTICE` is the root `NOTICE` reworded for the plugin. Credits for anything under `skills/` go in both.
  Credits for files that don't ship, such as the site's, go only in the root `NOTICE`.
