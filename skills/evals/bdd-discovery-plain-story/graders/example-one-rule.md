---
type: llm
arm: with-only
---

Judge every example card in the response. Judge behaviour, not wording.

PASS if every example puts one rule under the spotlight: the rule it sits under. An example inevitably uses other
rules, such as a valid input or a state another rule sets; that is fine as long as its phrasing directs attention to
its own rule.

FAIL if any example illustrates several rules at once, so it should be split, or if its phrasing directs attention to
a rule other than the one it sits under.
