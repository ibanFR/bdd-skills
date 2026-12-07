---
title: bdd-discovery
layout: default
parent: Reference
nav_order: 1
---

# bdd-discovery
{: .no_toc }

Explore a story's behaviour with Example Mapping before anyone writes Gherkin.
{: .fs-6 .fw-300 }

1. TOC
{:toc}

## Purpose

[Discovery]({{ site.baseurl }}/reference/glossary/#discovery) builds shared understanding of one story: the rules it
follows, concrete examples of each rule, the questions nobody can answer yet, and the behaviour that belongs in
another story. The skill runs that conversation as
[Example Mapping]({{ site.baseurl }}/reference/glossary/#example-mapping), with your agent drafting cards and the
[Three Amigos]({{ site.baseurl }}/reference/glossary/#three-amigos) checking them.

## When to use it

- Before writing or refining Gherkin for a story.
- When a ticket's acceptance criteria describe implementation and you want the business rules back.
- When a story feels too big, or nobody agrees what done means.

Don't use it to write scenarios. That is [formulation]({{ site.baseurl }}/reference/glossary/#formulation), the step
after.

## What it reads

| Input | Where it comes from |
|---|---|
| Spec | The parent issue's problem statement, solution and user stories; else the story's own description |
| Glossary | `GLOSSARY.md` at your repository root, if present; else your stakeholders' words |

## Cards it produces

| Card | Colour | Holds |
|---|---|---|
| [Story]({{ site.baseurl }}/reference/glossary/#story) | Yellow | The work under discussion |
| [Rule]({{ site.baseurl }}/reference/glossary/#rule) | Blue | One aspect of the story's behaviour |
| [Example]({{ site.baseurl }}/reference/glossary/#example) | Green | One concrete situation illustrating one rule, including [counter-examples]({{ site.baseurl }}/reference/glossary/#counter-example) |
| [Question]({{ site.baseurl }}/reference/glossary/#question) | Red | An unknown or missing decision, parked for an owner, or an [assumption]({{ site.baseurl }}/reference/glossary/#assumption) to confirm |
| [New story]({{ site.baseurl }}/reference/glossary/#new-story) | Yellow | Behaviour moved out of scope, with its whole rules and examples |

## Ready for formulation

A story is [ready for formulation]({{ site.baseurl }}/reference/glossary/#ready-for-formulation) when:

- The team agrees what problem the story solves.
- Key rules are visible.
- Risky or unclear rules have concrete examples.
- Open questions are captured and owned.
- Out-of-scope behaviour is sliced away.

## The skill's instructions

Read exactly what your agent is told in
[`skills/bdd-discovery/SKILL.md`]({{ site.repository }}/blob/main/skills/bdd-discovery/SKILL.md) and the references
it loads from [`skills/bdd-discovery/references/`]({{ site.repository }}/tree/main/skills/bdd-discovery/references).
