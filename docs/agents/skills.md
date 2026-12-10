# Skills

`skills/` is the plugin root and the only folder that ships: one folder per skill, plus `evals/`. `evals/` ships
because `claude plugin eval` reads cases only from below the plugin root.

## Adding a skill

List the skill's folder in `skills` in `skills/.claude-plugin/plugin.json`. The manifest names skill folders, not the
plugin root, so `evals/` isn't loaded as a skill. Add its full name, such as `bdd-skills:bdd-discovery`, to
`REQUIRED_SKILLS` in `scripts/check_plugin.py`, so CI fails if it's later renamed or moved.

## Evals

- One case per scenario, in a folder named `<skill>-<scenario>/`.
- Graders judge behaviour: a pass holds under any phrasing of the same response.
- Run from the repo root with `claude plugin eval skills --trust-plugin`; the flag answers the trust prompt.
- Before pushing a change under `skills/`, run the evals and check every case passes. CI runs them too, but only
  after the push.
- CI runs them in the `run-evals` job of `.github/workflows/skills.yml`, after `check-skills` passes, with the
  `CLAUDE_CODE_OAUTH_TOKEN` repository secret, made with `claude setup-token`. Without the secret the job is skipped.
  Each run's report is the `eval-report` artifact.
- Set `arm: both` on each case's `skill-used` grader. Without it, a `tool_used: Skill` grader is unscored, so the case
  passes even when the skill never fires.
- The baseline always fails `skill-used`, so report the score difference on the behaviour graders alone next to the
  overall one.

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
