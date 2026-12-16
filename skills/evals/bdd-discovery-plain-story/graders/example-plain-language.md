---
type: llm
---

Judge only the example cards in the response: the numbered cards under each rule. Ignore everything else, such as
rules, questions, notes and new stories.

FAIL if any example card is written in a formulation form: Given, When, Then, And or But as step keywords, a Gherkin
Scenario or Scenario Outline, code or pseudo-code, or a data table.

Otherwise PASS. A card of plain sentences passes however it is worded and however long its sentences are, including
dates, amounts, names, titles, quotes, bold or italic text, and notes such as "(see Q1)".
