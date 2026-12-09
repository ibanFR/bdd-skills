# Skills

`skills/` is the plugin root and the only folder that ships. It holds one folder per skill, each a `SKILL.md` plus
the references it loads on demand, and `evals/`, the plugin's eval suite. `evals/` ships on purpose: see
[ADR 0001](../adr/0001-eval-suite-ships-with-the-plugin.md).

## Adding a skill

List the new skill's folder in `skills` in `skills/.claude-plugin/plugin.json`. The manifest names each skill folder
instead of the whole plugin root, so `evals/` is not loaded as a skill.

## Evals

- One case per scenario under `skills/evals/`, its folder named after the skill it exercises:
  `<skill>-<scenario>/`, with a `prompt.md` and `graders/`.
- Graders judge behaviour: a pass holds under any phrasing of the same response.
- Run the suite from the repo root with `claude plugin eval skills --trust-plugin`; without the flag, the first run
  stops to ask you to trust the plugin.
- Set `arm: both` on each case's `skill-used` grader, so a run where the skill isn't used fails. Without it, a
  `tool_used: Skill` grader is only a plugin-fired indicator and doesn't count toward the score.
- The baseline always fails `skill-used`, so the reported score difference includes one grader that only says the
  skill ran. When reporting results, also give the difference on the behaviour graders alone, from the per-grader
  verdicts in the report.

## Licence and credits

- `skills/LICENSE` copies the root `LICENSE`.
- `skills/NOTICE` is the root `NOTICE` reworded for the plugin. Credits for anything under `skills/` go in both.
  Credits for files that don't ship, such as the site's, go only in the root `NOTICE`.
