# BDD Skills

Behaviour-Driven Development skills for AI coding agents. Each skill is a folder under [`skills/`](skills) with a
`SKILL.md` and the references it loads on demand.

## Skills

| Skill | Use it |
|---|---|
| [`bdd-discovery`](skills/bdd-discovery/SKILL.md) | Before writing Gherkin, to explore a story's rules, examples, questions, scope and readiness with Example Mapping |

## Install

### Claude Code plugin

```text
/plugin marketplace add ibanFR/bdd-skills
/plugin install bdd-skills@ibanfr-bdd-skills
```

The skills are then available as `/bdd-skills:<skill>`, for example `/bdd-skills:bdd-discovery`.

### Manual copy

Copy a skill folder into your agent's skills directory. For Claude Code:

```bash
git clone https://github.com/ibanFR/bdd-skills.git
cp -R bdd-skills/skills/bdd-discovery ~/.claude/skills/
```

### Optional: set up an issue tracker

Run `/setup-matt-pocock-skills` from [mattpocock/skills](https://github.com/mattpocock/skills) in your project and
choose GitHub as the issue tracker. Your agent can then read a story's spec from its GitHub issue before
`bdd-discovery` runs. Otherwise, give the skill the story yourself.

## Learn more about BDD

The [Behavior-Driven Development Guide](https://github.com/ibanFR/bdd-guide) explains discovery, formulation and
automation in depth.

## Credits

Example Mapping was created by Matt Wynne and is documented by
[Cucumber](https://cucumber.io/docs/bdd/example-mapping/). The `bdd-discovery` skill draws on:

- Matt Wynne, ["Introducing Example Mapping"](https://cucumber.io/blog/bdd/example-mapping-introduction/), Cucumber blog, 2015.
- Gáspár Nagy and Seb Rose, [*The BDD Books: Discovery*](https://leanpub.com/bddbooks-discovery), chapters 2 and 3.

See [NOTICE](NOTICE).

## License

[MIT](LICENSE)
