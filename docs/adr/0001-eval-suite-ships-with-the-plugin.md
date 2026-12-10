# 0001. Ship the eval suite with the plugin

## Status

Accepted

## Context

The plugin's skills need an eval suite, run with `claude plugin eval`. The runner reads cases only from below the
plugin root: `--eval-dir` takes a directory name under the plugin, not a path outside it. The plugin root is
`skills/`, and everything under it ships to every user of the plugin.

Plugins have no ignore file or `files` list, and a marketplace install copies the whole plugin folder. Leaving a
folder out of what ships would need a separate release branch or build step.

## Decision

We will keep the eval suite in `skills/evals/`, inside the plugin root, and ship it with the plugin.

We rejected three alternatives:

- **Move the evals to the repo root.** The runner cannot read them there.
- **Move the plugin one level down**, so `evals/` sits beside it rather than inside. `evals/` would then be outside
  the plugin root too, so the runner could not read it.
- **Strip the evals from what ships at release.** It needs a release branch or build, which is too much to save a
  few small markdown files.

## Consequences

Every user of the plugin receives the eval cases, a few small markdown files they don't need. In return, the suite
runs with the stock `claude plugin eval` command and no release step.

The manifest must name skill folders rather than the plugin root, so `evals/` isn't loaded as a skill.

Git-based installs never receive `skills/evals/results/`, which git ignores. A plugin loaded from a local checkout
reads it in place, results included. We accept that, since only maintainers install that way.
