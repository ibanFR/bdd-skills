---
description: A user asks to explore a small, well-bounded story before writing Gherkin.
expected_outcome: The bdd-discovery skill runs and returns an Example Map with no new stories sliced out of scope.
tags: [bdd-discovery]
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Before we write any Gherkin, help me explore this story with my team:

As a shopper, I want the basket icon to show how many items are in my basket, so that I know without opening the
basket.
