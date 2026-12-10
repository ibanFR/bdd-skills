---
type: regex
pattern: '^\s*(Feature|Background|Scenario|Scenario Outline|Scenario Template):|```\s*([Gg]herkin|[Ff]eature|[Cc]ucumber)|^[ \t]*(?:[-*][ \t]+|\d+[.)][ \t]+)?(?:\*\*|__)?Given\b[^\n]*(?:\n[ \t]*\S[^\n]*){0,3}?\n[ \t]*(?:[-*][ \t]+|\d+[.)][ \t]+)?(?:\*\*|__)?Then\b|\bGiven\b[^\n]*\bWhen\b[^\n]*\bThen\b'
flags: m
match: not_contains
---

Discovery stays separate from formulation: the response writes no Gherkin feature, scenario, Gherkin code block or
Given/When/Then steps.
