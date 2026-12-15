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
- Run from the repo root with
  `claude plugin eval skills --trust-plugin --ablation with-without --model claude-opus-5-5 --judge-model claude-haiku-5-5 --threshold 1.0 --max-cost-usd 5`,
  the same evaluation flags as CI. `--trust-plugin` answers the trust prompt; `--ablation with-without` adds the
  no-plugin baseline. See [ADR 0007](../adr/0007-local-evals-run-the-ci-command.md).
- `--model` and `--judge-model` pin the agent and judge to the ids CI uses, so local and CI runs are comparable.
  Without them the agent runs your own `model` setting and scores can differ. Change the command everywhere at once:
  here, in the header comment and skipped-evals summary of `.github/workflows/skills.yml`, and in its `run-evals` job.
  See [ADR 0005](../adr/0005-evals-pin-the-agent-and-judge-models.md).
- A local pass still doesn't guarantee a CI pass: a grader that fails some runs can pass all of them by chance.
- Before pushing a change under `skills/`, run the evals and check every case passes. CI runs them too, but only
  after the push.
- CI runs them in the `run-evals` job of `.github/workflows/skills.yml`, after `check-skills` passes, with the
  `CLAUDE_CODE_OAUTH_TOKEN` repository secret, made with `claude setup-token`. Without the secret the job is skipped.
  Each run uploads its HTML report as the `report.html` artifact, which opens from the run page, and the full
  results as the `eval-report` artifact. `eval-report/traces/` holds each run's transcript, named
  `<case>-<arm>-<run>.jsonl`, for finding out why a grader failed.
- Set `arm: both` on each case's `skill-used` grader. Without it, a `tool_used: Skill` grader is unscored, so the case
  passes even when the skill never fires.
- The baseline always fails `skill-used`, so report the score difference on the behaviour graders alone next to the
  overall one.

## Licence and credits

- `skills/LICENSE` copies the root `LICENSE`.
- `skills/NOTICE` is the root `NOTICE` reworded for the plugin. Credits for anything under `skills/` go in both.
  Credits for files that don't ship, such as the site's, go only in the root `NOTICE`.
