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

## Versions
Documents and decks carry a version suffix (V5, V6...). Prefer one file per document and use git history and tags for older versions.
