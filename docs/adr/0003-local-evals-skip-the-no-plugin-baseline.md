# 0003. Skip the no-plugin baseline in local eval runs, and keep it in CI

## Status

Superseded by [0007](0007-local-evals-run-the-ci-command.md)

## Context

`claude plugin eval` runs a no-plugin baseline arm by default whenever it finds a plugin at the target path. Each
case then runs once with the plugin and once without, so a local run takes twice as many runs, and twice the time
and plan usage, as one with `--ablation none`. Judge graders make each run slower still: every judge asks a model
three times, so each grader added to a case adds three model calls to every run in both arms.

The baseline answers one question: how much does the plugin improve on Claude without it? The score difference is
reported next to each case. An author checking a change before pushing asks a different one: does every case still
pass with the plugin? Only the with-plugin arm answers that.

Under `--ablation none`, the `skill-used` grader counts toward the score like any other grader. So a local run
without the baseline still fails when the skill never fires.

CI runs the evals on every pull request and on `main`, keeps each run's report, and is where the score difference is
read.

## Decision

We will run the evals locally with `--ablation none`, so a check before pushing runs only the with-plugin arm. CI
keeps passing `--ablation with-without`, so every pull request still runs the baseline and reports the score
difference.

We rejected two alternatives:

- **Keep the baseline in local runs.** Halving the wait is worth more to an author checking a change than a score
  difference CI reports minutes later anyway.
- **Drop the baseline in CI too.** Nothing would then measure what the plugin adds, and a change that makes the
  skill no better than Claude alone would go unnoticed.

## Consequences

Local runs take half as long and use half the plan limits. An author no longer sees the score difference before
pushing: a change can pass every case locally and still shrink the difference, which shows only in CI's report.

Local and CI runs now differ, so a case can score differently between them. That is expected for graders marked
with-only, which count toward the local score but, under the baseline, only show whether the plugin fired.

The local command must name the flag every time. A bare `claude plugin eval skills --trust-plugin` still runs the
baseline.
