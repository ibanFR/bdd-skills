---
title: "Run your plugin's evals in CI"
author: "Iván Fernández"
date: 2026-12-10
categories: [ci]
tags: [evals, ci]
---

Use this guide when your plugin has an eval suite and you want `claude plugin eval` to run in GitHub Actions.
The steps copy this repository's workflow, `.github/workflows/skills.yml`.

When the credential is available and validation passes, every pull request and push to `main` runs the suite
and uploads a report. When the credential is missing, the eval job is skipped, and the run summary says why.

## Prerequisites

- A plugin with an eval suite under its root, such as `skills/evals/<case>/` with a `prompt.md` and a `graders/`
  folder per case. The suite ships with the plugin. See
  [ADR 0001]({{ site.repository }}/blob/main/docs/adr/0001-eval-suite-ships-with-the-plugin.md).
- Claude Code v2.1.269 or later on your machine.
- A Claude plan that can create a token: Pro, Max, Ultra, Team or Enterprise. Step 2 covers the token. Step 3
  covers the API key option.
- Permission to manage the repository's Actions secrets and to edit `.github/`.
- The GitHub CLI, `gh`, signed in to the repository.
- `jq`, to read the report in [Check it worked](#check-it-worked).
- Step 6 runs this repository's own scripts in `scripts/`. Replace them with your own checks before you use
  step 6 in another repository.

## Steps

1. **Make the suite pass on your machine.**

   From the repository root, run:

   ```bash
   claude plugin eval skills --trust-plugin
   ```

   You see a summary table. The exit code is 0 when every case reaches `--threshold`, which defaults to 1.0.

   CI has no terminal to answer the trust prompt, so `--trust-plugin` answers it. Use that flag only for a plugin
   you trust.

   Set `arm: both` on each case's `skill-used` grader. Without it, the grader is not scored, so a case can pass
   when the skill never fires.

2. **Create the token.** Run `claude setup-token` and copy the token it prints.

   You get a one-year OAuth token for your subscription. The command doesn't save the token, so copy it before
   you close the terminal. Run the command where its output isn't logged or shared.

3. **Store the token as a repository secret.** On macOS, copy the whole token, then run:

   ```bash
   pbpaste | tr -d '[:space:]' | gh secret set CLAUDE_CODE_OAUTH_TOKEN
   ```

   Check it with `gh secret list`. The name appears. The value never does.

   Use the pipe. We saw `gh secret set` without a pipe open a prompt that reads one line. On the maintainer's
   terminal, a token that wrapped onto two lines was stored cut short. The next run failed with `401 OAuth
   access token is invalid`. On Linux, use your clipboard's paste command in place of `pbpaste`. Don't pass the
   token with `--body`, because it can stay in your shell history.

   Using an API key instead is untested in this repository. Store the key as `ANTHROPIC_API_KEY` in this step,
   then rename `CLAUDE_CODE_OAUTH_TOKEN` in all four places listed in step 7 and in step 8. Rename them together.
   Keep one credential. When both are set, the API key is used, even if you're logged in with a subscription.
   An API key bills your API account. The OAuth token counts against your plan's limits.

4. **Set the triggers and permissions.** Start the workflow file with these lines.

   {% raw %}
   ```yaml
   name: skills

   on:
     pull_request:
     push:
       branches: ['main']

   permissions:
     contents: read

   # A new push to a pull request cancels the run still going on its older commit,
   # so stale evals stop spending. Runs on main queue instead, so each merge is
   # checked.
   concurrency:
     group: ${{ github.workflow }}-${{ github.ref }}
     cancel-in-progress: ${{ github.event_name == 'pull_request' }}

   env:
     # The CLI version is pinned in .github/actions/install-claude-code.
     DISABLE_AUTOUPDATER: 1
   ```
   {% endraw %}

   The `concurrency` group stops stale eval runs from spending: a new push to a pull request cancels the run on its
   older commit. Pushes to `main` queue instead, so every merge is checked.

   There is no `paths:` filter, because a check that a path filter skips stays Pending and blocks merges once
   it's required.

5. **Add the install action.** Both jobs install the CLI the same way, so the install lives in one composite
   action, in `.github/actions/install-claude-code/`. The CLI version is pinned there and locked with integrity
   hashes, so a new release can't change what CI runs. Save this as `package.json` in that folder:

   ```json
   {
     "private": true,
     "description": "Pins the Claude Code CLI that CI installs. Raise the version by hand, then run `npm install --package-lock-only` here to update package-lock.json.",
     "dependencies": {
       "@anthropic-ai/claude-code": "2.1.341"
     }
   }
   ```

   From that folder, write the lockfile with:

   ```bash
   npm install --package-lock-only --ignore-scripts
   ```

   You see `package-lock.json` beside `package.json`. Commit both. Then save this as `action.yml` in the same
   folder:

   ```yaml
   name: Install the Claude Code CLI
   description: >-
     Installs the Claude Code CLI pinned in this action's package-lock.json and
     puts the native binary on PATH.
   runs:
     using: composite
     steps:
       - name: Install the Claude Code CLI
         # The version is pinned in package.json and locked, with integrity
         # hashes, in package-lock.json, so a new CLI release can't turn a check
         # red on its own. Raise it by hand, in a pull request that shows the
         # checks still pass. `npm ci` installs exactly what the lockfile names,
         # into a folder outside the checkout.
         #
         # Package scripts are skipped, so the postinstall that copies the native
         # binary over bin/claude.exe never runs. The binary's folder goes on
         # PATH instead, so `claude` runs the native binary, not the placeholder.
         shell: bash
         run: |
           dir="$RUNNER_TEMP/claude-code"
           mkdir -p "$dir"
           cp "$GITHUB_ACTION_PATH/package.json" "$GITHUB_ACTION_PATH/package-lock.json" "$dir/"
           npm ci --ignore-scripts --no-audit --no-fund --prefix "$dir"
           bin_dir="$dir/node_modules/@anthropic-ai/claude-code-linux-x64"
           "$bin_dir/claude" --version
           echo "$bin_dir" >> "$GITHUB_PATH"
   ```

   Each job calls it after its checkout step with `uses: ./.github/actions/install-claude-code`. A local action
   is read from the checked-out repository, so the checkout must come first. With `claude` on `PATH`, the next
   steps run the native binary. To raise the version, change it in `package.json` and write the lockfile again.

6. **Add the validation job.** It needs no secret. Write `jobs:` on its own line first, then add this job under it.

   {% raw %}
   ```yaml
     check-skills:
       name: check-skills
       runs-on: ubuntu-latest
       steps:
         - name: Checkout
           uses: actions/checkout@v6.1.0
           with:
             persist-credentials: false

         - name: Test the checks
           run: python3 -m unittest discover scripts

         - name: Check skill links
           run: python3 scripts/check_skill_links.py

         - name: Install the Claude Code CLI
           id: install
           if: ${{ !cancelled() }}
           # Validation needs no sign-in, so the job needs no secrets.
           uses: ./.github/actions/install-claude-code

         - name: Validate the plugin
           # Runs even when the link check fails, so one run reports both.
           if: ${{ !cancelled() && steps.install.outcome == 'success' }}
           run: python3 scripts/check_plugin.py
   ```
   {% endraw %}

   You see a `check-skills` job on every run. The eval job waits for it, so a plugin that fails validation never
   spends tokens.

   The three steps that run `scripts/` belong to this repository. Replace them with your own checks. To validate
   a plugin directly, run `claude plugin validate <plugin-dir>`.

   We saw validation run on a runner without signing in. Anthropic's docs don't say so, so check it on yours
   before you rely on it.

7. **Add the credential gate.** Add this next. It decides whether the eval job runs.

   {% raw %}
   ```yaml
     # Decides whether the evals can run. A job's `if` can't read secrets, so this
     # job reads the secret and the eval job is skipped on its output. Pull
     # requests from forks, and Dependabot's, get no repository secrets.
     check-eval-credential:
       name: check-eval-credential
       runs-on: ubuntu-latest
       outputs:
         available: ${{ steps.check.outputs.available }}
       steps:
         - name: Check for the model credential
           id: check
           env:
             CLAUDE_CODE_OAUTH_TOKEN: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}
           run: |
             if [ -n "$CLAUDE_CODE_OAUTH_TOKEN" ]; then
               echo "available=true" >> "$GITHUB_OUTPUT"
               exit 0
             fi
             echo "available=false" >> "$GITHUB_OUTPUT"
             echo "::notice title=Evals skipped::The CLAUDE_CODE_OAUTH_TOKEN secret is missing, so the eval job is skipped."
             cat >> "$GITHUB_STEP_SUMMARY" <<'SUMMARY'
             ## Evals skipped: model credential missing

             The `CLAUDE_CODE_OAUTH_TOKEN` repository secret isn't available to this run, so `run-evals` was skipped.
             Pull requests from forks and from Dependabot never get repository secrets. Run the evals locally with
             `claude plugin eval skills --trust-plugin`.
             SUMMARY
   ```
   {% endraw %}

   You see `check-eval-credential` report `available=true` or `available=false`. On `false`, the run shows a
   notice and a summary.

   Why: a job's `if` can't read secrets, so this job reads the secret and passes only a yes or no on.

   If you use an API key, rename `CLAUDE_CODE_OAUTH_TOKEN` in all four places in this job and in the next step:
   the secret reference and `env` key in the check step, the `$CLAUDE_CODE_OAUTH_TOKEN` test in the shell `if`,
   and the notice and summary text. Rename them together. A partial rename makes the gate read an empty value
   and report the credential as missing, with no error.

8. **Add the eval job.** Add this after the gate.

   {% raw %}
   ```yaml
     run-evals:
       name: run-evals
       needs: [check-skills, check-eval-credential]
       if: ${{ needs.check-eval-credential.outputs.available == 'true' }}
       runs-on: ubuntu-latest
       # A full run takes about three minutes. The timeout stops a hung run
       # long before GitHub's six-hour default.
       timeout-minutes: 20
       steps:
         - name: Checkout
           uses: actions/checkout@v6.1.0
           with:
             persist-credentials: false

         - name: Install the Claude Code CLI
           uses: ./.github/actions/install-claude-code

         - name: Run the evals
           # --trust-plugin answers the trust prompt: CI evaluates its own
           # repository. The no-plugin baseline (--ablation with-without) runs too.
           # The CLI exits non-zero when a case scores below --threshold, and
           # exits 2 when the run's estimated cost reaches --max-cost-usd.
           env:
             CLAUDE_CODE_OAUTH_TOKEN: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}
           run: |
             claude plugin eval skills \
               --trust-plugin \
               --ablation with-without \
               --model claude-opus-5-5 \
               --judge-model claude-haiku-5-5 \
               --threshold 1.0 \
               --max-cost-usd 5 \
               --no-publish \
               --output-dir eval-report \
               --report eval-report/report.html \
               --json eval-report/result.json
   ```
   {% endraw %}

   You see `run-evals` run when the gate reports `true`, and skip when it reports `false`. The token sits in
   this step's `env` only. The job waits for both earlier jobs, so `run-evals` doesn't run if `check-skills`
   fails. `timeout-minutes` stops a hung run after 20 minutes instead of GitHub's six-hour default. Set it to a
   few times your suite's usual run time.

   | Flag | Effect |
   |---|---|
   | `--trust-plugin` | Answers the trust prompt. |
   | `--ablation with-without` | Adds a run without the plugin, as a baseline. |
   | `--model`, `--judge-model` | Pin the agent and judge models, so a model rollout isn't mistaken for a plugin regression. Use the same ids in your local command. |
   | `--threshold 1.0` | Fails the run when a case scores below 1.0. 1.0 is the default; passing it keeps the gate when a CLI upgrade changes the default. |
   | `--max-cost-usd 5` | Stops the run, with exit 2, when its estimated cost reaches 5 USD. The figure is a list-price estimate, not your plan usage. Set it to a few times your suite's usual cost. |
   | `--no-publish` | Keeps the report local. Without it, the CLI publishes the report to claude.ai when the account supports it. |
   | `--output-dir`, `--report`, `--json` | Where the report files go. Put the target before `--json`, and give `--json` a `.json` path. |

9. **Upload the report.** Add this as the last step of `run-evals`.

   {% raw %}
   ```yaml
         - name: Upload the eval report
           # Uploaded on failure, timeout and cancel too, so a failed case can be read.
           if: ${{ always() }}
           uses: actions/upload-artifact@v7.0.2
           with:
             name: eval-report
             path: eval-report/
             if-no-files-found: warn
   ```
   {% endraw %}

   You see an `eval-report` artifact on the run page, even when the evals fail, time out or are cancelled, because
   `always()` runs the step whatever happened before it. `warn` means a run with no report logs a warning instead of failing again. Artifacts
   are kept as long as your repository settings allow, at most 90 days.

10. **Read a failed run.** Download the report, using the run ID from the run's URL:

    ```bash
    gh run download <run-id> -n eval-report
    ```

    You see an `eval-report` folder with `report.html`, `result.json` and `aggregate-result.json`. Open
    `report.html` in a browser. Read `result.json` as shown in [Check it worked](#check-it-worked).

11. **Lock the action versions (optional).** The repository pins its actions in `.github/workflows/actions.lock`.
    Generate yours with:

    ```bash
    gh extension install github/gh-actions-lock --pin v0.5.1
    gh actions-lock
    ```

    You see `actions.lock` in `.github/workflows/`. Commit it, and don't edit it by hand. The repository's
    `lockfile.yml` runs `gh actions-lock --verify`, so a workflow change without a matching lock fails.

## Check it worked

Run the workflow on a branch. Three outcomes are common.

| What you see | What it means | What to do |
|---|---|---|
| `run-evals` skipped. `check-eval-credential` shows "Evals skipped: model credential missing". | No repository secret reached this run. Expected on fork and Dependabot pull requests. | On your own branch, check step 3 with `gh secret list`. |
| `run-evals` fails at "Run the evals" with exit 2. The log shows `Failed to authenticate. API Error: 401 OAuth access token is invalid.` | The credential was rejected. Exit 2 also means the `--max-cost-usd` cap was hit; then `partialReason` is `cost_ceiling`. | Store the token again, with the pipe from step 3. |
| `run-evals` fails with exit 1. | A case scored below `--threshold`, a run ended on an API error, or the run couldn't start. | Read `result.json`, as below. |

Read the failed run's JSON with:

```bash
jq '{partial, partialReason, aggregates}' eval-report/result.json
```

- `partial: true` means the run stopped early. `partialReason` says why: `auth_failed`, `cost_ceiling` or
  `interrupted`.
- `aggregates.casesPassed` and `aggregates.casesTotal` show how many cases met the threshold.
- An `error` under a case's arm means a model call failed. Such a run scores 0 and exits non-zero, whatever the
  scores. Fix the error before you change the plugin.
- A failed grader carries an `explanation` and `judgeVotes`. Read them in `report.html` for the full text.

## Security

### Who can read the token

- Fork pull requests never get the secret. Same-repository branches do.
- Treat push access as token access. A pull request can edit `skills.yml`, or a hook, skill or eval that
  `--trust-plugin` runs. [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals) explains the trust decision.
- Log masking hides the value in logs. It doesn't stop code in the job from sending it elsewhere.

### Protect the token

- Never paste it into a chat, an issue, a commit or a log.
- If it leaks, revoke it in your Claude account settings. *Not verified: no Anthropic page yet confirms where
  revocation happens. Check the settings screen first.* Then make a new token and set the secret again.
- Don't add the secret for Dependabot (`gh secret set --app dependabot`). Dependency update pull requests would
  get the token too.
- Don't switch the trigger to `pull_request_target` to give forks the secret. The risk comes from checking out
  the pull request head under that trigger. GitHub's security guide was not checked for this point.

### Optional: protected environment

Hardening, not the default. We haven't tested this setup. Try it on a branch before you merge.

1. Create an environment named `evals` with required reviewers. GitHub allows up to six reviewers or teams.
2. Store the token there with `gh secret set CLAUDE_CODE_OAUTH_TOKEN --env evals`, then delete the repository
   secret. A copy left at repository level is still readable by a pull request that drops `environment:`.
3. Add `environment: evals` to both `check-eval-credential` and `run-evals`. If only `run-evals` has it, the
   gate reads an empty token and evals never run. This is our reading of GitHub's docs.
4. Limit the environment to branches you choose. GitHub offers no restriction, protected branches only, or
   name patterns. GitHub's environments reference doesn't say what happens to a disallowed job. Check that on
   your test branch.

Expect every run to wait at the gate for approval. The docs don't say how a waiting run shows in required
checks. Check that before you depend on it.

## Before you rely on it

- **Threshold.** Set `--threshold` to the score you need. The default 1.0 fails a run on any case below it.
  Judges vary, so one judge vote can turn CI red. This repository gates at 1.0, and reports one grader still
  being fixed with `arm: with-only` so it doesn't count toward the score. See
  [Debug a flaky LLM grader]({% post_url 2026-12-15-debug-a-flaky-llm-grader %}).
- **Models.** Pin `--model` and `--judge-model` in the eval command, as step 8 does. The
  [plugin-evals docs](https://code.claude.com/docs/en/plugin-evals) pin both in their CI example. Without them
  CI runs the default models, and scores can differ from your local runs. See
  [ADR 0005]({{ site.repository }}/blob/main/docs/adr/0005-evals-pin-the-agent-and-judge-models.md).
- **Cost.** Size `--max-cost-usd` to your suite. This workflow caps a run at 5 USD, which suits this
  repository's one case. A run that hits the cap exits 2. The figure is a list-price estimate, not your plan
  usage.
- **Required checks.** Treat evals as advisory for forks. A skipped `run-evals` passes a required check, so a
  fork pull request can merge with no eval run.
- **Version.** Keep Claude Code at v2.1.269 or later. This workflow pins 2.1.341 in the install action's `package.json`.
- **Baseline.** On this repository's runs, the no-plugin baseline fails `skill-used`. Read the score difference
  on the behaviour graders alone.
- **Expiry.** Set a reminder about 11 months after you create the token. The docs don't say whether the sign-in
  expiry check covers a CI token.

## See also

- [`skills.yml`]({{ site.repository }}/blob/main/.github/workflows/skills.yml), the workflow this guide copies.
- [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals), the reference for every flag.
- [Authentication](https://code.claude.com/docs/en/authentication), for tokens, API keys and precedence.
- [Using secrets in GitHub Actions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).
