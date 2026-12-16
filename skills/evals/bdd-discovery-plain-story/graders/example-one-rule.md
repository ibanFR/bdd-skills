---
type: llm
arm: with-only
---

Judge only the example cards in the response: the numbered cards under each rule. Ignore everything else, such as
rules, questions, notes and new stories. Judge behaviour, not wording.

In your explanation, take the cards one at a time: name the rule the card sits under, quote its outcome, say which
rule decides each part of that outcome, and give the card PASS or FAIL with a one-line reason. Then give the verdict.

A card passes if it puts the rule it sits under in the spotlight. Its context may use states or inputs other rules
set, such as a valid address or an order state, as long as its phrasing keeps attention on its own rule. Its
outcome shows what its own rule decides and stops there, such as "The change is refused". An outcome left open and
pointed at a question card passes.

A card fails if it illustrates several rules at once, so it should be split, or if its phrasing directs attention to
another rule. It also fails if its outcome shows what another rule decides, such as a new delivery fee under an
address-change rule, or adds a behaviour no rule states, such as a reason, message or notification: "The change is
refused and Peter is told to call the restaurant" fails unless a rule states that message.

PASS if every card passes. FAIL if any card fails.
