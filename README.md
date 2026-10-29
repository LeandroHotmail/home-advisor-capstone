# Home Advisor: Seattle Capstone (Team 1)

An Agentforce "Home Advisor" for a fictional multi-brand home furnishing retailer. It handles product inquiries, order status (after identity verification) and policy FAQs, and hands off to a human when needed. This is a **training exercise**: the data is fictional and the catalog API is a mock.

Status: Deployed and tested in a sandbox on 2026-10-28 (Apex 7/7, Preview 19/20); results in V6.

## ⚠️ Read this before you touch anything

**Never push directly to `main`.** The `main` branch is NOT technically protected (GitHub's free plan does not enforce rules on private repositories), so this is a team agreement that depends on all of us.

1. Create a branch: `git checkout -b feature/<short-name>`
2. Commit and push the branch: `git push -u origin feature/<short-name>`
3. Open a Pull Request (`gh pr create --fill` or on github.com)
4. **Leandro reviews and approves every merge.** Do not merge your own PR.

Rules of thumb: small PRs, one topic each; no passwords, tokens, auth URLs or real customer data; if `HomeAdvisor.agent` or the Apex `@InvocableVariable` names change, update both. Details in `CONTRIBUTING.md`.

## Layout

| Folder or file | Content |
|---|---|
| `PROJECT_STATE.md` | Project memory: read first in any new session |
| `Home_Advisor_Capstone_Use_Case.html` | Capstone challenge and use case in pictures (PT/EN), for the team |
| `index.html` | Project Hub: status, materials, rubric, tasks and presentation plan |
| `Home_Advisor_Capstone_Guide_V6_PT.html` / `_EN.html` | Master reference: Capstone rules, official use case, design, data, deploy guide, tests, demo |
| `01 Build Brief/` | Build Brief decks (V5 is current) |
| `02 Agent Build/` | First-generation materials (V1): kept for reference |
| `03 Technical Presentation/` | Technical walkthrough decks (V5 is current) |
| `04 SFDX Project/` | The deployable Salesforce DX project: metadata, Apex, agent, seed data, tests |
| `05 Previous Versions/` | Earlier HTML guides and decks (V1 to V5) |

Start with the HTML guide, then `04 SFDX Project/DEPLOY_GUIDE.md`.

## Working together
Read `CONTRIBUTING.md`. In short: branch, open a pull request, and the owner approves every merge.

## Not in this repository
Event recordings, transcripts and kickoff decks (they contain event credentials and internal material), and any real customer data.
