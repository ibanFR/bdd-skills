# 0008. Choose each grader for a stable signal

## Status

Accepted

## Context

`claude plugin eval` offers six grader types, described in the
[plugin evals reference](https://code.claude.com/docs/en/plugin-evals). `regex`, `tool_used`, `tool_order` and
`file_exists` are computed from the transcript and created files, so the same run gets the same verdict every time.
`llm` and `baseline` graders ask a judge model, which votes three times and passes on two; its verdict varies between
runs, and more the longer the text it reads. The reference recommends keeping `llm` graders for short outputs, with
concrete PASS and FAIL conditions, and grading each case on its result and on the steps that produced it.

`docs/agents/skills.md` said "Graders judge behaviour: a pass holds under any phrasing of the same response." That
reads as if every grader is an LLM judge, though the suite already had a `regex` grader (`no-gherkin.md`) and a
`tool_used` grader (`skill-used.md`).

A grader is only useful when its score tracks the skill. Runs are compared locally and in CI under
`--threshold 1.0`, and a grader that fails some runs can pass all of them by chance (see
[0007](0007-local-evals-run-the-ci-command.md)). A verdict that flips without the behaviour changing makes a score
move that no commit explains.

Instability comes from two directions. A judge can vote differently on the same response. A pattern can flip on
wording: much of what the discovery evals check is meaning, such as whether an example is concrete, whether it
spotlights one rule, or whether a card is a workaround under any label. A regex can't tell an example card from a
question card or list every wording of a behaviour, so a regex for such a check passes or fails on how the response
is phrased.

Deterministic graders are also free and `llm` graders cost judge calls, but cost moves in the same direction as
stability only for checks a pattern settles.

## Decision

We will choose each grader for a stable signal: a verdict that moves when the behaviour moves and holds still across
runs, wordings and judge votes when the behaviour holds still.

A check that a pattern, a tool call or a created file settles gets a deterministic grader. A check that turns on
meaning gets an `llm` grader, written with concrete PASS and FAIL conditions scoped to the part of the response it
judges, so its votes agree under any phrasing of the same response.

Changing an existing grader's type changes CI scores, so it goes in its own change, with an eval run before and after.

## Consequences

Score changes are easier to trace to a commit, because each grader's verdict tracks one behaviour.

`llm` graders stay wherever meaning is the check, so the suite keeps paying for judge calls and keeps some judge
noise; the rule asks authors to shrink that noise by scoping and sharpening rubrics, not by swapping in a pattern. An
audit found no existing `llm` grader that a pattern can replace without flipping on wording, because each one turns
on meaning: most judge example cards, which a regex can't pick out of the response; `card-types.md` looks for card
types under any heading or label, and `examples-under-rules.md` judges the layout across sections.

Stability is a judgement call, made per check. Two authors can disagree on whether a pattern settles a check; the
signs in `docs/agents/skills.md` narrow that, and a before-and-after eval run settles it.

A deterministic grader is stable only within the wordings it foresaw. `no-gherkin.md` shows the cost: its pattern has
grown to cover bold, numbered and fenced variants, and a `not_contains` grader still passes a response that breaks
its rule in a form the pattern misses.

Grader types and fields live in the reference rather than in this repo, so authors look them up there.
