Work in my local clone of LeandroHotmail/home-advisor-capstone. Org alias: ha-sandbox.
iCloud folder: ~/Library/Mobile Documents/com~apple~CloudDocs/Documents/Dev/Claude/Seattle Capstone

Decision: we stay on pure Version 5. Undo the V6b work (PR #66 and the BundleBuilderAction Apex). Report after each step; stop and tell me if anything fails.

1. Close PR #66 without merging (comment: "Team decision: stay on Version 5 for the presentation; V6b dropped"). Delete the branch feature/v6b-bundle-builder (remote and local). `git checkout main && git pull`.
2. Check `04 SFDX Project/force-app/agent/aiAuthoringBundles/HomeAdvisor/HomeAdvisor.agent` on main: tell me if line 1 says V5 or V6. Change nothing yet.
3. Put the org Apex back to main. From `04 SFDX Project`:
   sf project deploy start --metadata ApexClass:CatalogService --metadata ApexClass:HomeAdvisorTests --target-org ha-sandbox --test-level RunSpecifiedTests --tests HomeAdvisorTests
   Expected: 11/11 pass.
4. Delete BundleBuilderAction from the org:
   sf project delete source --metadata ApexClass:BundleBuilderAction --target-org ha-sandbox --test-level RunSpecifiedTests --tests HomeAdvisorTests --no-prompt
   If it is blocked by a dependency (agent Version 6 references it), do not force anything; show me the error.
5. In the iCloud folder, make these files equal to main:
   - copy from the repo: 04 SFDX Project/force-app/main/default/classes/CatalogService.cls and HomeAdvisorTests.cls
   - delete: 04 SFDX Project/force-app/main/default/classes/BundleBuilderAction.cls and BundleBuilderAction.cls-meta.xml
   - delete: tools/prompts/claude_code_v6b_deploy.md
   Do not touch PROJECT_STATE.md, tools/generators/hub/tasks.py, HomeAdvisor_revised.agent or HomeAdvisor.agent in iCloud.
6. Never print org usernames, tokens or auth URLs. Summarize what was done.
