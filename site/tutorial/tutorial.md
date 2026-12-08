---
title: Tutorial
permalink: /tutorial/
layout: default
nav_order: 2
---

# Your first Example Mapping with an agent
{: .no_toc }

A guided first run of the bdd-discovery skill, from a story to a map ready for formulation.
{: .fs-6 .fw-300 }

1. TOC
{:toc}

In this tutorial you map one small [story]({{ site.baseurl }}/reference/glossary/#story) with your coding agent. You
play the product owner. The agent drafts rules, invents examples and keeps the map tidy. By the end you will have a
map with [rules]({{ site.baseurl }}/reference/glossary/#rule),
[examples]({{ site.baseurl }}/reference/glossary/#example), a
[question]({{ site.baseurl }}/reference/glossary/#question) and a
[new story]({{ site.baseurl }}/reference/glossary/#new-story), and you will check that it is
[ready for formulation]({{ site.baseurl }}/reference/glossary/#ready-for-formulation).

The story is about a food delivery app. A customer, Peter, has ordered a pizza and wants to change where it goes.

## Before you start

You need Claude Code with the bdd-skills plugin. If you don't have it yet,
[install the skills]({{ site.baseurl }}/how-to/install-the-skills/), then come back here.

You don't need a repository or an issue tracker. You will paste the story into the conversation.

Your agent writes in its own words, so its cards won't match this page word for word. Look for the same kinds of
card, and use the replies on this page to steer it.

## Step 1: Give the agent the story

Start a new Claude Code session in any folder, and send this message:

```text
/bdd-skills:bdd-discovery Story: "As a customer who ordered food for delivery, I want to change the delivery
address after placing the order, so that my food reaches me when I've given the wrong address or my plans change."
Orders move through placed, in preparation, picked up by the courier, and delivered. Each restaurant delivers
within a set range. I'm the product owner. The problem to solve: customers who give the wrong address don't get
their food.
```

The agent reads the story and drafts the first rules. Each one is a general statement about the story's behaviour.
You should see two rules much like these:

> **Rule:** An address change is accepted until the courier picks up the order.
>
> **Rule:** A new address outside the restaurant's delivery range is rejected.

Notice that each rule draws a line the story leaves open: *until when* can Peter change the address, and *to where*.

## Step 2: Check a rule with an example

Under each rule, the agent puts concrete examples. Find the one for the first rule. It looks like this:

> **The one where the order is still being prepared** \\
> Peter orders a Margherita to his home address by mistake. \\
> The order is "in preparation". \\
> He changes the address to his office, 12 Rue Oberkampf. \\
> The change is accepted.

It has a title and a few short steps, with a named person, a real place and a real order state, so you can say
whether it is right.

Now find the example under the second rule. It looks like this:

> **The one where the new address is across the city** \\
> Pizzeria Napoli delivers within 5 km. \\
> Peter's order is "in preparation". \\
> He changes the address to a friend's flat 11 km away. \\
> The change is rejected.

Read both as the product owner. They are right, so carry on.

## Step 3: Ask for the case that breaks the rule

A rule is only clear once you know where it stops. Ask the agent:

```text
What happens if the courier already has the order?
```

The agent adds a [counter-example]({{ site.baseurl }}/reference/glossary/#counter-example) under the first rule:

> **The one where the courier already has it** \\
> Peter's order is "picked up". \\
> He tries to change the address to his office. \\
> The change is refused, and the order goes to his home.

Now push one step further. Ask:

```text
What if the courier picks up the order while Peter is still typing the new address?
```

The agent adds an edge case:

> **The one where the courier picks up mid-change** \\
> Peter starts the change at 18:04, while the order is "in preparation". \\
> The courier picks it up at 18:05. \\
> Peter submits the new address at 18:06. \\
> The change is refused.

This case changes the design: the order state has to be checked when Peter *submits* the change, not only when he
starts it.

## Step 4: Park what you can't answer

Ask a question nobody in the session can settle:

```text
If Peter moves the delivery further away but still inside the range, does the delivery fee change?
```

As product owner you don't know yet, and that's fine. The agent doesn't try to decide it. It parks it as a
Question card:

> **Question:** Does a farther address inside the range change the delivery fee?

The agent then asks whether there is a temporary workaround. Answer:

```text
For now, the fee stays what Peter paid. I'll own the question and decide it with finance.
```

The agent captures your workaround as an example, so the behaviour stays on the map while the question waits. Peter's
new address is still inside the range, so the example goes under your range rule. The Question card sits beside it,
to show the outcome may change once you decide:

> **The one where Peter moves farther within range** \\
> Peter paid €2.50 to have his order delivered 1 km from Pizzeria Napoli. \\
> He changes the address to one 4 km away. \\
> The address change is accepted, and the fee stays €2.50.

You may also see a card such as "Assumption: Peter can change the address more than once before pickup". That is an
[assumption]({{ site.baseurl }}/reference/glossary/#assumption). Tell the agent you'll confirm it too.

## Step 5: Slice a rule onto a new story

Bring up an idea that sounds related but is bigger than this story:

```text
Couldn't Peter just call the courier and redirect the order once it's on its way?
```

The agent drafts it as a rule on your map, with an example:

> **Rule:** An order on its way can be redirected if the courier agrees.
>
> **The one where the courier is two streets away** \\
> Peter's order is "picked up", and the courier is two streets from his home. \\
> Peter asks the courier to take it to his office instead. \\
> The courier agrees, and the order goes to his office.

This is a large discovery: it clashes with your first rule, where changes stop at pickup, and it needs a new person,
the courier, to agree. The skill captures large discoveries as new stories, so the agent proposes moving the rule,
with its example, onto one:

> **New story:** Redirect an order on its way, with the courier's agreement.

If your agent doesn't offer a new story, ask it for one. Then agree to it:

```text
Yes, move it to a new story.
```

The redirect rule and its example move onto the new story card. Your first rule stays as it was: changes stop at
pickup. You just sliced the story by moving a whole rule onto a new story.

## Step 6: Check the map is ready

When no card fails one of the skill's checks, the agent says the map is done. Your map now holds:

- the **story**: change the delivery address after ordering
- two **rules**: changes stop at pickup, and new addresses must be in range
- **examples** under each rule, including a counter-example and an edge case
- one **question** about the fee, which you said you'd own, with its workaround example beside it
- one **assumption**, if your agent made one, which you said you'd confirm
- one **new story**: redirecting an order on its way

Ask the agent:

```text
Is this story ready for formulation?
```

It checks the map against the five conditions for
[Ready for formulation]({{ site.baseurl }}/reference/glossary/#ready-for-formulation). The problem is agreed: you set
it in Step 1 as product owner, and every rule works toward it. The key rules are visible. The risky rule, pickup,
has concrete examples. The open question and any assumption are captured: you said you'd own the question and
confirm the assumption. The redirect rule is sliced away onto its new story. The story is ready, and the next step
would be to write its examples as Gherkin.

## What you did

You ran a full Example Mapping session with an agent. You:

- gave it a story and got rules that draw its lines
- checked a rule by reading a concrete example
- asked for counter-examples and found an edge case that changes the design
- parked a question, took ownership of it and gave a workaround, instead of arguing it out
- moved a bigger idea onto a new story
- checked the story was ready for formulation

## Next steps

- Run discovery on one of your own stories: [Run discovery on a story]({{ site.baseurl }}/how-to/run-discovery-on-a-story/).
- Look up every card and its checks: the [bdd-discovery reference]({{ site.baseurl }}/reference/skills/bdd-discovery/).
- Read why this conversation comes first: [Why discovery comes before formulation]({{ site.baseurl }}/explanation/why-discovery-comes-before-formulation/).
