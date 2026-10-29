# Home Advisor (Team 1, Seattle Capstone): project context for Claude Code

## What this is
An Agentforce "Home Advisor" agent for a fictional multi-brand home furnishing retailer, built in an SFDX project and deployed to a **sandbox** (alias `ha-sandbox`). Goals from the customer case: handle product inquiries and order status, deflect 20% of common inquiries, reach 90% response accuracy, integrate with a product catalog API, keep session context for 30+ minutes.

## Layout
- `force-app/main/default`: objects/fields (Product2 custom fields, `Demo_Order__c`, `Policy_FAQ__c`, Case fields), Apex classes, permission set.
- `force-app/agent/aiAuthoringBundles/HomeAdvisor/HomeAdvisor.agent`: Agent Script (6 subagents).
- `data/`: seed data and `data-plan.json` (fictional data only, emails use example.com).
- `DEPLOY_GUIDE.md`: steps and the list of unverified assumptions. Read it first.
- `tests/`: Testing Center CSV suites (pilot, full v6, catalog); pilot run results in `tests/results/`.

## Working rules
- Target org is the sandbox alias `ha-sandbox`. Never deploy to or query any other org.
- Ask me before running `sf project deploy start` or `sf data import tree`. Show the command first.
- Never print, copy or store access tokens, auth URLs or passwords. Do not run `sf org display --verbose` or `sf org login sfdx-url`.
- Never put real customer data in files. Seed data is fictional.
- Agent Script uses 3 spaces per indent level, no tabs. Action targets are `apex://ClassName`; output names must match the `@InvocableVariable` field names.
- When a deploy or compile error appears, read the full error, fix the root cause in the source, and explain the change in one or two sentences. Do not silence tests.
- Keep Apex bulk-safe, use `WITH USER_MODE` in SOQL, and keep `HomeAdvisorTests` passing.

## Useful commands
```
sf project deploy start --source-dir force-app/main -o ha-sandbox
sf apex run test --class-names HomeAdvisorTests --result-format human --wait 10 -o ha-sandbox
sf data import tree --plan data/data-plan.json -o ha-sandbox
sf project deploy start --source-dir force-app/agent -o ha-sandbox
sf org assign permset --name Home_Advisor_Data_Access -o ha-sandbox
```
