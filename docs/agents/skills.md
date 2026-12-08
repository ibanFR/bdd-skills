# Skills

`skills/` is the plugin root and the only folder that ships. It holds one folder per skill, each a `SKILL.md` plus
the references it loads on demand, and `evals/`, the plugin's eval suite.

## Adding a skill

List the new skill's folder in `skills` in `skills/.claude-plugin/plugin.json`. The manifest names each skill folder
instead of the whole plugin root, so `evals/` is not loaded as a skill.

## Evals

- One case per scenario under `skills/evals/`, its folder named after the skill it exercises:
  `<skill>-<scenario>/`, with a `prompt.md` and `graders/`.
- Graders check behaviour, not wording: never assert an exact sentence.
- Run the suite from the repo root with `claude plugin eval skills`. The first run asks you to trust the plugin;
  `--trust-plugin` answers for you. Results go to `skills/evals/results/`, which git ignores.
- Each run includes a no-plugin baseline. Every case's `skill-used` grader sets `arm: both`, so a run where the skill
  isn't used fails. The baseline always fails that grader, so part of the score difference only says the skill ran.

## Licence and credits

- `skills/LICENSE` copies the root `LICENSE`.
- `skills/NOTICE` is the root `NOTICE` reworded for the plugin. Credits for anything under `skills/` go in both.
  Credits for files that don't ship, such as the site's, go only in the root `NOTICE`.
