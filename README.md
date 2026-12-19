# BDD Skills

Behaviour-Driven Development skills for AI coding agents. Each skill is a folder under [`skills/`](skills) with a
`SKILL.md` and the references it loads on demand.

## Skills

| Skill | Use it |
|---|---|
| [`bdd-discovery`](skills/bdd-discovery/SKILL.md) | Before writing Gherkin, to explore a story's rules, examples, questions, scope and readiness with Example Mapping |

## Install

In Claude Code:

```text
/plugin marketplace add ibanFR/bdd-skills
/plugin install bdd-skills@ibanfr-bdd-skills
```

To copy a skill folder by hand for other agents, see
[Install the skills](https://ibanfr.github.io/bdd-skills/how-to/install-the-skills/).

## Documentation

The [BDD Skills site](https://ibanfr.github.io/bdd-skills/) explains when to reach for each skill, what it reads from
your project, what it produces, and what its words mean in the [Glossary](https://ibanfr.github.io/bdd-skills/reference/glossary/).

## Optional: pair with mattpocock/skills

`bdd-discovery` works on its own from the story you give it. It works better at the end of this workflow from
[mattpocock/skills](https://github.com/mattpocock/skills):

1. [`/setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md):
   choose GitHub as the issue tracker, so your agent can read specs and tickets from GitHub issues.
2. [`/grill-with-docs`](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md):
   sharpen the plan and write the glossary whose terms `bdd-discovery` uses on its cards.
3. [`/to-spec`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md):
   publish the spec that `bdd-discovery` reads first: problem statement, solution and user stories.
4. [`/to-tickets`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md):
   break the spec into tickets. Ask it to label them `needs-triage` instead of `ready-for-agent`, so no agent
   picks a ticket up before discovery has run on it.
5. `/bdd-skills:bdd-discovery` (or `/bdd-discovery` for a manual copy) on each ticket:
   turn its acceptance criteria, which often describe implementation, back into business rules and examples.
   Once the ticket passes the skill's
   [Ready for Formulation?](skills/bdd-discovery/SKILL.md#ready-for-formulation) check, relabel it `ready-for-agent`.

Contributing to this repo? Install mattpocock/skills: [AGENTS.md](AGENTS.md) tells agents to use its
`writing-for-agents` skill when they edit agent docs.

## Update

From a terminal, refresh the marketplace and update the plugin, then restart Claude Code:

```bash
claude plugin marketplace update ibanfr-bdd-skills
claude plugin update bdd-skills@ibanfr-bdd-skills
```

To update a skill folder you copied by hand, see
[Install the skills](https://ibanfr.github.io/bdd-skills/how-to/install-the-skills/#update-a-copied-skill).

## Learn more about BDD

The [Behavior-Driven Development Guide](https://github.com/ibanFR/bdd-guide) explains discovery, formulation and
automation in depth.

## Credits

Example Mapping was created by Matt Wynne and is documented by
[Cucumber](https://cucumber.io/docs/bdd/example-mapping/). [NOTICE](NOTICE) lists every source the skills draw on.

## License

[MIT](LICENSE)
