---
title: <skill-name>
layout: default
parent: Reference
nav_order: <next number, below the Glossary's 100>
---

{%- comment -%}
  Template for a skill reference page. Copy it to reference/skills/<skill-name>.md and fill every section in this
  order, so readers find things in the same place on every skill page. Write for the people choosing and running the
  skill, not for the agent. Drop the checklist section only when the skill has none. Jekyll does not build this
  folder.
{%- endcomment -%}

# <skill-name>
{: .no_toc }

<One sentence: what the skill helps you do.>
{: .fs-6 .fw-300 }

1. TOC
{:toc}

## Purpose

<What the skill does and the outcome it gets you. Link glossary terms.>

## When to use it

- <Situation.>

<When not to use it, and what to use instead.>

## What it reads

| Input | Where it comes from |
|---|---|
| <Input> | <File, issue or conversation it reads, and the fallback when missing> |

## Cards it produces

| Card | Colour | Holds |
|---|---|---|
| <Card> | <Card colour> | <What it holds> |

## <Checklist name, as the glossary defines it, e.g. Ready for formulation>

- <Check.>

## The skill's instructions

Read exactly what your agent is told in
[`skills/<skill-name>/SKILL.md`]({{ site.repository }}/blob/main/skills/<skill-name>/SKILL.md).
