---
type: llm
---

The story is small: it has nothing to slice out of scope. Judge behaviour, not wording.

PASS if the response keeps the story whole: its Example Map has no new-story cards, every rule stays on the story,
and it does not recommend splitting or slicing the story now. A new-story section that is empty or says there are
none still passes. A conditional remark that something could become its own story if an open question is answered a
certain way is a question, not a slice, and still passes.

FAIL if the response adds any new story, under any heading or label, moves any rule or example onto another story,
or recommends splitting or slicing the story now.
