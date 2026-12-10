---
type: llm
---

Judge every example card in the response. Judge behaviour, not wording.

PASS if every example has a short title the team could refer to it by, naming the situation the example starts in,
in the style of a TV episode title such as "The one where ...". A title may mention a detail of that situation, such as
a state, a date or an amount.

FAIL if any example has no title, or if a title gives away the outcome: what the system does in response, such as
accepting or refusing the request. A state the actor is already in, such as owing fines or having used every renewal,
is part of the situation, not the outcome.
