---
type: llm
---

Judge every example card in the response by comparing its title with its own steps.

PASS if every example has a title in the style "The one where ...", taken from the situation its opening steps set up.

FAIL if any example has no title, or if a title states the outcome its last step holds, such as the request being
accepted or refused.
