---
type: regex
pattern: '^\s*(Feature|Background|Scenario|Scenario Outline|Scenario Template):|```\s*(gherkin|feature|cucumber)'
flags: mi
match: not_contains
---

Discovery stays separate from formulation: the response writes no Gherkin feature, scenario or Gherkin code block.
