---
type: llm
---

Judge every example card in the response. Judge behaviour, not wording.

PASS if every example is told in three to six short steps, in order: the context, the state before anything happens;
the action, the event that triggers the behaviour, such as what a person does or an input from another system or a
scheduled job; and the outcome, the state afterwards, with enough detail to check. An outcome left open and pointed
at a question card counts as an outcome: an example with no agreed outcome is a gap the map makes visible.

FAIL if any example has fewer than three or more than six steps, is one run-on sentence, or leaves out the context
or the action, or leaves out the outcome without pointing at a question.
