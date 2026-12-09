# The eval suite ships with the plugin

The eval suite lives in `skills/evals/`, inside the plugin root, so it ships to every user of the plugin. We keep it
there because `claude plugin eval` reads cases only from below the plugin root: `--eval-dir` takes a directory name
under the plugin, not a path outside it.

## Considered Options

- **Move the evals to the repo root.** The runner cannot read them there.
- **Move the plugin one level down**, so `evals/` sits beside it rather than inside. Rejected: it changes the
  marketplace source, the docs and the folder layout for no gain to users.
- **Strip the evals from what ships at release.** Rejected: it adds a release step to save a few small markdown files.

## Consequences

Git-based installs never receive `skills/evals/results/`, which git ignores. An install from a local checkout copies
it; we accept that, since only maintainers install that way.
