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
[Example Mapping]({{ site.baseurl }}/reference/glossary/#example-mapping): your agent drafts the first rules from the spec,
and the [Three Amigos]({{ site.baseurl }}/reference/glossary/#three-amigos) (product, development and testing) map the story
together. To run it, see [Run discovery on a story]({{ site.baseurl }}/how-to/run-discovery-on-a-story/). For why it comes
first, see [Why discovery comes before formulation]({{ site.baseurl }}/explanation/why-discovery-comes-before-formulation/).

## When to use it

- Before writing Gherkin for a story.
- When a story's description lists what to build and you want the rules behind it back.
- When a story feels too big, or nobody agrees what done means.

Don't use it to write scenarios. That is [formulation]({{ site.baseurl }}/reference/glossary/#formulation), the step
after, and it starts once the story is [ready for formulation](#ready-for-formulation).

## What it reads

| Input | Where it comes from |
|---|---|
| Spec | The parent issue's problem statement, solution and user stories; else the story's own description |
| Glossary | Your project's glossary, if it has one; else your stakeholders' words. See [Prepare the inputs]({{ site.baseurl }}/how-to/run-discovery-on-a-story/#prepare-the-inputs) |

## Cards it produces

| Card | Colour | Holds |
|---|---|---|
| [Story]({{ site.baseurl }}/reference/glossary/#story) | Yellow | The work under discussion |
| [Rule]({{ site.baseurl }}/reference/glossary/#rule) | Blue | One aspect of the story's behaviour |
| [Example]({{ site.baseurl }}/reference/glossary/#example) | Green | One concrete situation illustrating one rule, including [counter-examples]({{ site.baseurl }}/reference/glossary/#counter-example) |
| [Question]({{ site.baseurl }}/reference/glossary/#question) | Red | An unknown, missing decision, contradiction or research task that nobody in the session can settle, parked for an owner |
| [Assumption]({{ site.baseurl }}/reference/glossary/#assumption) | Red | A question the team proceeds on as if answered, kept visible until someone confirms it |
| [New story]({{ site.baseurl }}/reference/glossary/#new-story) | Yellow | Behaviour moved out of scope, with its whole rules and examples |

## Ready for formulation

A story is [ready for formulation]({{ site.baseurl }}/reference/glossary/#ready-for-formulation) when it passes the skill's
checklist:

- The team agrees what problem the story solves.
- Key rules are visible.
- Risky or unclear rules have concrete examples.
- Open questions are captured and owned.
- Out-of-scope behaviour is sliced away.

## The skill's instructions

Read exactly what your agent is told in
[`skills/bdd-discovery/SKILL.md`]({{ site.repository }}/blob/main/skills/bdd-discovery/SKILL.md) and the references
it loads from [`skills/bdd-discovery/references/`]({{ site.repository }}/tree/main/skills/bdd-discovery/references).
