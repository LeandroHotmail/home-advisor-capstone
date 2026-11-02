# Contributing (Team 1, Seattle Capstone)

> **Note:** `main` is **not** technically protected — GitHub's free plan does not enforce branch rules on private repositories. The branch → PR → owner-approval flow is a team agreement. Please honour it.

## Rules
1. **Nobody pushes to `main`.** All changes go through a pull request.
2. **The owner approves every merge.** The owner is the only code owner (`.github/CODEOWNERS`).
3. One topic per branch: `feature/<short-name>`, `fix/<short-name>` or `docs/<short-name>`.
4. Keep PRs small and describe what changed and how you tested it.
5. After merging, delete the branch.

## What must never be committed
- Passwords, tokens, auth URLs (`sf` CLI login files), or anything from `.sf/` and `.sfdx/`.
- Real customer data. Seed data is fictional; emails use `example.com`.
- Internal training recordings, transcripts or decks that contain credentials or event codes.

## Working on the Salesforce project (`04 SFDX Project`)
- Use your **own sandbox** and your own login (`sf org login web`). Never share the sandbox alias or tokens.
- Run the Apex tests before opening a PR:
  `sf apex run test --class-names HomeAdvisorTests --result-format human --wait 10 -o <your-alias>`
- If you change the Agent Script, say in the PR which parts you tested in Preview.
- If you change action inputs or outputs, keep `HomeAdvisor.agent` and the Apex `@InvocableVariable` names in sync.

## Onsite week rules (2026-11-02 to 11-06)
1. **`main` is the source of truth.** Run `git pull` before you start, work on a branch, and open a PR. Do not edit generated files by hand: change the generator in `tools/generators/` and rebuild.
2. **The agent is frozen on Version 5 until the presentation (Fri 11-06).** In the shared sandbox, do not activate a new agent version or change the prompt template, the Omni-Channel flow, the queue, the site or the chat deployment without agreeing with the team first. A new version is activated only after the golden set and the regression suite pass on it.
3. **Testing Center:** before every Run, check the agent version in the suite header (a clone keeps the version of the original).
4. **Last day for agent changes: Wed 11-04.** Thursday and Friday are for rehearsal only.
5. Personal files and internal training material stay out of the repo (`.gitignore` covers the known ones).

## Versions
Documents and decks carry a version suffix (V5, V6...). Prefer one file per document and use git history and tags for older versions.
