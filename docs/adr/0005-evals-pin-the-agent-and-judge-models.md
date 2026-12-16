# 0005. Pin the eval agent to Opus and the judge to Haiku, by full model id

## Status

Accepted

## Context

`claude plugin eval` runs each case's agent on whatever model the Claude Code session would pick, and grades judge
graders with a separate judge model. Neither the `run-evals` job nor the local command in `docs/agents/skills.md`
named either model, so each side used its own default.

- Local runs took the agent model from the author's own `~/.claude/settings.json`, which set Opus. Checker subagents
  ran on Opus too.
- CI runs took it from the account behind `CLAUDE_CODE_OAUTH_TOKEN`, which defaults to Sonnet.
- Both sides judged with Haiku, the CLI's `--judge-model` default, without saying so.

The two agent models scored the same commit differently. On commit `31fdc7b`, which sharpened the one-rule check in
`skills/bdd-discovery/references/examples.md`, a local run on Opus scored 0.94 and `example-one-rule` passed all 3
runs. CI on Sonnet (run 48848086405) scored 0.85, and `example-one-rule` failed 2 of 3 runs, 3 votes to 0 each time.
Bumping the pinned CLI from 2.1.337 to 2.1.341 didn't close the gap.

`docs/agents/skills.md` tells authors to run the evals before pushing. That check is only worth its cost if local
and CI runs are comparable, which needs both sides on the same models.

The plugin's real users run whatever model their own setting names, so any pinned model is a stand-in for them. Opus
costs more per run than Sonnet: a local run of the one case on Opus cost about $1.6 to $1.8, against about $1.08 for
a full CI run on Sonnet with the no-plugin baseline.

Each model can be named by alias, such as `opus`, or by full id, such as `claude-opus-5-5`. An alias moves to the next
model when one ships. The CLI version pin in `.github/actions/install-claude-code/package.json` settled the same
trade-off in favour of reproducibility.

## Decision

We will pass `--model claude-opus-5-5 --judge-model claude-haiku-5-5` in the `run-evals` job and in the documented
local command, so both sides run the same agent and judge.

We chose Opus because it is what authors run day to day, so the skills are written and tuned against it. We chose
full ids over aliases so that scores move only when a commit changes the model, in the same way they move only when
a commit changes the CLI version. We pin the judge as well, though it already matched, so that a change to the CLI's
default judge can't move scores unnoticed.

We rejected two alternatives:

- **Pin Sonnet.** It matches CI today, costs less, and a skill that passes on Sonnet probably passes on Opus too. But
  authors run Opus, and pinning Sonnet would mean tuning the skills for a model they don't use.
- **Pin aliases.** New models would reach the evals without a commit, and a score change could come from the model
  rather than the skill, with nothing in the history to show it.

## Consequences

Local and CI runs are now comparable, so part of what looked like judge noise in CI goes away. A local pass still
doesn't predict a CI pass: a grader that fails some runs can pass all of them by chance (see
[0007](0007-local-evals-run-the-ci-command.md)). That should be settled
before deciding whether to relax `--threshold 1.0`.

CI runs cost more: every run, baseline arm included, now runs on Opus. The `--max-cost-usd` ceiling in the
`run-evals` job has to leave room for that.

The evals no longer measure the skills on Sonnet, which some users run. A skill can pass every case and still
behave worse for them.

The model ids live in two places, the workflow and `docs/agents/skills.md`, and must change together. When a new
Opus or Haiku ships, someone has to bump the ids on purpose, and the commit that does it should expect scores to
move.

An author who runs a bare `claude plugin eval skills` without the flags gets their own `model` setting again, and
their local result may not match CI.
