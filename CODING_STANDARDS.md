# Coding standards

Rules a reviewer applies to a diff. Each one is a judgement call: a rule a script can check belongs in
`scripts/` and the `check-skills` job instead.

## Agent docs

Applies to `AGENTS.md`, `CLAUDE.md` and everything under `docs/agents/`.

Judge these files by the `writing-for-agents` skill. Each line earns its place by changing what an agent does,
and each meaning lives in one place.

- Content the diff removes is a finding only when an agent can no longer reach it: no other file states it and no
  pointer leads to it. Facts the environment holds, such as the workflow file, a script's `--help` or another doc
  that a pointer names, stay there.
- Content the diff adds is a finding when it repeats a fact the environment holds, repeats a meaning stated
  elsewhere, or covers a branch no run takes, such as a grader type no case uses.
