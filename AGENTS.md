## What this project is

Behaviour-Driven Development skills for AI coding agents, packaged as a Claude Code plugin. See [README.md](README.md).

`skills/` is the plugin root and the only folder that ships: one folder per skill, each a `SKILL.md` plus the references
it loads on demand. `skills/LICENSE` copies the root `LICENSE`. `skills/NOTICE` is the root `NOTICE`
reworded for the plugin; edit credits for anything under `skills/` in both. Credits for files that don't ship, such
as the site's, go only in the root `NOTICE`.

`site/` is the documentation site for people using the skills: Jekyll with the just-the-docs theme, deployed to
GitHub Pages by `.github/workflows/pages.yml`. Its Glossary page renders `GLOSSARY.md`, so edit terms there, not in
the site. Skill reference pages follow `site/_templates/skill-reference.md`. Preview with `./site/start_local_server.sh`.

## Agent skills

### Issue tracker

Issues are tracked in this repo's GitHub Issues, managed with the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default triage roles, each label named after its role. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
