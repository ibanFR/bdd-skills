# 0002. Run CI evals with a subscription token, and skip them without it

## Status

Accepted

## Context

CI runs the eval suite after the plugin passes validation. The evals call a model, so the job needs a credential:
either a Claude subscription token, made with `claude setup-token`, which counts against the maintainer's plan, or
an Anthropic API key, which bills an API account per token. The suite is small.

GitHub gives no repository secrets to pull requests from forks or from Dependabot, so on those runs no credential is
available. Their authors cannot fix that. `pull_request_target` would give forks the secrets, but it runs with them
while checking out the fork's code, and `--trust-plugin` runs that code's hooks, skills and evals.

A job's `if` cannot read secrets, so a job cannot be skipped directly on whether a secret is set.

## Decision

We will run the evals in the `run-evals` job with a `CLAUDE_CODE_OAUTH_TOKEN` repository secret. A separate
`check-eval-credential` job reads the secret and reports only whether it is set. When it isn't, `run-evals` is
skipped, and the run shows a notice and a summary saying why, instead of failing.

We rejected three alternatives:

- **An `ANTHROPIC_API_KEY` secret.** It bills per token, and the subscription token covers a suite this small.
- **Failing `run-evals` when the secret is missing.** Every fork and Dependabot pull request would fail for a
  reason its author cannot fix.
- **`pull_request_target`, so forks get the secret.** It would expose the token to code from forks.

## Consequences

Fork and Dependabot pull requests stay green and show why their evals were skipped. A skipped `run-evals` counts as
passed, though, so if it becomes a required check, a fork pull request can merge with no eval run. Evals are
advisory for forks.

Same-repository branches get the token, and `--trust-plugin` runs the branch's own plugin code, so anyone with push
access can read the token.

Eval runs spend the maintainer's plan limits rather than API credit. The token lasts a year, then must be made and
stored again. Switching to an API key means renaming the secret everywhere the workflow names it.
