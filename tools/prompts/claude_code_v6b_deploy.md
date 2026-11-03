Work in my local clone of the GitHub repo LeandroHotmail/home-advisor-capstone. Org alias: ha-sandbox.
Source folder (iCloud): ~/Library/Mobile Documents/com~apple~CloudDocs/Documents/Dev/Claude/Seattle Capstone

Goal: deploy V6b Apex for the latency twist (T30, issue #63) and open a PR. Do not merge.

1. `git checkout main && git pull`. Create branch `feature/v6b-bundle-builder`.
2. Overlap check: list commits on main since e9544b9 that touch any file below. If a teammate changed one of them, stop and tell me.
3. Copy ONLY these files from the iCloud folder into the same paths in the repo:
   - 04 SFDX Project/force-app/main/default/classes/BundleBuilderAction.cls (new)
   - 04 SFDX Project/force-app/main/default/classes/BundleBuilderAction.cls-meta.xml (new)
   - 04 SFDX Project/force-app/main/default/classes/CatalogService.cls
   - 04 SFDX Project/force-app/main/default/classes/HomeAdvisorTests.cls
   - 04 SFDX Project/force-app/agent/aiAuthoringBundles/HomeAdvisor/HomeAdvisor.agent (V6b, placeholder user)
   - 04 SFDX Project/prompts/Room_Bundle_Summary_Fast.txt
   - PROJECT_STATE.md
   - tools/generators/hub/tasks.py
   - tools/prompts/claude_code_v6b_deploy.md (this file)
   Never copy HomeAdvisor_revised.agent.
4. Security check on the diff: no passwords, tokens, auth URLs, org usernames or real customer data. `default_agent_user` must still be the `<YOUR_EINSTEIN_AGENT_USER_USERNAME>` placeholder.
5. From `04 SFDX Project`, deploy only the Apex (not the agent bundle, not the prompt template):
   sf project deploy start --metadata ApexClass:BundleBuilderAction --metadata ApexClass:CatalogService --metadata ApexClass:HomeAdvisorTests --target-org ha-sandbox --test-level RunSpecifiedTests --tests HomeAdvisorTests
   Expected: 14/14 tests pass (11 old + 3 new bundle tests). If anything fails, show me the error and stop.
6. Quick check in the org (anonymous Apex, read-only):
   System.debug(CatalogService.bundleSummary('Living Room', 'Industrial', 2000, null));
   Show me the output. Expected with the demo catalog: "Total: $1878 of your $2000 budget", SOF-003 and TBL-002, and a "Budget note" (BKS-002 does not fit).
7. Commit "V6b: room bundle picked in Apex (BundleBuilderAction), Fast template writes only the why (T30, #63)", push, open a PR to main with a short summary, the test result and the step 6 output. Do not merge.
