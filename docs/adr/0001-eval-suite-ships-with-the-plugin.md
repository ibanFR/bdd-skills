# The eval suite ships with the plugin

The eval suite lives in `skills/evals/`, inside the plugin root, so it ships to every user of the plugin. We keep it
there because `claude plugin eval` reads cases only from below the plugin root: `--eval-dir` takes a directory name
under the plugin, not a path outside it.

## Considered Options

- **Move the evals to the repo root.** The runner cannot read them there.
- **Move the plugin one level down**, so `evals/` sits beside it rather than inside. Rejected: `evals/` would then be
  outside the plugin root too, so the runner could not read it.
- **Strip the evals from what ships at release.** Rejected: plugins have no ignore file or `files` list, and a
  marketplace install copies the whole plugin folder, so stripping needs a separate release branch or build. That is
  too much to save a few small markdown files.

## Consequences

Git-based installs never receive `skills/evals/results/`, which git ignores. A plugin loaded from a local checkout
reads it in place, results included; we accept that, since only maintainers install that way.
