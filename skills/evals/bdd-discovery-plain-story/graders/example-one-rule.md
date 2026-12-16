---
type: llm
arm: with-only
---

Judge only the example cards in the response: the numbered cards under each rule. Ignore everything else, such as
rules, questions, notes and new stories. Judge behaviour, not wording.

In your explanation, take the cards one at a time: name the rule the card sits under, quote its outcome, say which
rule decides each part of that outcome, and give that card PASS or FAIL with a one-line reason. Then give the verdict.

A card passes if it puts the rule it sits under in the spotlight:

- Its context may use states or inputs other rules set, such as a valid card or a book that isn't reserved, as long
  as its phrasing keeps attention on its own rule.
- Its outcome shows what its own rule decides and stops there, such as "The renewal is refused" under a rule that
  reserved books can't be renewed.
- An outcome left open and pointed at a question card passes.

A card fails if:

- it tests several rules at once, so it should be split, such as a book that is both reserved and overdue where each
  would refuse the renewal on its own;
- its phrasing directs attention to a rule other than the one it sits under;
- its outcome also shows what another rule decides, such as "The renewal is accepted and the new due date is 24
  March" under the reserved-book rule, when the loan period is another rule's;
- its outcome adds a behaviour no rule states, such as a reason, message, email or notification: "The renewal is
  refused and Ben is told the book is reserved" fails unless a rule states that message.

PASS if every card passes. FAIL if any card fails.
