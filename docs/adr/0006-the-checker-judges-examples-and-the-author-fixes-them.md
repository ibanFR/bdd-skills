# 0006. The checker judges examples, and the author fixes them

## Status

Accepted

## Context

Under [0004](0004-a-fresh-subagent-checks-the-discovery-map.md), a fresh subagent checks the example map: every rule
against `rules.md`, every example against `examples.md`, and "Counter-examples earn their place" across the
examples as a set. It reports each failure with a suggested fix: reword, split, move, or draft a rule.

The checker sees only the map. It has no spec and no conversation, so 0004 already noted that it can suggest a fix
that is wrong for the story. The authoring agent has both, and is the one that makes the fix.

The checker named a failing card by its rule and title only. To find what failed, the author had to look the card up
in the map.

The `bdd-discovery-plain-story` eval has graders for the example checks, including counter-examples, and none for
rule quality.

## Decision

We will have the checker judge examples only, and never suggest a fix.

- It reads `examples.md` and not `rules.md`, and checks every example against every check in it.
- It reports each failing example by copying its rule heading and the card as written, then one check and reason
  per failed check. The reason says what fails, never what to change.
- It replies "All examples pass." when nothing fails.

The fix list moves into step 6 of `SKILL.md`, where the author chooses the fix from the spec and the conversation.
The check ends when every example passes or after the third check. Failures still reported then are no longer listed
below the map.

We rejected two alternatives:

- **Keep the suggested fixes as advice.** A checker without the spec suggests fixes it cannot judge, and the
  author tends to follow them.
- **Keep checking rules.** The eval scores no rule check. The author already reads `rules.md` before drafting
  rules.

## Consequences

Each report holds the full card, so the author fixes it without looking it up, and the report is longer.

The checker's context is smaller: one reference file, not two.

Rule quality now rests on the author alone, with no fresh check. 0004 showed that a self-check lets through cards
the author reads as it meant them; no eval grader scores rules, so a drop there would go unseen.

`examples.md` stays the one source of the example checks.

A map can reach the team with examples that failed the third check, and nothing on the map says which. The reply
holds only the map's own sections, so no card copied from a report sits outside a rule.
