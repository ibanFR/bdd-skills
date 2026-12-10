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

Map one story with the Three Amigos: product, development, and testing.
Keep it small, low-tech, and time-boxed.

Cards:

- **Story**: the work under discussion.
- **Rules**: one aspect of the story's behaviour each, stated in general terms.
- **Examples**: concrete cases that illustrate one rule.
- **Questions**: unknowns, open decisions, contradictions, or assumptions.
- **New stories**: behaviour discovered but sliced out of scope.

Traditional colours: yellow story and new stories, blue rules, green examples, red questions.

## How to Run It

1. Read the spec (problem statement, solution and user stories: the
   parent issue's, else the story's own) and draft rules from it.
2. Walk each rule and invent concrete examples that test whether it is
   stated correctly.
3. Put each example under the rule it illustrates.
4. Capture uncertainty as questions; do not solve everything in the session.
5. Capture tangents or large discoveries as new stories.
6. Done when no rule, example or question fails its checks under Discovery Habits.

## Discovery Habits

- **Use domain language, not implementation details**: the project
  glossary's terms, else the stakeholders' words.
- **One rule per distinct condition or decision**: check every rule against [`references/rules.md`](references/rules.md).
- **Keep examples rough but concrete**: check every example against [`references/examples.md`](references/examples.md).
- **Treat red cards as progress**: check every red card against [`references/questions.md`](references/questions.md).
- **Follow a parked question with a workaround**: ask for a temporary one, and record it as an example in its
  rule's section, naming the question it stands in for, so the behaviour stays on the map while the question is
  parked.

## Reading the Map

- Many red cards: too much uncertainty; research or invite the right person.
- Many unrelated blue cards: propose slicing, per [`references/slicing.md`](references/slicing.md).
- Many green cards under one rule: the rule may hide smaller rules.
- New story cards: useful scope control, not failure.

## Ready for Formulation?

Move to formulation (writing Gherkin) when:

- The team agrees what problem the story solves.
- Key rules are visible.
- Risky or unclear rules have concrete examples.
- Open questions are captured and owned.
- Out-of-scope behaviour is sliced away.
