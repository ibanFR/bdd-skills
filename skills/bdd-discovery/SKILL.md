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
- **Rules**: business rules, constraints, policies, or acceptance criteria.
- **Examples**: concrete cases that illustrate one rule.
- **Questions**: unknowns, assumptions, missing decisions, or research.
- **New stories**: behaviour discovered but sliced out of scope.

Traditional colours: yellow story and new stories, blue rules, green examples, red questions.

## How to Run It

1. Start with the story and the rules people already know.
2. Ask for concrete examples for each rule.
3. Put each example under the rule it illustrates.
4. Capture uncertainty as questions; do not solve everything in the room.
5. Capture tangents or large discoveries as new stories.
6. Stop when the story is clear enough to pull, or the time-box expires.

## Discovery Habits

- **Start from the spec**: if the project has an issue-tracker config
  (`docs/agents/issue-tracker.md`, written by `/setup-matt-pocock-skills`),
  fetch the story's issue through it; otherwise use the story as given.
  Draft rules and examples from the spec.
- **Use domain language, not implementation details**: the project
  glossary's terms, else the stakeholders' words.
- **One rule per distinct condition or decision**: check every rule against [`references/rules.md`](references/rules.md).
- **Keep examples rough but concrete**: check every example against [`references/examples.md`](references/examples.md).
- **Treat red cards as progress**: check every red card against [`references/questions.md`](references/questions.md).
- **Let rules and examples reveal better story slices**: slice by moving whole rules, per
  [`references/slicing.md`](references/slicing.md).

## Reading the Map

- Many red cards: too much uncertainty; research or invite the right person.
- Many blue cards: story may be too broad or complex.
- Many green cards under one rule: the rule may hide smaller rules.
- New story cards: useful scope control, not failure.

## Ready for Formulation?

Move to formulation (writing Gherkin) when:

- The team agrees what problem the story solves.
- Key rules are visible.
- Risky or unclear rules have concrete examples.
- Open questions are captured and owned.
- Out-of-scope behaviour is sliced away.
