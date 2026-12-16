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

[Discovery]({{ site.baseurl }}/reference/glossary/#discovery) is the conversation before
[formulation]({{ site.baseurl }}/reference/glossary/#formulation). The skill runs it on one story as
[Example Mapping]({{ site.baseurl }}/reference/glossary/#example-mapping). The
[Three Amigos]({{ site.baseurl }}/reference/glossary/#three-amigos), product, development and testing, map the story
together. The Three Amigos build shared understanding of its rules, examples, questions and scope boundaries.

The agent drafts the first rules from the spec. It then invents examples to test them. The session is kept small,
low-tech and time-boxed. The skill sets no duration. Writing Gherkin is not part of the skill.

To run it, see [Run discovery on a story]({{ site.baseurl }}/how-to/run-discovery-on-a-story/). For why, see
[Why discovery comes before formulation]({{ site.baseurl }}/explanation/why-discovery-comes-before-formulation/).

## When to use it

- Before writing Gherkin for a story.
- To explore a story's behaviour, rules, examples, questions, scope, or whether it is
  [ready for formulation](#ready-for-formulation), with stakeholders.
- When a story is too big: move whole rules, with their examples, onto new stories.

Don't use it to write Gherkin. That is [formulation]({{ site.baseurl }}/reference/glossary/#formulation), the step after.
Formulation starts once the story is [ready for formulation](#ready-for-formulation).

## What it reads

| Input | Where it comes from |
|---|---|
| Spec | The parent issue's problem statement, solution and user stories. Else the story's own problem statement, solution and user stories. |
| Domain terms | The project glossary's terms. Else the stakeholders' words. |

The skill names no glossary file or location. For a typical setup, see
[Prepare the inputs]({{ site.baseurl }}/how-to/run-discovery-on-a-story/#prepare-the-inputs).

## Cards it produces

| Card | Colour | Holds |
|---|---|---|
| [Story]({{ site.baseurl }}/reference/glossary/#story) | Yellow | What the session maps |
| [Rule]({{ site.baseurl }}/reference/glossary/#rule) | Blue | Behaviour stated in general terms |
| [Example]({{ site.baseurl }}/reference/glossary/#example) | Green | How a rule plays out in one case. Includes [counter-examples]({{ site.baseurl }}/reference/glossary/#counter-example) |
| [Question]({{ site.baseurl }}/reference/glossary/#question) | Red | What the team still has to find out. Includes [assumptions]({{ site.baseurl }}/reference/glossary/#assumption), labelled "Assumption: …" |
| [New story]({{ site.baseurl }}/reference/glossary/#new-story) | Yellow | Behaviour sliced out of scope |

The colours are the skill's traditional colours.

### Checks per card

The agent reads these checks before drafting each kind of card. A Rule or Example passes only when it meets every
check. A Question passes when it meets at least one. Once the map is drafted, a fresh subagent checks every example
against them, up to three times; rules and questions get no check after drafting. Story and New story have no check
in the skill.

| Card | Passes when | Check | Test |
|---|---|---|---|
| Rule | every check | Declarative | One plain sentence in the present tense |
| Rule | every check | Atomic | One rule per distinct condition or decision. A rule bundling two independent decisions is two rules |
| Rule | every check | Abstract | A general statement, not a concrete case |
| Rule | every check | Implementation-free | Names no table, endpoint or screen widget |
| Rule | every check | Scopes the story | Draws a line the story title leaves open |
| Example | every check | Plain language | The team's own words. Given/When/Then belongs to formulation |
| Example | every check | Titled | Named like a *Friends* episode. The title names the situation only |
| Example | every check | Context, action, outcome | Three to six short steps: the state before, the event that triggers the behaviour, and the state after |
| Example | every check | Focused on one rule | Puts one rule under the spotlight and holds only the details it needs. An example illustrating several rules is split |
| Example | every check | Concrete | Unambiguous against its rule: actual values, stated outright, where the rule turns on them, such as named personas, addresses, states, amounts, dates |
| Example | every check | About behaviour | Says "option" or "property", not "button", "dropdown" or "modal" |
| Example | every check | Counter-examples earn their place | Edge cases that change the design are worth a card |
| Question | at least one check | Names an unknown | A fact the story depends on that nobody in the session knows, such as "What is the carrier's parcel limit?" |
| Question | at least one check | Names an open decision | One the story does not make |
| Question | at least one check | Flags a contradiction | Between the description and a comment, or a prior decision |
| Question | at least one check | Labels an assumption | Written as "Assumption: …" |

## Reading the map

| On the map | The skill reads it as |
|---|---|
| Many Question cards | Too much uncertainty. Research, or invite the right person |
| Many unrelated Rule cards ([slicing reference]({{ site.repository }}/blob/main/skills/bdd-discovery/references/slicing.md)) | Propose slicing. Eight or more unrelated rules is the size signal |
| Many Example cards under one rule | The rule may hide smaller rules |
| New story cards | Useful scope control, not failure |

No count is given for the other signals.

## Ready for formulation

Move to formulation (writing Gherkin) when:

- The team agrees what problem the story solves.
- Key rules are visible.
- Risky or unclear rules have concrete examples.
- Open questions are captured and owned.
- Out-of-scope behaviour is sliced away.

## The skill's instructions

Read exactly what your agent is told in
[`skills/bdd-discovery/SKILL.md`]({{ site.repository }}/blob/main/skills/bdd-discovery/SKILL.md) and the references
it loads from [`skills/bdd-discovery/references/`]({{ site.repository }}/tree/main/skills/bdd-discovery/references).
