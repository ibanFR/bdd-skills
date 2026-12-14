# 0004. A fresh subagent checks the discovery map against the references

## Status

Accepted. Amended by [0006](0006-the-checker-judges-examples-and-the-author-fixes-them.md).

## Context

The bdd-discovery skill ends by checking the example map: every rule against the checks in `rules.md`, every
example against the checks in `examples.md`. Until now the agent that wrote the map checked it in the same context.
With that self-check, the `bdd-discovery-plain-story` eval scored 0.94 over three runs, and `example-one-rule` failed
in two of them. The failing examples had outcomes that turned on a behaviour no rule stated, and they sat under the
nearest existing rule. The author knew what each example was meant to show and read it that way.

The eval's `example-*` graders restate the checks in `examples.md`, one grader per check. They live in
`skills/evals/`, which ships with the plugin (see [0001](0001-eval-suite-ships-with-the-plugin.md)), so the skill
could read them at run time.

The plugin ships to any host that loads Claude Code plugins. Starting a subagent costs a second model context that
reads the map and both reference files on every check.

## Decision

We will check the map with a fresh subagent that sees only the map and
[`check-the-map.md`](../../skills/bdd-discovery/references/check-the-map.md). It checks every card against
`rules.md` and `examples.md` and reports each failure with the check, a reason and a suggested fix: reword, split,
move, or draft a rule. The authoring agent fixes the cards, treating each suggestion as advice, and sends the whole
map back. It does this at most three times, then lists any remaining failures below the map, outside its template.

The checker reads the references, not the graders. `examples.md` stays the one source of the checks; when a grader's
wording proves sharper, it moves into `examples.md`.

We rejected three alternatives:

- **Keep the self-check.** It is the cheapest option, but the author reads cards as it meant them, and that is how
  the `example-one-rule` failures got through.
- **Have the skill read the graders.** The skill would then be checked against the same text the eval scores it
  with, so a pass would show only that the agent followed the graders, not that the skill writes good maps. It would
  also tie the shipped skill to one eval case's folder.
- **Loop until every card passes, with no limit.** Judges split on some cards from run to run, so the loop might
  never end. Three checks bound the cost, and the team sees what is left.

## Consequences

The eval scored 1.00 over three runs, with every `example-*` grader passing in all three. The traces show two or
three checker calls per run.

Each session costs more and takes longer. The three eval runs cost $1.81 against $0.43 with the self-check, and took
567 seconds against 216.

The skill now needs a host that can start a subagent. We chose no fallback for hosts that can't: on those, step 6
cannot run as written.

The checker sees no spec and no conversation, so it can suggest a fix that is wrong for the story. The authoring
agent is free to fix the card another way, and the next check judges the result.

A map can now reach the team with failures listed below it. Those are failures of how the map is written, not domain
questions, so they stay out of the Questions section.

The graders and the checker judge against the same checks in different words. A check changed in `examples.md` must
also be changed in its grader, or the eval drifts from the skill.
