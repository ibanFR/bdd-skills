# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root.
- **`docs/adr/`**: read ADRs that touch the area you're about to work in.

If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. The `/domain-modeling` skill (invoked directly, or reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them lazily when terms or decisions actually get resolved.

## File structure

This repo is single-context:

```
/
├── GLOSSARY.md
└── docs/adr/
    ├── template.md
    └── NNNN-kebab-title.md
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## ADRs

- **Write** a new ADR by copying [`docs/adr/template.md`](../adr/template.md) to the next free number.
- **Supersede** a changed decision: write a new ADR, then mark the old one Superseded and keep it.
- **Flag** output that contradicts an ADR, rather than silently overriding it:

  > _Contradicts ADR-0007 (event-sourced orders), but worth reopening because…_
