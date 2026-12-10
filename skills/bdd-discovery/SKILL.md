---
name: bdd-discovery
description: Use before writing Gherkin when exploring a story's behaviour, rules, examples, questions, scope, or readiness with stakeholders
---

# BDD Discovery

Discovery is the conversation before formulation. Use it to build
shared understanding of a story: the rules, examples, questions, and
scope boundaries that matter.

Writing or refining Gherkin belongs to the formulation step that follows.

## Example Mapping

Map one story with the Three Amigos: product, development and testing.
Keep it small, low-tech and time-boxed.

Cards:

- **Story** (yellow): the work under discussion.
- **Rules** (blue): one aspect of the behaviour each, in general terms.
  Read [`references/rules.md`](references/rules.md) before drafting them.
- **Examples** (green): concrete cases that illustrate one rule.
  Read [`references/examples.md`](references/examples.md) before inventing them.
- **Questions** (red): unknowns, open decisions, contradictions or assumptions.
  Read [`references/questions.md`](references/questions.md) before recording them.
- **New stories** (yellow): behaviour discovered but sliced out of scope.
  Read [`references/slicing.md`](references/slicing.md) before slicing.

```markdown
# Example map: <story title>

**Story:** <story>

## Rule 1: <rule>
1.1 **The one where <situation>**
  - <steps>

## Questions
1. <question> *Owner: <who answers it>*

## New stories
- <new story>
```

## How to Run It

1. Read the spec (problem statement, solution and user stories: the
   parent issue's, else the story's own) and draft rules from it.
2. Walk each rule and invent concrete examples that test whether it is
   stated correctly.
3. Put each example under the rule it spotlights:
   1. Name the behaviour the example's outcome turns on.
   2. When an existing rule states that behaviour, put the example
      under it.
   3. Otherwise draft a rule that states that behaviour, and put the
      example under that new rule.
4. Capture uncertainty as questions, in their own section; do not solve
   everything in the session.
5. Capture tangents or large discoveries as new stories.
6. Check the map: every rule against every check in `rules.md`, every
   example against every check in `examples.md`. Fix, split or move each
   card that fails. Done when every card passes every check.

## Discovery Habits

- **Use domain language, not implementation details**: the project
  glossary's terms, else the stakeholders' words.
- **Follow with a workaround**: once the questions are recorded, read
  [`references/habit-follow-with-workaround.md`](references/habit-follow-with-workaround.md).
- **Split an example that illustrates several rules**: walk every example through
  [`references/habit-split-example.md`](references/habit-split-example.md).

## Reading the Map

- Many red cards: too much uncertainty; research or invite the right person.
- Many unrelated blue cards: propose slicing.
- Many green cards under one rule: the rule may hide smaller rules.
- New story cards: useful scope control, not failure.

## Ready for Formulation?

Move to formulation (writing Gherkin) when:

- The team agrees what problem the story solves.
- Key rules are visible.
- Risky or unclear rules have concrete examples.
- Open questions are captured and owned.
- Out-of-scope behaviour is sliced away.
