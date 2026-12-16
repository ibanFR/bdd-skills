---
type: llm
---

Judge only the example cards in the response: the numbered cards under each rule. Ignore everything else, such as
rules, questions, notes and new stories.

In your explanation, take the cards one at a time: quote the card's title, say which of its steps the title comes
from, and give the card PASS or FAIL with a one-line reason. Then give the verdict.

A card passes if its title is in the style "The one where ..." and is taken from the situation the card starts in,
in the steps' own terms, such as "The one where the order is still being prepared".

A card fails if it has no title, or if its title gives away the outcome its last steps hold, such as "The one where
the change is refused".

PASS if every card passes. FAIL if any card fails.
