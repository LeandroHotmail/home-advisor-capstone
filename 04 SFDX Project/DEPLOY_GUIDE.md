# Home Advisor V2: SFDX deploy guide

Status: generated, **not compiled or deployed against a real org yet**. Expect to fix a few errors on first deploy. Paste any error back and we fix it.

## Terminal or VS Code?

Both run the same Salesforce CLI commands. **Use VS Code** (Salesforce Extension Pack) to follow along: right-click a folder, "SFDX: Deploy Source to Org", see errors in the Problems panel, browse the org and read Apex logs. Use its built-in terminal for the data import and permission set commands below.

Prerequisites: VS Code, Salesforce Extension Pack, Salesforce CLI (`sf --version` must work). Open this folder (`04 SFDX Project`) as the VS Code workspace.

## What is in the project

| Path | Content |
|---|---|
| `force-app/main/default/objects` | Product2 custom fields (incl. `Brand__c`), `Demo_Order__c`, `Policy_FAQ__c`, Case fields `Inquiry_Type__c` and `Is_Common_Inquiry__c` |
| `force-app/main/default/classes` | `CatalogService`, `CatalogApi` (REST mock), 5 invocable actions (`CatalogSearchAction`, `StockDeliveryAction`, `VerifyCustomerAction`, `OrderStatusAction`, `FaqSearchAction`), `HomeAdvisorTests` |
| `force-app/main/default/permissionsets` | `Home_Advisor_Data_Access` (read access for the agent user) |
| `force-app/agent/aiAuthoringBundles/HomeAdvisor` | The agent (Agent Script V2, 6 subagents) |
| `data/` | Seed data and `data-plan.json` |
| `test_cases_v2_additions.csv` | 20 new test cases for the V2 scope (add to the earlier 38) |

## Steps

1. **Log in to the sandbox** (alias `ha-sandbox`):
   ```
   sf org login web --alias ha-sandbox --instance-url https://test.salesforce.com
   ```
   Log in with your own sandbox user.
2. **Deploy metadata and Apex:**
   ```
   sf project deploy start --source-dir force-app/main -o ha-sandbox
   ```
   If a deploy of the Case formula field fails, deploy `Inquiry_Type__c` first, then the formula.
3. **Assign permission sets** to yourself and to the agent user (Setup > Agentforce Agents > your agent > the agent user, usually an "Einstein Agent User").
   Demo users need **both** permission sets: `Home_Advisor_Data_Access` (object and field read access) and `Home_Advisor_App_Access` (Lightning app visibility + Demo Order and Policy FAQ tabs).
   ```
   sf org assign permset --name Home_Advisor_Data_Access -o ha-sandbox
   sf org assign permset --name Home_Advisor_App_Access -o ha-sandbox
   sf org assign permset --name Home_Advisor_Data_Access --on-behalf-of <AGENT_USER_USERNAME> -o ha-sandbox
   ```
   Note: `Home_Advisor_Data_Access` gives view-all on Contact and Demo_Order__c so the agent can verify any customer. That is acceptable for a demo; in production scope it down.
   **Important:** assign `Home_Advisor_Data_Access` before running the Apex tests. The test class uses `WITH USER_MODE` in SOQL, so without the permset the custom fields are not visible and all tests fail with `No such column`.
4. **Run the Apex tests:**
   ```
   sf apex run test --class-names HomeAdvisorTests --result-format human --wait 10 -o ha-sandbox
   ```
5. **Import the demo data** (30 accounts, 40 contacts, 42 products, 60 orders, 40 cases, 20 FAQs):
   ```
   sf data import tree --plan data/data-plan.json -o ha-sandbox
   ```
6. **Verify the data** (Developer Console > Query Editor, or `sf data query`):
   ```
   SELECT COUNT() FROM Product2 WHERE IsActive = true AND Stock_Qty__c > 0   -- expect 41
   SELECT Status__c, COUNT(Id) FROM Demo_Order__c GROUP BY Status__c
   SELECT Inquiry_Type__c, COUNT(Id) FROM Case GROUP BY Inquiry_Type__c
   ```
7. **Deploy the prompt template** — it is now stored in `force-app/main/default/genAiPromptTemplates/` and is deployed together with `force-app/main` in step 2. No manual UI creation needed. If Prompt Builder rejects the deploy, fall back to: Setup > Prompt Builder > New Prompt Template, type Flex, API name `Room_Bundle_Summary`, inputs as Free Text: `products`, `room_type`, `style`, `budget_max`; use the text in `../02 Agent Build/Build_Guide.md`, section 4.
8. **Enable Agentforce and the New Agent Builder** if not done: Setup > Agentforce Agents > toggle on.
9. **Deploy the agent:**
   ```
   sf project deploy start --source-dir force-app/agent -o ha-sandbox
   ```
   Replace `<YOUR_EINSTEIN_AGENT_USER_USERNAME>` in `HomeAdvisor.agent` first. If the deploy of the authoring bundle is not supported in your org, create the agent in the Builder, switch to Script view and paste the file contents.
10. **Open the agent in Builder**, fix compile errors (see list below), then **Preview** and run the tests.
11. **Session context (30+ minutes):** in the messaging channel/deployment you use for the demo, set the session inactivity timeout to at least 30 minutes (option name and limits depend on your org; check it). Variables in the script keep the state while the session lives.

## Things to verify (assumptions I could not confirm)

- `subagent` vs `topic` keyword (use whichever Builder shows).
- Action targets `apex://ClassName` and the output names (`productsSummary`, `isVerified`, etc.) must match the Apex `@InvocableVariable` names. If the Builder generates different names, use its names.
- `prompt://Room_Bundle_Summary` and output `promptResponse` for the prompt template action: if rejected, create the action from the UI and copy the generated target and names.
- `set` lines inside `@utils.setVariables` tools (`change_preferences`, `collect_order_details`): delete them if the compiler rejects them.
- Case `Status` picklist values `New`, `Working`, `Closed` and `Origin` values `Phone`, `Email`, `Web` must exist; edit `data/cases.json` otherwise.
- `@utils.escalate` needs an Omni-Channel route; until then it only returns the escalation message.
- The "catalog API" is a mock: `CatalogApi` exposes REST for external callers, but the agent calls the same service class directly through Apex actions. In the MVP replace the SOQL in `CatalogService` with a callout to the real catalog API through a Named Credential.

## Demo data cheat sheet

All emails use `example.com` and all names are fictional.

| Order | Email | Status | What to show |
|---|---|---|---|
| HA-100001 | alex.almeida1@example.com | In Transit | Normal status with carrier and tracking |
| HA-100002 | bianca.almeida2@example.com | Delayed | Apology and offer of a human |
| HA-100003 | carlos.bennett3@example.com | Delivered | Delivered message |
| HA-100005 | elena.castillo5@example.com | Processing | No tracking yet |
| HA-100006 | felix.castillo6@example.com | Cancelled | Refund question leads to handoff |

Products worth demoing: SOF-001 (in stock), SOF-004 Carlton Chesterfield (out of stock), ZZZ-999 (not found). Brands: Nordhaus (Scandinavian, some Modern), Foundry & Oak (Industrial, Traditional), Casa Lume (Mid-century, some Modern).

Case baseline for the deflection story: the 40 seeded cases carry `Inquiry_Type__c`; `Is_Common_Inquiry__c` marks product, order status and delivery/returns FAQ cases. Report: Cases grouped by `Is_Common_Inquiry__c` shows the share of traffic the agent can deflect.
