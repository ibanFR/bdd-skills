---
title: Run discovery on a story
layout: default
parent: How-to
nav_order: 2
---

# Run discovery on a story
{: .no_toc }

Get from a story to a set of rules, examples and questions with your agent, before anyone writes Gherkin.
{: .fs-6 .fw-300 }

1. TOC
{:toc}

## Prepare the inputs

The [bdd-discovery]({{ site.baseurl }}/reference/skills/bdd-discovery/) skill reads:

- **The spec**: the parent issue's problem statement, solution and user stories. Without a parent issue it reads
  the story's own description. Have the story in your issue tracker, or paste it into the conversation.
- **Your glossary**: your project's glossary of domain terms, if you have one, such as a `GLOSSARY.md` at the
  repository root. The skill writes its cards with the glossary's terms. Without one it uses the words your
  stakeholders use.

## Run the skill

1. Start a conversation with your agent in the project.
2. Invoke the skill on the story:

   ```text
   /bdd-skills:bdd-discovery #42
   ```

   Use `/bdd-discovery` for a manually copied skill. Name the story however your agent can reach it: an issue
   number, a link, or pasted text.
3. Answer the agent's questions. Bring the product and testing perspectives into the conversation, or note the
   questions for them.

## Read the map

The agent returns a map of [cards]({{ site.baseurl }}/reference/skills/bdd-discovery/#cards-it-produces): the
story, its rules, an example or more under each rule, open questions and any new stories it sliced off.

- Many questions: too much is unknown. Find the answers, or invite the person who has them.
- Many rules: the story may be too broad. Slice whole rules onto new stories.
- Many examples under one rule: the rule may hide smaller rules.

## Decide whether the story is ready

Check the map against [Ready for formulation]({{ site.baseurl }}/reference/skills/bdd-discovery/#ready-for-formulation).
If it passes, move on to writing Gherkin. If it doesn't, resolve the owned questions and run discovery again.

## Fit it into an issue workflow

If you plan work with [mattpocock/skills](https://github.com/mattpocock/skills), run discovery on each issue that
`/to-tickets` produces. Ask `/to-tickets` to label issues `needs-triage`, and relabel an issue `ready-for-agent`
only once its story is ready for formulation. The
[README]({{ site.repository }}#optional-pair-with-mattpocockskills) lists the full workflow.
