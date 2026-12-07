---
title: Run discovery on a story
layout: default
parent: How-to
nav_order: 2
---

# Run discovery on a story
{: .no_toc }

Map one story with your agent, then check the map before anyone writes Gherkin.
{: .fs-6 .fw-300 }

1. TOC
{:toc}

## Prepare the inputs

Before you start, [install the skills]({{ site.baseurl }}/how-to/install-the-skills/).

- **Make the story readable to your agent.** Use an issue it can reach, or pasted text.
- **Add the parent issue, if there is one.** Point the agent at the story and its parent issue.
- **Optional: keep a glossary**, such as a `GLOSSARY.md` at the repository root, so the agent uses your terms.

The skill's inputs are under [What it reads]({{ site.baseurl }}/reference/skills/bdd-discovery/#what-it-reads).

## Run the skill

1. Invoke the skill, naming the story by issue number (for example `#42`), a link, or pasted text:

   ```text
   /bdd-skills:bdd-discovery #42
   ```

   A copied skill is invoked as `/bdd-discovery`.

2. Bring in the product and testing perspectives. The skill maps the story with the [Three Amigos]({{ site.baseurl }}/reference/glossary/#three-amigos): product, development and testing. If one of them can't join, capture the questions only they can answer.

3. Let the agent park what nobody can settle now. For a hard question, answer its follow-up: is there a temporary workaround? The agent captures your answer as an example.

4. Read each card labelled "Assumption: …" and keep it visible until someone confirms it.

5. Give every open question an owner. The skill doesn't say how to record one.

6. When the agent proposes splitting off behaviour, agree to move whole rules, with their examples, onto new stories.

7. Stop when the skill is done, which is when no card fails a check. The checks are on the reference page: [Checks per card]({{ site.baseurl }}/reference/skills/bdd-discovery/#checks-per-card).

## Act on the map

The agent maps the story onto [cards]({{ site.baseurl }}/reference/skills/bdd-discovery/#cards-it-produces). For what each signal means, see [Reading the map]({{ site.baseurl }}/reference/skills/bdd-discovery/#reading-the-map). Then act on each signal:

- **Many question cards:** research the answers, or invite the person who has them.
- **Many rule cards:** the story may be too broad. Move whole rules, with their examples, onto new stories ([slicing reference]({{ site.repository }}/blob/main/skills/bdd-discovery/references/slicing.md)). Eight or more unrelated rules is the size signal: when the agent proposes moving some rules onto new stories, accept or reject that proposal.
- **Many example cards under one rule:** the rule may hide smaller rules. If it bundles more than one condition or decision, split it into one rule per condition or decision ([rules reference]({{ site.repository }}/blob/main/skills/bdd-discovery/references/rules.md)).
- **New story cards:** keep them.

## Check the story is ready

Check the map against [Ready for formulation]({{ site.baseurl }}/reference/skills/bdd-discovery/#ready-for-formulation).

If it passes, move on to writing Gherkin.

If it doesn't pass, act on these items:

- **Risky or unclear rules without concrete examples:** add concrete examples to them.
- **Open questions not captured or not owned:** capture them as questions, and give each an owner.
- **Out-of-scope behaviour still in the story:** move whole rules, with their examples, onto new stories.

The skill doesn't say what to do when the team hasn't agreed the problem, or when key rules aren't visible yet.

## Use it with mattpocock/skills

Discovery works on its own, and works better at the end of the [mattpocock/skills](https://github.com/mattpocock/skills) workflow, which the [README]({{ site.repository }}#optional-pair-with-mattpocockskills) describes.

For why discovery comes before formulation, see [Why discovery comes before formulation]({{ site.baseurl }}/explanation/why-discovery-comes-before-formulation/).
