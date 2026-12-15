# 0007. Run the evals locally with the same command as CI

## Status

Accepted

## Context

[0003](0003-local-evals-skip-the-no-plugin-baseline.md) dropped the no-plugin baseline from local runs with
`--ablation none`, on the grounds that the baseline arm doubles the time and plan usage of a run. CI kept
`--ablation with-without`. 0003 accepted that the two would then score some cases differently, because a grader marked
`arm: with-only` counts toward the score under `--ablation none` but is only reported, with `scored: false`, under the
baseline.

The baseline arm costs far less than half. In the seven CI runs on the pinned models
([0005](0005-evals-pin-the-agent-and-judge-models.md)), from 48877954627 to 49496153838, it cost $0.24 to $0.26 of
totals between $1.33 and $2.05, about 15%. Without the skill, the agent gives a short answer, and graders marked
`arm: with-only` aren't judged on that arm. A local run on `--ablation none` on commit `a926777` cost $2.01 and took
642 seconds, within the range of the CI runs that also ran the baseline (496 to 673 seconds).

The difference in graders showed up on that same commit. `example-one-rule` is `arm: with-only` while the skill is
fixed. CI run 49496153838 scored 1.0 with `example-one-rule` failing 2 of 3 runs unscored. The local run scored 0.97
and failed, because `example-one-rule` failed 1 of 3 runs and counted. An author reading both results couldn't tell
whether they disagreed because of the skill, the settings or chance.

## Decision

We will run the evals locally with the same evaluation flags as the `run-evals` job:

```
claude plugin eval skills --trust-plugin --ablation with-without --model claude-opus-5-5 \
  --judge-model claude-haiku-5-5 --threshold 1.0 --max-cost-usd 5
```

Only the output flags differ: CI also passes `--no-publish`, `--keep-temp`, `--output-dir`, `--report` and `--json` to
collect its artifacts.

We rejected keeping `--ablation none` locally: it saves about 15% of a run and makes local and CI gate on different
graders.

## Consequences

A local run and a CI run on the same commit now score the same graders against the same threshold, so a difference
between them comes from the sampled runs, not the settings. It doesn't make a local pass predict a CI pass: a grader
that fails one run in three still passes all 3 runs about 30% of the time.

An author sees the score difference against the baseline before pushing, so a change that makes the skill no better
than Claude alone shows locally.

A local run costs about 15% more.

A grader marked `arm: with-only` no longer counts toward the score anywhere. While one is marked, neither run gates on
it, and an author has to read its pass/fail indicator in the report.

The command lives in four places, `docs/agents/skills.md`, the workflow's header comment, the skipped-evals summary
in `check-eval-credential` and the `run-evals` job, and must change together.
