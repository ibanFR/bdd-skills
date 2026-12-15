---
title: "Debug a flaky LLM grader"
author: "Iván Fernández"
date: 2026-12-15
categories: [ci]
tags: [evals, llm-graders]
---

Use this guide when an `llm` grader in your `claude plugin eval` suite fails some runs and passes others, and you
need to know whether to fix the skill or the grader's rubric. It follows
[Run your plugin's evals in CI]({% post_url 2026-12-10-run-plugin-evals-in-ci %}), and uses
the steps we took on this repository's suite in
[PR #41]({{ site.repository }}/pull/41).

## Prerequisites

- An eval suite that runs, locally or in CI, as in the CI guide.
- A failing run's `result.json`, from `--json` or the `eval-report` artifact
  (`gh run download <run-id> -n eval-report`).
- `jq`, and Claude Code signed in on your machine.
- Pinned agent and judge models, so runs are comparable. This repository pins
  `--model claude-opus-5-5 --judge-model claude-haiku-5-5` in CI and in the local command. See
  [ADR 0005]({{ site.repository }}/blob/main/docs/adr/0005-evals-pin-the-agent-and-judge-models.md).

## Steps

1. **List the failed graders and their votes.**

   ```bash
   jq -r '.cases[] | .name as $case | .arms.with | to_entries[] |
     .key as $run | .value.graders[] | select(.passed == false) |
     "\($case) run \($run + 1): \(.name) \(.explanation) scored=\(.scored)"' result.json
   ```

   You see one line per failed verdict, such as
   `bdd-discovery-plain-story run 2: example-one-rule judge votes: FAIL FAIL FAIL scored=true`.
   An `llm` grader passes when at least two of its three judge votes are PASS.

   Read the pattern before you change anything:

   - **Unanimous FAIL in most runs** is a steady failure. The judge agrees with itself, so the cause is the agent's
     output or the rubric, not noise.
   - **Split votes (2 to 1)** are the warning sign of a rubric the judge reads two ways.
   - **One failure in many runs** may be noise. Look at more runs before you act on it.

   One run is not enough. Here, the same skill content scored from 0.727 to 0.879 across four CI runs, and a local
   pass on the pinned models did not always predict a CI pass.

2. **Read what the judge saw.** The grader's `evidence` field holds the text the judge read. On this suite that is
   the agent's last message, not the whole transcript:

   ```bash
   jq -r '.cases[0].arms.with[0].graders[] | select(.name == "example-one-rule") | .evidence' result.json \
     > evidence.md
   ```

   You get `evidence.md`, the text the judge read. Change the run index (`with[0]`) and grader name to match a failed line from step 1. Read `evidence.md` against
   the grader's rubric in `graders/<name>.md`. Often the failure is plain once you read the two side by side.

3. **Replay the judge to get its reasons.** The output carries only the votes, not the judge's reasoning. Ask the
   same judge model yourself, several times in parallel:

   ```bash
   rubric=skills/evals/<case>/graders/<name>.md
   for i in 1 2 3 4 5; do
     { printf 'Rubric:\n\n'; sed '1,/^---$/d' "$rubric"
       printf '\n\nResponse to judge:\n\n'; cat evidence.md
       printf '\n\nList each card that fails the rubric and why. End with one line: PASS or FAIL.\n'
     } | claude -p --model claude-haiku-5-5 --tools "" > "replay-$i.txt" &
   done
   wait
   tail -n 1 replay-*.txt
   ```

   You see five verdicts, each after a list of failing cards. The `sed` drops the rubric's front matter, and
   `--tools ""` keeps the judge to the text you give it.

   Treat the replay as a lead, not proof. It isn't the runner's exact judge prompt, and on this suite it never
   reproduced some of the runner's false FAILs.

4. **Decide what is wrong: the skill or the rubric.**

   - **The skill is wrong** when the replay names real faults in the agent's output, faults you agree with. Fix the
     skill. Here, `example-one-rule` failed because example outcomes added reasons and messages no rule stated, such
     as "refused and Carla is told to pay her fines first". The skill's own counter-example advice also invited edge
     cases that turned on an unstated rule. The fix went into `skills/bdd-discovery/references/examples.md`, in
     commit [`ef4593a`]({{ site.repository }}/commit/ef4593a). Then go to step 8.
   - **The rubric is wrong** when the output looks right to you and the replay's reasons don't hold. Here,
     `example-plain-language` and `example-counter` failed maps that were fine. Go to step 5.

5. **Rewrite a rubric the judge can apply the same way every time.**

   - Scope it: say exactly what to read, such as "only the example cards", and what to ignore.
   - List the FAIL cases exactly, then end with "Otherwise PASS". Or list the PASS cases and end with
     "Otherwise FAIL". Leave nothing in between.
   - Drop criteria the judge can't check from the response alone. "The team's own words" has no team in an eval.
   - Don't write "judge behaviour, not wording" on a check about wording.
   - Remove loose words. "At or near a boundary" let a replay pass a map of successes only; "exactly at that limit
     or one step past it" didn't.

   Compare
   [`example-plain-language` before and after]({{ site.repository }}/commit/fb446a4) for a worked rewrite.

6. **Check the rubric against controls.** Before you run the suite, replay the new rubric, as in step 3, on:

   - a response you know is good;
   - copies of it broken on purpose, one fault each: one card turned into Gherkin, one into a table, a map with
     only success cases.

   A good rubric passes the first every time and fails each broken copy every time. Here, the rewritten
   `example-counter` failed a happy-path-only map in 8 of 8 replays.

7. **Run the one grader on its own.** `claude plugin eval` filters by case, with `--case`, not by grader. To run
   one grader, copy the case's `prompt.md` and that grader into a scratch folder under the plugin root:

   ```bash
   mkdir -p skills/evals-scratch/<case>/graders
   cp skills/evals/<case>/prompt.md skills/evals-scratch/<case>/
   cp skills/evals/<case>/graders/<name>.md skills/evals-scratch/<case>/graders/
   claude plugin eval skills --trust-plugin --ablation none --eval-dir evals-scratch \
     --model claude-opus-5-5 --judge-model claude-haiku-5-5
   rm -r skills/evals-scratch
   ```

   You see a summary for that one grader. This saves only judge calls: the agent runs cost the same as a full
   case. Delete the folder afterwards, because `skills/` is the plugin root and ships.

8. **Confirm across several runs.** Run the full suite again, locally and in CI, and count the grader's failures
   over all runs, as in step 1. Expect no split votes on a fixed rubric.

   If a grader still fails steadily while you fix the skill, you can stop it gating CI without hiding it: set
   `arm: with-only` in its front matter. Under `--ablation with-without`, as CI runs, it is then reported with
   `scored: false` and leaves the case score. Under `--ablation none` it still counts. Remove the setting once the
   grader passes reliably. This repository's `example-one-rule` still carries it: after the skill fix it passed
   10 of 12 runs, up from about 1 in 3 or 4 before.

## See also

- [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals), especially "Choose graders that give a
  stable signal".
- [`docs/research/evals-ci-baseline.md`]({{ site.repository }}/blob/main/docs/research/evals-ci-baseline.md),
  this repository's threshold research and CI evidence.
- [`docs/agents/skills.md`]({{ site.repository }}/blob/main/docs/agents/skills.md), how this repository runs its
  evals locally and in CI.
- The case and its graders:
  [`skills/evals/bdd-discovery-plain-story/`]({{ site.repository }}/tree/main/skills/evals/bdd-discovery-plain-story).
