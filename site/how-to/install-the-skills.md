---
title: Install the skills
layout: default
parent: How-to
nav_order: 1
---

# Install the skills
{: .no_toc }

Add the skills to Claude Code as a plugin, or copy a skill folder into any agent that reads skills.
{: .fs-6 .fw-300 }

1. TOC
{:toc}

## As a Claude Code plugin

In Claude Code, add the marketplace and install the plugin:

```text
/plugin marketplace add ibanFR/bdd-skills
/plugin install bdd-skills@ibanfr-bdd-skills
```

The skills are then available as `/bdd-skills:<skill>`, for example `/bdd-skills:bdd-discovery`. Your agent also
loads a skill on its own when the work matches the skill's description.

### Update the plugin

From a terminal, not inside Claude Code, refresh the marketplace and update the plugin:

```bash
claude plugin marketplace update ibanfr-bdd-skills
claude plugin update bdd-skills@ibanfr-bdd-skills
```

Restart Claude Code to load the new version.

## By copying a skill folder

Use this for agents that don't support Claude Code plugins, or to pin a copy you can edit. Each skill is a
self-contained folder under [`skills/`]({{ site.repository }}/tree/main/skills): a `SKILL.md` and the references it
loads.

1. Clone the repository:

   ```bash
   git clone https://github.com/ibanFR/bdd-skills.git
   ```

2. Copy the skill folder into your agent's skills directory. For Claude Code:

   ```bash
   cp -R bdd-skills/skills/bdd-discovery ~/.claude/skills/
   ```

   For a single project, copy it to `.claude/skills/` in that project instead. Other agents have their own skills
   directory; check their documentation.

A copied skill is invoked by its folder name, for example `/bdd-discovery`.

### Update a copied skill

Pull the latest changes and copy the skill folder again:

```bash
git -C bdd-skills pull
cp -R bdd-skills/skills/bdd-discovery ~/.claude/skills/
```

Copy it to the same directory you installed it in.
