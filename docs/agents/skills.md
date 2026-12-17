# Skills

`skills/` is the plugin root and the only folder that ships: one folder per skill, plus `evals/`. `evals/` ships
because `claude plugin eval` reads cases only from below the plugin root.

## Adding a skill

List the skill's folder in `skills` in `skills/.claude-plugin/plugin.json`. The manifest names skill folders, not the
plugin root, so `evals/` isn't loaded as a skill. Add its full name, such as `bdd-skills:bdd-discovery`, to
`REQUIRED_SKILLS` in `scripts/check_plugin.py`, so CI fails if it's later renamed or moved.

## Evals

Before pushing a change under `skills/`, run the evals from the repo root; done when every case passes:

```sh
claude plugin eval skills --trust-plugin --ablation with-without --model claude-opus-5-5 --judge-model claude-haiku-5-5 --threshold 1.0 --max-cost-usd 5
```

In the PR or summary, give the score difference on the behaviour graders next to the overall one: the baseline always
fails `skill-used`, so the overall difference overstates the skill's effect.

- Run the command as written: its flags, model ids included, match CI's, so a local score predicts the CI one. Change
  it everywhere at once: here, in the header comment and skipped-evals summary of `.github/workflows/skills.yml`, and
  in its `run-evals` job.
- One case per scenario, in a folder named `<skill>-<scenario>/`.
- Debug a CI grader failure from the run's `eval-report` artifact: `eval-report/traces/<case>-<arm>-<run>.jsonl` holds
  each run's transcript.

### Graders

Grader types, fields, targets and scoring: the
[plugin evals reference](https://code.claude.com/docs/en/plugin-evals). Read it before writing or changing a grader.

Choose each grader for a stable signal: its verdict moves when the behaviour moves, and holds still across runs,
wordings and judge votes when the behaviour holds still. An unstable grader can pass every local run by chance and
fail in CI.

- When a pattern, a tool call or a created file settles the check: `regex`, `tool_used`, `tool_order` or
  `file_exists`, stable by construction, as in `no-gherkin.md` and `skill-used.md`.
- When the check turns on meaning: `llm`. Here a regex is the unstable choice, flipping with the wording while the
  behaviour stays the same. The sign: the regex would have to tell which part of the response is an example card, or
  list every wording of a behaviour. Whether an example is concrete, spotlights one rule, or is a workaround under any
  label are `llm` checks.
- Keep each `llm` grader stable: concrete PASS and FAIL conditions, scoped to the part of the response it judges, so
  the votes agree under any phrasing of the same response.
- Each case grades the result and the steps. The step grader is `skill-used`, with `arm: both`: a two-arm run leaves
  a `tool_used: Skill` grader unscored without it, and the case passes even when the skill never fires.
- Changing a grader's type changes CI scores: propose it in its own change, with an eval run before and after.

## Licence and credits

- `skills/LICENSE` copies the root `LICENSE`.
- `skills/NOTICE` is the root `NOTICE` reworded for the plugin. Credits for anything under `skills/` go in both.
  Credits for files that don't ship, such as the site's, go only in the root `NOTICE`.
