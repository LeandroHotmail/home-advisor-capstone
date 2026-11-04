# Home Advisor Capstone (Team 1, Seattle): project context for Claude Code

## Start here
- Read `PROJECT_STATE.md` first. It is the project memory: snapshot, decisions, lessons and next steps. When it disagrees with `context/REPO_OVERVIEW.md` or older docs, `PROJECT_STATE.md` wins.
- Salesforce work (metadata, Apex, Agent Script, tests) lives in `04 SFDX Project/`. Follow its own `CLAUDE.md` there.

## Working rules
- Decks, guides, the hub, the runbook and the test suites are generated. Change the generator in `tools/generators/` and rebuild. Don't edit the output files by hand (see `tools/generators/README.md`).
- Work on a branch (`feature/`, `fix/` or `docs/<short-name>`), open a PR, and wait for owner approval before merging. Nobody pushes to `main` (`CONTRIBUTING.md`).
- Run `git pull` before you start. `main` on GitHub is the source of truth.
- When a decision is made, a test is run or a task closes, update `PROJECT_STATE.md` in the same PR.
- Never commit secrets (tokens, auth URLs, `.sf/`, `.sfdx/`, `.env`) or real customer data. Seed data is fictional and emails use `example.com`.
