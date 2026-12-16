---
type: llm
---

Judge only the example cards in the response: the numbered cards under each rule. Ignore everything else, such as
rules, questions, notes and new stories.

Read each card against the rule it sits under, and only that rule. The details that rule turns on are the ones that
decide its outcome, such as the dates under a due-date rule or the amounts under a fines rule.

FAIL if any card gives a detail its own rule turns on as a stand-in instead of the actual value:

- a generic person or thing, such as "a user" or "some book";
- an unstated count, amount or period, such as "X days" or "a small fine";
- a vague date, such as "a date in the past";
- a value described by its effect instead of stated, such as "on a day that makes it due on 1 January".

Otherwise PASS. A card passes when it leaves out, or states in general terms, a detail that only another rule turns
on, such as today's date on a card under a renewal-limit rule.
