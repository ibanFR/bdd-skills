---
title: <skill-name>
layout: default
parent: Reference
nav_order: <next number, below the Glossary's 100>
---

{%- comment -%}
  Template for a skill reference page. Copy it to reference/skills/<skill-name>.md and fill every section in this
  order, so readers find things in the same place on every skill page. Write for the people choosing and running the
  skill, not for the agent. Every fact must match the skill's SKILL.md: copy the checklist bullets verbatim from it,
  and name only inputs the skill itself names. In "Cards it produces", link each card to the glossary and give a
  short gist in Holds: the glossary defines the term, so don't restate its definition. Drop the checklist section only
  when the skill has none. Jekyll does not build this folder.
{%- endcomment -%}

# <skill-name>
{: .no_toc }

<One sentence: what the skill helps you do.>
{: .fs-6 .fw-300 }

1. TOC
{:toc}

## Purpose

<What the skill does and the outcome it gets you. Link glossary terms.> To run it, see
[<how-to title>]({{ site.baseurl }}/how-to/<how-to-slug>/). For why, see
[<explanation title>]({{ site.baseurl }}/explanation/<explanation-slug>/).

## When to use it

- <Situation.>

<When not to use it, and what to use instead, linking it: [<alternative>](<link>).>

## What it reads

| Input | Where it comes from |
|---|---|
| <Input> | <File, issue or conversation it reads, and the fallback when missing> |

## Cards it produces

| Card | Colour | Holds |
|---|---|---|
| <Card> | <Card colour> | <A short gist. The card name links to the glossary, which defines it: don't restate the definition> |

### Checks per card

<Optional: the checks the skill's references apply to each card, and when a card passes.>

## Reading the map

<Optional: the signals the skill reads from the finished output, and what each suggests.>

## <Checklist name, as the glossary defines it, e.g. Ready for formulation>

- <Check.>

## The skill's instructions

Read exactly what your agent is told in
[`skills/<skill-name>/SKILL.md`]({{ site.repository }}/blob/main/skills/<skill-name>/SKILL.md).
