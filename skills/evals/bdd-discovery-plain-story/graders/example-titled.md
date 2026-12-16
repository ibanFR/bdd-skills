---
type: llm
---

Judge only the example cards in the response: the numbered cards under each rule. Ignore everything else, such as
rules, questions, notes and new stories.

In your explanation, take the cards one at a time: quote each card's title, name the step it comes from, and give
that card PASS or FAIL with a one-line reason. Then give the verdict.

A card passes if it has a title in the style "The one where ...", in any letter case, and the title names the
situation the card starts in, without giving away its outcome. The title may use the steps' own names and values,
such as "The one where Ben's book is three days overdue" or "The one where Eli owes €12": those set the situation.

A card fails if:

- it has no title, or a title not in the "The one where ..." style;
- its title states or implies the outcome its last steps hold, such as "The one where Ben's renewal is refused",
  "The one where Ben gets two more weeks" or "The one where Eli can't renew".

A title that names the action, such as "The one where Ben renews on the due date", passes as long as it doesn't say
how the action turns out.

PASS if every card passes. FAIL if any card fails.
