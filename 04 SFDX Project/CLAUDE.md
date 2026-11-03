# Home Advisor (Team 1, Seattle Capstone): project context for Claude Code

## What this is
An Agentforce "Home Advisor" agent for a fictional multi-brand home furnishing retailer, built in an SFDX project and deployed to a **sandbox** (alias `ha-sandbox`). Goals from the customer case: handle product inquiries and order status, deflect 20% of common inquiries, reach 90% response accuracy, integrate with a product catalog API, keep session context for 30+ minutes.

## Layout
- `force-app/main/default`: objects/fields (Product2 custom fields, `Demo_Order__c`, `Policy_FAQ__c`, Case fields), Apex classes, permission set.
- `force-app/agent/aiAuthoringBundles/HomeAdvisor/HomeAdvisor.agent`: Agent Script (router + 5 subagents + connection messaging).
- `data/`: seed data and `data-plan.json` (fictional data only, emails use example.com).
- `DEPLOY_GUIDE.md`: steps and the list of unverified assumptions. Read it first.
- `tests/`: Testing Center CSV suites (full v7 with 140 cases, golden set of 30, T28 regression, plus older pilot and v6) and their catalogs; run exports in `tests/results/`.

## Current constraints
- The agent is frozen on **Version 5** until the presentation (Fri 11-06). Do not activate a version or change the prompt template, flow, queue, site or chat deployment without the team's agreement (`../CONTRIBUTING.md`, onsite rules).
- The last day for agent changes is **Wed 11-04**. Thursday and Friday are for rehearsal only.
- Latency twist (T30): the agent must respond within 5 s. The target is **p95 < 5 s**. Version 6 is activated only if p95 < 5 s and the golden set is >= 95%.

## Working rules
- Target org is the sandbox alias `ha-sandbox`. Never deploy to or query any other org.
- Ask me before running `sf project deploy start` or `sf data import tree`. Show the command first.
- Never print, copy or store access tokens, auth URLs or passwords. Do not run `sf org display --verbose` or `sf org login sfdx-url`.
- Never put real customer data in files. Seed data is fictional.
- Agent Script uses 3 spaces per indent level, no tabs. Action targets are `apex://ClassName`; output names must match the `@InvocableVariable` field names.
- When a deploy or compile error appears, read the full error, fix the root cause in the source, and explain the change in one or two sentences. Do not silence tests.
- Keep Apex bulk-safe, use `WITH USER_MODE` in SOQL, and keep `HomeAdvisorTests` passing.

## Salesforce context
- For Apex, metadata, deploys and retrieves, use the `salesforce-development` plugin. For `.agent` files and Agentforce testing, use `agentforce-adlc`. Where they disagree with this file (for example indentation), this file wins.
- Check field and object names with `sf sobject describe --sobject <Name> -o ha-sandbox` or the local `force-app/main/default/objects/` folder. Don't rely on memory.
- Prefer API 66.0 docs (`sourceApiVersion` in `sfdx-project.json`).
- After every `.agent` edit, run `python3 ../tools/check_agent_script.py` and fix what it reports.
- The full Agent Script and platform lessons are in `../PROJECT_STATE.md` §5. Read them before changing the Script or a test suite.

## Useful commands
```
sf project deploy start --source-dir force-app/main -o ha-sandbox
sf apex run test --class-names HomeAdvisorTests --result-format human --wait 10 -o ha-sandbox
sf data import tree --plan data/data-plan.json -o ha-sandbox
sf project deploy start --source-dir force-app/agent -o ha-sandbox
sf org assign permset --name Home_Advisor_Data_Access -o ha-sandbox
```
