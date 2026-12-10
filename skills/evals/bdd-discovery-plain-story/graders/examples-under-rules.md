---
type: llm
---

Judge the layout of the map, not the wording or quality of its cards.

The map is markdown. A rule's section is the rule and the example cards nested beneath it. It ends at the next rule or
at the first section that is not a rule, such as questions, new stories or closing notes.

PASS if every example card sits in a rule's section, so a reader can tell which rule it belongs to.

FAIL if the examples are listed apart from the rules, such as in one list for the whole story, or if any example card
sits in a section that is not a rule's, such as among the questions.

Example cards are the concrete cases on the map, including a workaround recorded as a card. Questions, assumptions,
new stories and advice around the map are not example cards, even when the advice quotes a sample case.
