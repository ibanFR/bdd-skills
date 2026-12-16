# Research: what threshold should CI evals gate on?

Question: what is the recommended pass threshold for `claude plugin eval` in CI? A score of 1.0 seems hard to reach.

> **This version reflects PR #41 (`claude/eval-example-checks`) at commit d2dd95b.** An earlier pass was written
> against `main` at aecee66, where the suite had 4 graders and CI pinned no models. What changed since then:
>
> - CI now pins `--model claude-opus-5-5 --judge-model claude-haiku-5-5` (ADR 0005) and still gates at
>   `--threshold 1.0`.
> - The one case now has 11 graders, so 33 verdicts per case instead of 12. Every threshold tolerates a different
>   number of failures than before.
> - The CI evidence now covers all 15 runs on this branch. Only one of them, 48877954627, ran after the model pin.
> - The earlier recommendation of `0.9` no longer fits. At 33 verdicts it would let one grader fail in every run.

Researched 2026-12-14 against Claude Code 2.1.341, locally and in CI. Sources are primary only: the Claude Code
docs, the CLI's own `--help`, Anthropic's engineering blog and platform docs, the skill-creator plugin's files, and
this repository's own CI results. The recommendation section is our reading, not a sourced fact.

## Short answer

- `claude plugin eval` has a per-case `--threshold`, default `1.0`. A case's score is the mean, over its runs, of the
  fraction of graders that passed. So 1.0 means every grader passed in every run.
- Anthropic's docs recommend no single value. Their CI example uses `--threshold 0.8`, and the docs say to "set a
  threshold that matches the score you require". Anthropic's agent-eval guidance says a regression suite "should have a
  nearly 100% pass rate".
- The runner has no built-in "compare against a recorded baseline" gate. Its baseline is a no-plugin arm, and its `Δ`
  never changes the exit code.
- On PR #41 the one run after the model pin scored 0.939. Every failure came from `example-one-rule`, which failed
  2 of 3 runs. That is a steady failure, not judge noise, and no threshold should be set to hide it.
- Recommendation for this PR: gate at `--threshold 0.95`. With 11 graders × 3 runs that absorbs exactly one failed
  verdict out of 33, and fails on any grader that fails twice. Fix `example-one-rule` or move it out of the gating run
  rather than lowering the bar to land it. See [Recommendation](#recommendation-for-this-repository).

## What this repository does now (PR #41 at d2dd95b)

- CI runs `claude plugin eval skills` with `--ablation with-without`, `--model claude-opus-5-5`,
  `--judge-model claude-haiku-5-5`, `--threshold 1.0` and `--max-cost-usd 5`
  ([.github/workflows/skills.yml:125-136](../../.github/workflows/skills.yml); models at lines 128-129, threshold at
  line 130). The step comment points to ADR 0005 for the pin
  ([.github/workflows/skills.yml:117-121](../../.github/workflows/skills.yml)).
- ADR 0005 pins both models by full id, so local and CI runs use the same agent and judge. It says the pin "should be
  settled before deciding whether to relax `--threshold 1.0`"
  ([docs/adr/0005-evals-pin-the-agent-and-judge-models.md:53-54](../adr/0005-evals-pin-the-agent-and-judge-models.md)).
  It also records that CI on Sonnet and a local run on Opus scored the same commit differently: 0.85 against 0.94
  ([same file:18-20](../adr/0005-evals-pin-the-agent-and-judge-models.md)).
- ADR 0003 keeps the no-plugin baseline in CI and drops it locally with `--ablation none`
  ([docs/adr/0003-local-evals-skip-the-no-plugin-baseline.md](../adr/0003-local-evals-skip-the-no-plugin-baseline.md)).
  The threshold applies to the with-arm score either way.
- `docs/agents/skills.md` gives the pinned local command and asks contributors to "check every case passes" before
  pushing, without naming the threshold ([docs/agents/skills.md:16-24](../agents/skills.md)).
- The suite is one case, `bdd-discovery-plain-story`, with 11 graders
  ([skills/evals/bdd-discovery-plain-story/graders/](../../skills/evals/bdd-discovery-plain-story/graders/)):
  - 9 `llm`: `card-types`, `examples-under-rules`, and the seven this PR adds: `example-behaviour`,
    `example-concrete`, `example-counter`, `example-one-rule`, `example-plain-language`, `example-steps`,
    `example-titled`;
  - 1 `regex`: `no-gherkin`;
  - 1 `tool_used: Skill` with `arm: both`: `skill-used`.

  The case sets no `runs`, so it runs 3 times per arm
  ([skills/evals/bdd-discovery-plain-story/prompt.md:1-7](../../skills/evals/bdd-discovery-plain-story/prompt.md)).
  All weights are the default 1. That gives **11 × 3 = 33 verdicts per case**.
- The site's CI guide is out of date against this PR. Its workflow listing passes `--threshold 1.0` and no model
  flags ([site/_posts/2026-12-10-run-plugin-evals-in-ci.md:273-281](../../site/_posts/2026-12-10-run-plugin-evals-in-ci.md)).
  It still says "This repository passes 1.0" (line 399), which no run on this branch has done. It also says the
  repository doesn't yet pin models (lines 400-402), which this PR changes.

### Evidence from CI runs

Each figure was read from the run's `eval-report` artifact, `result.json` (`gh run download <id> -n eval-report`).
"Steady" means a grader failed in at least 2 of a run's 3 with-plugin runs. A "split" failure is one where the three
judge votes disagreed, such as FAIL FAIL PASS.

**After the model pin (Opus agent, Haiku judge):**

| Run | Commit | Run scores | Case score | Failed verdicts | Result at 1.0 |
| :- | :- | :- | :- | :- | :- |
| [48877954627](https://github.com/ibanFR/bdd-skills/actions/runs/48877954627) | d2dd95b | 0.91, 1, 0.91 | 0.939 | 2 of 33: `example-one-rule` in runs 1 and 3, both FFF | fail |

- `example-one-rule` failed 2 of 3 runs, all three votes FAIL each time. The run it passed was a split vote, FAIL
  PASS PASS. That is a steady failure.
- The other 8 `llm` graders passed in all 3 runs. `example-concrete` and `example-plain-language` each had a single
  split vote in run 2, but both still passed.
- Traces confirm the model: the with-arm trace records `claude-opus-5-5`
  (`traces/bdd-discovery-plain-story-with-1.jsonl` in the artifact). `result.json` records the judge in
  `suite.judgeModel`: `claude-haiku-5-5` on the later runs 49302238786 and 49360802350. The run cost 1.78 USD,
  against 0.9 to 1.1 USD for the Sonnet runs before it.
- Commit d2dd95b changed only the workflow, ADR 0005 and `docs/agents/skills.md`, so the skill content is the same as
  at 31fdc7b. ADR 0005 reports that a local Opus run on that content passed `example-one-rule` in all 3 runs
  ([docs/adr/0005-evals-pin-the-agent-and-judge-models.md:18-20](../adr/0005-evals-pin-the-agent-and-judge-models.md)).
  On CI it failed 2 of 3 on the same models. So in its first test, a local pass on pinned models didn't predict a
  CI pass for this grader.

**Before the pin (agent model defaulted to Sonnet in CI, judge Haiku), latest first:**

| Run | Commit | Run scores | Case score | Steady failures (fails / 3) |
| :- | :- | :- | :- | :- |
| [48848086405](https://github.com/ibanFR/bdd-skills/actions/runs/48848086405) | 31fdc7b, one-rule check sharpened | 0.82, 0.82, 0.91 | 0.848 | `example-one-rule` 2 |
| [48838315451](https://github.com/ibanFR/bdd-skills/actions/runs/48838315451) | 878be55, CI only | 0.82, 0.73, 0.73 | 0.758 | `example-one-rule` 3, `example-concrete` 2 |
| [48835178488](https://github.com/ibanFR/bdd-skills/actions/runs/48835178488) | 65b9541, CI only | 0.82, 0.55, 0.82 | 0.727 | `example-one-rule` 3, `example-plain-language` 3 |
| [48831814157](https://github.com/ibanFR/bdd-skills/actions/runs/48831814157) | 7c86f53, CLI to 2.1.341 | 0.91, 0.82, 0.91 | 0.879 | `example-one-rule` 2 |
| [48828605101](https://github.com/ibanFR/bdd-skills/actions/runs/48828605101) | 720758c, skill change | 0.91, 0.73, 0.91 | 0.848 | `example-concrete` 2, `example-plain-language` 2 |
| 9 earlier runs, 48553097595 to 48743303026 | 3580df3 to 948f773 | 0.45 to 1 | 0.515 to 0.879 | several, mostly `example-one-rule`, `-titled`, `-plain-language`, `-concrete` |

The Sonnet runs on 31fdc7b and earlier used Claude Code 2.1.337 up to 720758c and 2.1.341 from 7c86f53. All 15 runs
on the branch failed at 1.0, and none ended on an API error.

- **Same skill, different scores.** Runs 48828605101, 48831814157, 48835178488 and 48838315451 ran the same skill
  content. Only the CLI version and CI files changed. Their case scores ranged from 0.727 to 0.879. Over those 12
  with-plugin runs:

  | Grader | Failed | Of which split votes |
  | :- | :- | :- |
  | `example-one-rule` | 9 / 12 | 0 |
  | `example-plain-language` | 7 / 12 | 3 |
  | `example-concrete` | 6 / 12 | 4 |
  | `example-counter`, `example-steps` | 1 / 12 each | 1 each |
  | `example-titled`, `examples-under-rules` | 1 / 12 each | 0 |
  | `card-types`, `example-behaviour`, `no-gherkin`, `skill-used` | 0 / 12 | |

- **Steady failures:** on Sonnet, `example-one-rule` failed most runs, and its judge was unanimous every time. That
  points at the agent's output or the rubric, not at the judge. `example-plain-language` and `example-concrete`
  failed about half the runs. On the one Opus run they passed every time, so the model pin may have fixed them.
  One run is too few to say for sure.
- **Noise:** sporadic single failures, often on split votes, appear on `example-counter`, `example-steps`,
  `example-titled` and `examples-under-rules`. On `main`, run
  [48548125993](https://github.com/ibanFR/bdd-skills/actions/runs/48548125993) (aecee66, README-only, 4 graders)
  failed at 0.917 on one unanimous `examples-under-rules` failure in one run. That is the same kind of one-off.
  `main`'s four runs before it all passed.
- **Deterministic graders never failed:** `no-gherkin` and `skill-used` passed in all 45 with-plugin runs on the
  branch.
- **The plugin's effect held:** `Δ` stayed between +0.15 and +0.55 across the branch. It was +0.45 on the Opus run,
  with a baseline score of 0.485.

## How the score is computed (sourced, re-checked 2026-12-14)

- "A run's score is the fraction of its graders that passed, weighted if you set weights, and the case's score is the
  mean across its runs. A case passes when its score meets the `--threshold`, `1.0` by default."
  ([code.claude.com/docs/en/plugin-evals, "How a case is scored"](https://code.claude.com/docs/en/plugin-evals#how-a-case-is-scored))
- Runs default to 3: "One run of a non-deterministic agent tells you little, so each case runs three times by
  default." (same section). `claude plugin eval --help`: `--runs <n>  Override per-case runs (default: case.runs ?? 3)`.
- An `llm` grader passes when "A judge model votes PASS on the rubric in at least two of three votes"
  ([Grader types](https://code.claude.com/docs/en/plugin-evals#grader-types)). So each `llm` verdict is already a
  best-of-three.
- `--threshold <0..1>`, default `1.0`: "A case passes when its with-arm score is at least this. Any case below it makes
  the command exit 1" ([Command options](https://code.claude.com/docs/en/plugin-evals#command-options)).
  `claude plugin eval --help` (2.1.341): "Exit 1 if any case score is below this threshold (default: 1.0)".
- The threshold applies per case. Exit 0 means "every case scored at or above `--threshold` and nothing else failed
  the run" ([Run evals in CI](https://code.claude.com/docs/en/plugin-evals#run-evals-in-ci)).
- A run that ended on an API error "scores 0 with no grader results, and the command exits non-zero whatever the scores
  and `--threshold` are" ([Troubleshooting](https://code.claude.com/docs/en/plugin-evals#ended-on-an-api-error-and-scored-0-without-grading)).
- `result.json` also has `aggregates.overallPassRate` and `cases[].aggregates.passRate`. They aren't in the docs'
  JSON table. On every run above their value equals the share of perfect runs, such as 0.333 on 48877954627, but that
  meaning is inferred.

So a threshold below 1.0 sets how many failed verdicts a case can absorb, out of `graders × runs`. With 33 verdicts
the score steps by 1/33 ≈ 0.0303. Our arithmetic, not a sourced figure:

| Threshold | Failed verdicts allowed of 33 | Lowest passing score | Would 48877954627 (2 failed) pass? |
| :- | :- | :- | :- |
| 1.0 | 0 | 33/33 = 1.000 | no |
| 0.97 | 0 (32/33 = 0.9697 is below 0.97) | 1.000 | no |
| 0.96 or 0.95 | 1 | 32/33 = 0.970 | no |
| 0.93 or 0.92 | 2 | 31/33 = 0.939 | yes |
| 0.9 | 3 | 30/33 = 0.909 | yes |
| 0.85 | 4 | 29/33 = 0.879 | yes |
| 0.8 (docs' CI example) | 6 | 27/33 = 0.818 | yes |

For comparison, `main`'s 4 graders give 12 verdicts. There 0.9 allowed 1 failure and 0.8 allowed 2. Three failed
verdicts are enough for one grader to fail in every run, so any threshold at or below 0.909 lets a grader be broken
outright and still pass on this suite.

## What the docs recommend for CI (sourced, re-checked 2026-12-14)

- **No recommended threshold value.** The docs' CI example passes `--threshold 0.8` with
  `--model claude-sonnet-5 --judge-model claude-haiku-4-5`
  ([Run evals in CI](https://code.claude.com/docs/en/plugin-evals#run-evals-in-ci)). Troubleshooting says: "The default
  `--threshold` is 1.0, so the command exits 1 when any case scores below perfect. Set a threshold that matches the
  score you require." ([The run exits 1 but the results look fine](https://code.claude.com/docs/en/plugin-evals#the-run-exits-1-but-the-results-look-fine))
- **Pin both models**, "so scores are comparable over time". For `--model`: "Pin it in CI so a model rollout isn't
  mistaken for a plugin regression" (same section;
  [Command options](https://code.claude.com/docs/en/plugin-evals#command-options)). `--help` gives the judge default
  as `haiku`. PR #41 now does this.
- **Stable graders over a lower bar.** An `llm` grader's "answer can differ between runs, and it differs more the
  longer the text it has to read". The docs advise `regex` for long output and keeping `llm` graders "for short
  outputs, with rubrics written as concrete PASS and FAIL conditions". If a small judge marks correct answers wrong,
  "Re-run with `--judge-model sonnet`, and tighten the rubric"
  ([Choose graders that give a stable signal](https://code.claude.com/docs/en/plugin-evals#choose-graders-that-give-a-stable-signal)).
  Seven of this PR's nine `llm` graders judge "every example card" in a long Example Map, which is the long-text case
  the docs warn about.
- **Baseline means the no-plugin arm.** "The with-minus-without delta is reported but never changes the exit code"
  ([Run evals in CI](https://code.claude.com/docs/en/plugin-evals#run-evals-in-ci)). Neither the docs nor `--help`
  describe comparing against a recorded earlier result.
- **Cost.** "give quick every-change suites only graders that don't call a judge, use `--ablation none` where you
  don't need `Δ`" (same section).
- **Runs and flaky cases.** The docs give 3 runs as the default, allow 1 to 50, and don't say how many CI should use.
  They have no flaky-case or retry setting.

## Anthropic's general guidance (sourced)

From [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents),
Anthropic Engineering, published 2026-01-09, re-checked 2026-12-14:

- Capability evals "should start at a low pass rate". Regression evals "should have a nearly 100% pass rate".
- pass^k "measures the probability that all k trials succeed". With a 75% per-trial rate, "the probability of passing
  all three is (0.75)³ ≈ 42%". A threshold of 1.0 with 3 runs is a pass^3 gate on all 11 graders at once.
- "An eval at 100% tracks regressions but provides no signal for improvement."
- Model graders are "Non-deterministic" and need "calibration with human graders for accuracy".

From [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/define-success)
(carried over from the earlier pass, not re-fetched): criteria should be "Achievable", based on prior experiments, and
its examples set thresholds below perfect. It gives no threshold for agent or plugin evals.

From the installed skill-creator plugin (carried over from the earlier pass): it reports `pass_rate` as mean ± stddev
with a with-versus-without delta, flags high-variance evals as "possibly flaky", and gives no CI gate guidance.

## Recommendation for this repository

*This section is our recommendation, reasoned from the facts above. No source prescribes it.*

1. **Gate at `--threshold 0.95` for the 11-grader suite.** It absorbs one failed verdict of 33 (32/33 = 0.970), the
   kind of one-off failure seen on `main` at aecee66 and on the Sonnet runs. Two failures fail CI, so a grader that
   fails 2 of 3 runs, like `example-one-rule` on 48877954627, still turns CI red. This is the "nearly 100%" that
   Anthropic asks of a regression suite. Don't use 0.9 here: at 33 verdicts it lets one grader fail every run.
2. **Don't lower the bar to land this PR.** At 0.95 run 48877954627 still fails (0.939), and it should.
   `example-one-rule` is a steady failure: 9 of 12 on Sonnet with unanimous judges, and 2 of 3 on Opus. Either fix
   the rubric or skill until it passes reliably, or tag it apart as a capability eval and leave it out of the gating
   run until it graduates. A threshold of 0.92 or lower would pass this run only by hiding that grader.
3. **Measure the noise floor on the pinned models before trusting any value.** There is one post-pin run. Re-run
   d2dd95b a few times, or once with `--runs 5` or more, and count failures per grader. If the non-one-rule graders
   still fail more than once per 33 verdicts, tighten those rubrics, or try `--judge-model claude-sonnet-...` as the
   docs advise, before going below 0.95. At about 1.8 USD per Opus run with the baseline, `--runs 6` stays near the
   5 USD `--max-cost-usd` ceiling, so raise the ceiling if you add runs.
4. **Re-derive the threshold whenever the grader or run count changes.** Allowed failures are
   `floor((1 - threshold) × graders × runs)`. Keep the bar below one grader failing every run, which is
   `runs` failures. For 33 verdicts that means a threshold above 30/33 = 0.909.
5. **Optional: a per-grader majority gate.** The runner can't make one grader must-pass. A short `jq` step over
   `result.json` could fail the job when any grader fails 2 or more of a case's with-arm runs, or when
   `no-gherkin` or `skill-used` fails at all. With that step in place, the case threshold could relax to 0.9 safely.
   This is a custom extension. The docs describe no such option.
6. **Record the choice and fix the docs.** Write an ADR for the threshold, as ADR 0005 suggests. Update
   `site/_posts/2026-12-10-run-plugin-evals-in-ci.md`: the workflow listing at lines 273-281, the "passes 1.0" claim
   at line 399, and the "doesn't yet" pin note at lines 400-402. Name the threshold in `docs/agents/skills.md:23-24`.

## Not confirmed

- **The noise floor on the pinned models.** It rests on one CI run, 48877954627. Later Opus runs show that
  `example-concrete` and `example-plain-language` did not stop failing: run 49302238786 (3e42afc) failed both 2–1, and
  run 49360802350 (ef4593a) failed `example-plain-language` 2–1. Both ran before fb446a4 narrowed
  `example-plain-language` to formulation forms, so whether either still fails after it is unknown.
- **Why local and CI disagree on `example-one-rule`.** ADR 0005 reports 3 of 3 passes locally on Opus for the same
  skill content. CI failed it 2 of 3. I did not see that local run's result, so I can't tell whether it differed in
  settings, such as `--ablation none`, or was chance.
- **That 0.95 will be stable.** It is a reasoned figure from 15 runs, of which only one ran on the pinned models.
- **The meaning of `passRate` and `overallPassRate`.** These fields aren't documented. Reading them as the
  perfect-run share is inferred.
- **The platform "define success" page and the skill-creator notes.** They were carried over from the earlier pass
  without being re-fetched.
