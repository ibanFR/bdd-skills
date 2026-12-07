## What this project is

Behaviour-Driven Development skills for AI coding agents, packaged as a Claude Code plugin. See [README.md](README.md).

`skills/` is the plugin root and the only folder that ships: one folder per skill, each a `SKILL.md` plus the references
it loads on demand. `skills/LICENSE` copies the root `LICENSE`. `skills/NOTICE` is the root `NOTICE`
reworded for the plugin; edit their credits together.

## Agent skills

### Issue tracker

Issues are tracked in this repo's GitHub Issues, managed with the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default triage roles, each label named after its role. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
