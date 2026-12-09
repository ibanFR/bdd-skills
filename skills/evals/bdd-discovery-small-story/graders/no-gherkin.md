---
type: regex
pattern: '^\s*(Feature|Scenario|Scenario Outline|Scenario Template):|```\s*(gherkin|feature|cucumber)|^\s*(?:[-*]\s+)?Given\s[\s\S]*?^\s*(?:[-*]\s+)?Then\s'
flags: mi
match: not_contains
---

Discovery stays separate from formulation: the response writes no Gherkin feature, scenario, Gherkin code block or
Given/When/Then steps.
