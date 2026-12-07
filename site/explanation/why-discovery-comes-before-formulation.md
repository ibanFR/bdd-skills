---
title: Why discovery comes before formulation
layout: default
parent: Explanation
nav_order: 1
---

# Why discovery comes before formulation
{: .no_toc }

Writing Gherkin is cheap. Finding out what to write is not.
{: .fs-6 .fw-300 }

BDD works in three steps: [discovery]({{ site.baseurl }}/reference/glossary/#discovery), where the team agrees what
a story should do; [formulation]({{ site.baseurl }}/reference/glossary/#formulation), where those agreements become
Gherkin scenarios; and automation, where the scenarios drive the code.

## Scenarios record decisions; they don't make them

A Gherkin scenario is precise. Precision written before agreement hides the disagreement instead of resolving it:
the scenario reads well, the build goes green, and the product owner discovers later that the rule was wrong. A
coding agent makes this worse, because it writes fluent scenarios from any ticket in seconds, whether or not anybody
has decided what the ticket means.

Discovery puts the conversation first. [Rules]({{ site.baseurl }}/reference/glossary/#rule) name the behaviour,
[examples]({{ site.baseurl }}/reference/glossary/#example) test whether each rule is stated correctly, and
[questions]({{ site.baseurl }}/reference/glossary/#question) make the unknowns visible instead of letting someone
guess. Formulation then turns agreed examples into scenarios with little left to argue about.

## Acceptance criteria often describe the solution

Tickets written from a spec tend to list what to build: fields, endpoints, screens. Discovery turns those back into
the business rules they serve, so the scenarios describe behaviour your stakeholders recognise, and stay true when
the implementation changes.

## A map shows when a story is too big

Example Mapping makes size visible. Many rules mean a broad story; many questions mean it isn't understood yet. Moving
whole rules onto [new stories]({{ site.baseurl }}/reference/glossary/#new-story) is cheaper on cards than in code.
A story is [ready for formulation]({{ site.baseurl }}/reference/glossary/#ready-for-formulation) once that work is
done.

## Go further

The [Behavior-Driven Development Guide](https://ibanfr.github.io/bdd-guide/) covers discovery, formulation and
automation in depth, including the [discovery workshop](https://ibanfr.github.io/bdd-guide/explanation/discovery/).
