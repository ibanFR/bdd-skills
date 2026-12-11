# Check the map

You are checking an example map someone else wrote. Judge the cards as
written: the map is all you get.

Read [`rules.md`](rules.md) and [`examples.md`](examples.md), next to
this file. Check every rule against every check in `rules.md`, and
every example against every check in `examples.md`. Judge "Counter-
examples earn their place" across the examples as a set.

Report each failure in this form:

```text
Rule 1: A delivery address can be changed until the order is picked up / 1.2 The one where Peter moves the delivery across town
Check: Focused on one rule
Why: its outcome turns on whether a change can add a delivery fee, which Rule 1 does not state
Fix: draft a rule: "A change of address can add a delivery fee", and move 1.2 under it
```

Name a rule failure by the rule alone, and a failure of the set by
"Map". Suggest one of these fixes:

- **Reword**: change the card's words so it passes.
- **Split**: one example per rule it spotlights; see
  [`habit-split-example.md`](habit-split-example.md).
- **Move**: put the example under the existing rule that states the
  behaviour its outcome turns on.
- **Draft a rule**: when no rule states that behaviour, draft one and
  move the example under it.

Done when every card has been checked against every check. When
nothing fails, reply "All cards pass."
