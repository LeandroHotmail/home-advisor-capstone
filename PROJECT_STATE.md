# Home Advisor Capstone: project state

**Read this first** at the start of any new session (Claude chat, Claude Code or a teammate). It is the memory of the project: what exists, what was decided, what was learned and what is next. Last updated: 2026-10-29.

Keep it current: every time a decision is made, a test is run or a task closes, update this file in the same PR.

## 1. Snapshot

| Item | Value |
|---|---|
| Program | Salesforce Professional Builder Onboarding, Seattle cohort (Oct 5), Capstone |
| Team | Team 1: Leandro de Carvalho (owner), Danusio Guimarães Filho, Gabriel dos Santos, Cael Tarifa (confirmed 2026-10-29; Wirland Filho moved to Team 3). Guides, decks and hub updated |
| Use case | Home Furnishing Retailer: launching an AI-powered Home Advisor (official text in the Participant Guide Use Cases PDF) |
| Build | Agentforce New Agent Builder with Agent Script, 5 subagents, 4 Apex actions used as tools, 1 prompt template, mock catalog API, fictional data |
| Status | Deployed and tested in a Dev sandbox on 2026-10-28. Apex 7/7, Preview 19/20 scenarios. Testing Center pilot (6 cases) run on 2026-10-29: responses 6/6 pass; CSVs recalibrated; full 140-case run pending |
| Biggest gaps | Rubric area 5 (Business Value Statement, consumption model, deployment plan, performance tracking) and area 6 (roles, final deck, rehearsal) |

## 2. Official requirements (sources: Participant Guide, Use Cases PDF, kickoff decks)

- Agent must handle **product inquiries and order status**; give **initial design guidance**; integrate with the **product catalog API** (mock allowed, team must speak to production scalability); keep **session context for 30+ minutes**.
- KPIs: **deflect 20%** of common inquiries and **90% accuracy** within 3 months. Long term: **Personal Design Consultant** (personalized design, in-store appointments, web + app + voice), higher **AOV** and **retention**.
- Inspiration: **Williams Sonoma** (WiSMO, self-scheduling, return/refund initiation, split delivery, multi-brand web chat) and **Lennar** (12-20 s latency, sessions losing context).
- Minimum build: New Agent Builder + Agent Script with at least one topic, one action and one prompt template. Apex/Flow are additions.
- Final presentation: **live demo in the Dev Org, never pre-recorded**; 50 min (30-35 present + 15-20 Q&A); panel plays a **CTO at UAT** ("Is this ready to proceed to UAT?"); every member has a clear, equal part and explains their own contribution (DS/FDE on the build, managers on the engagement).
- Scoring: 6 rubric areas, levels 1-4; pass at 50% (Level 2); aim for Level 3. Same score for the team. Individual Experience Quiz on Day 4.
- Deliverables beyond the demo: Build Brief (Day 1 peer review), deployment plan, Business Value Statement, performance tracking plan. Documentation is for the team only.
- After approval: hibernate Data Cloud in the demo org (Data Cloud Hibernate QBrix).

## 3. Where things live

| What | Where |
|---|---|
| Source of truth | Private GitHub repo `LeandroHotmail/home-advisor-capstone`, local clone `~/Dev/home-advisor-capstone` |
| Reference copy | iCloud `Documents/Dev/Claude/Seattle Capstone` (used by Claude chat to write files; copied into the repo by Claude Code through PRs). If they differ, **the repo wins** |
| Entry point | `index.html` (Project Hub, PT/EN toggle): status, materials, rules, rubric, 23 tasks, presentation plan, timeline |
| Use case page | `Home_Advisor_Capstone_Use_Case.html` (PT/EN toggle): the Capstone challenge, rules, official case, 8 illustrated scenes, how we meet the case. For explaining the project to the team without the technical detail |
| Guides | `Home_Advisor_Capstone_Guide_V6_PT.html`, `_EN.html` (21 sections incl. "Sandbox results") |
| Decks | `01 Build Brief/... V6.pptx`, `03 Technical Presentation/... V6.pptx` (14 slides incl. "What We Learned in the Sandbox") |
| SFDX project | `04 SFDX Project/` (metadata, Apex, permission set, prompt template, agent bundle, seed data, DEPLOY_GUIDE.md, CLAUDE.md) |
| Tests | `04 SFDX Project/tests/`: `home_advisor_testing_center_v6.csv` (140), `..._pilot.csv` (6), `home_advisor_test_catalog_v6.csv` (IDs HA-T001..T140) |
| Tasks | GitHub Issues #10-#32 (T01-T23) + Project board https://github.com/users/LeandroHotmail/projects/1 (fields: Status, Due date, Priority), created by `tools/github/setup_tasks.sh` on 2026-10-29 |
| Generators | `tools/generators/` (Python that rebuilds guides, decks, hub and test CSVs; see its README) |
| Old versions | `05 Previous Versions/` |
| Sandbox | Dev sandbox of the event org, CLI alias **`ha-sandbox`** (always pass `-o ha-sandbox`; other orgs are also connected) |
| MessagingSession record page | Lightning Record Page (App Builder), assigned to **Home Advisor Console** app; contains the *Enhanced Conversation* component so agents see the full chat + related Case. Retrieved to `force-app/main/default/flexipages/` |

## 4. Solution as built and tested

Router `agent_router` (start_agent) runs on **every** message and picks a flow:

| Subagent | Tools (reasoning actions) | Target |
|---|---|---|
| `product_recommendation` (discovery merged in) | `find_products`, `build_bundle` | `apex://CatalogSearchAction`, `generatePromptResponse://Room_Bundle_Summary` |
| `availability_delivery` | `lookup_stock` | `apex://StockDeliveryAction` |
| `order_status` | `check_order_status` | `apex://OrderStatusAction` (re-verifies order number + email inside) |
| `faq_policies` | `lookup_faq` | `apex://FaqSearchAction` |
| `escalation` | `handoff_to_human` | `@utils.escalate` → Omni-Channel routing flow `Route_to_Home_Advisor_Queue`: auto-creates a Case, links `MessagingSession.CaseId`, routes to "Home Advisor Queue" |

- `VerifyCustomerAction` is deployed and tested but no longer called. Unused variables remain in the Script (task T22).
- Prompt template `Room_Bundle_Summary`: Flex, GPT 5 Mini, inputs `products`, `room_type`, `style`, `budget_max`; preview 2.49 s / 707 tokens. Now in the repo as metadata.
- Agent user: `access.default_agent_user` holds the Einstein service agent username **only locally**; the repo keeps `<YOUR_EINSTEIN_AGENT_USER_USERNAME>`. Never commit sandbox usernames.
- Agent version in the org: **Version 3 (Active)**. Version 2 had the `connection messaging` block; Version 3 added the explicit `{!@actions.handoff_to_human}` call instruction. Freeze a version before the final demo.
- Seed data (fictional, example.com): 30 accounts, 40 contacts, **42 products (41 in stock)**, 60 orders (7 statuses), 40 cases (30 common = 75% deflection baseline), 20 FAQs. NGT-003 renamed Nordhaus Floating Nightstand; CHR-005 and SDB-002 added.
- Demo orders: HA-100001 alex.almeida1@example.com (In Transit), HA-100002 bianca.almeida2 (Delayed), HA-100003 carlos.bennett3 (Delivered), HA-100005 elena.castillo5 (Processing), HA-100006 felix.castillo6 (Cancelled). Mismatch test: HA-100001 + bianca's email.

## 5. Agent Script and platform lessons (learned the hard way)

1. `default_agent_user` goes in an `access:` block, not `config`.
2. No nested `if`/`else`: use flat conditions with `and`/`or`.
3. Prompt template actions: target `generatePromptResponse://Name`; inputs quoted with prefix `"Input:x"` (strings); extra `outputLanguage`, `isPreviewOnly`; outputs `promptResponse`, `generationId`. Create the action in the Builder UI and copy its Script.
4. `sourceApiVersion` 66.0 is needed to deploy `AiAuthoringBundle`.
5. **The router runs on every message.** Short answers ("Scandinavian", "$3000") must be routed back to the flow that asked.
6. **Deterministic `run` only works when inputs are already in variables.** When inputs come from the chat, expose the action as a tool (`with x=...`) so the LLM fills it.
7. Instructions are taken literally: "ask what they want" made the FAQ ask instead of search.
8. Add a system rule to offer only what the agent can do (it offered tracking links and a cart).
9. Assign the permission set before Apex tests: `WITH USER_MODE` gives `No such column` otherwise.
10. `sf project retrieve` brought an **older** bundle than the Builder draft: check content before committing.
11. Fake-looking emails (wrong@example.com) are treated as "no email": use another customer's email for mismatch tests.
12. Testing Center: English only, single-turn; context variables unchecked; scorers used: Response, Subagent, Action assertions + Latency.
13b. Testing Center reports **action definition names**, not tool names: `search_catalog`, `build_room_bundle`, `check_stock_and_delivery`, `get_order_status`, `search_faq`. The router is `topic_selector`. `@utils.escalate` is **not** reported as an action (use `[]`). An empty list `[]` works. Export columns: Utterance, Expected/Actual Subagent, Expected/Actual Actions, Agent Response, Response/Subagent/Action Evaluation (JSON with score and status), Latency (ms).
13. Always open the trace before changing the Script.
14. `CustomApplication` at API 66.0 rejects `isNavAutomaticallyRenamed`; leave it out.
15. The sandbox license rejects "View All" on Product2; `allowRead` is enough for the catalog. `Case.Is_Common_Inquiry__c` (formula) needs its own read field permission, or list views show it blank (PR #36).
16. **`@utils.escalate` only transfers to Omni-Channel** when the Agent Script has a `connection messaging` block with `outbound_route_type: "OmniChannelFlow"` and `outbound_route_name: "flow://ApiName"` (the `flow://` prefix is mandatory; a plain API name fails silently — the agent sends the escalation message but the shopper stays in the bot).
17. **Case auto-creation on handoff**: add `recordCreates` (Case) → `recordUpdates` (MessagingSession.CaseId) → `routeWork` in the Routing Flow. Put `faultConnector` on both data elements pointing to `routeWork` so a Case DML error never blocks the Omni-Channel transfer. Store the new Case Id with `assignRecordIdToReference` in a String variable.
18. **The escalation subagent must tell the LLM to CALL the escalate tool.** Instructions that only say "tell them you are connecting them with a team member" make the LLM reply with text and skip the transfer entirely. The instruction must explicitly say `Call {!@actions.handoff_to_human} right away, in this same turn` — and suppress any surrounding message, since `connection messaging.escalation_message` already sends it automatically.

## 6. Decisions log

| Date | Decision |
|---|---|
| 2026-10-27 | Mock catalog API by design (training); `CatalogService` is the swap point for a Named Credential callout |
| 2026-10-27 | Apex invocable actions + one prompt template; Agent Script with `subagent` keyword |
| 2026-10-28 | Private personal GitHub repo; branch + PR, owner approves every merge; branch protection not enforced on the free plan (team agreement) |
| 2026-10-28 | Discovery merged into `product_recommendation`; order status via tool `check_order_status` |
| 2026-10-28 | V6 = guides and decks with real sandbox results |
| 2026-10-29 | Testing Center suite of 123 cases replaces the 58 V5 cases; pilot of 6 first to calibrate names |
| 2026-10-29 | 17 Trust & Safety cases (bias, perturbation) added: suite of 140 |
| 2026-10-29 | Live demo only (Participant Guide); removed the "recorded fallback" from all material |
| 2026-10-29 | Separate, non-technical use case page with illustrations for the team; technical guide stays as the reference |
| 2026-10-29 | Team roster confirmed: Cael Tarifa in, Wirland Filho out (Team 3) |
| 2026-10-29 | Project Hub `index.html` + GitHub Issues/Project for tasks (owner, due date, status) |
| 2026-10-29 | Testing Center pilot: responses 6/6, subagent 5/6, actions 1/6, all failures were naming in our CSV; CSVs recalibrated to definition names. Latency 2.1 to 9.1 s (bundle is the slowest) |
| 2026-10-29 | T24 handoff (partial): `connection messaging` block added to agent with `flow://Route_to_Home_Advisor_Queue`; Routing Flow updated to auto-create Case and link MessagingSession; Home Advisor Console app + UtilityBar retrieved and committed. MessagingSession record page still needs to be created in App Builder (Step 3 blocked, Leandro to complete) |

## 7. What is next (detail in the hub and GitHub Issues T01-T23)

**Done (2026-10-29, PR #34):** Home Advisor Lightning app in the App Launcher (T25): app, tabs for Demo_Order__c and Policy_FAQ__c, 4 "Home Advisor:" list views, permission set `Home_Advisor_App_Access`. Files in `force-app/main/default/{applications,tabs,permissionsets,objects/*/listViews}`. Demo use: open the record behind each answer (Products for search_catalog/stock, Demo Orders for get_order_status, Policy FAQs for search_faq, Cases for the 75% deflection baseline).

**T24 in progress (2026-10-29, PR #40 merged; PR #41 open):** Handoff from the agent to the Omni-Channel queue now works end-to-end:
- `connection messaging` block in the Agent Script (`flow://Route_to_Home_Advisor_Queue`).
- Routing Flow: auto-creates a Case, links `MessagingSession.CaseId`, routes to "Home Advisor Queue".
- Home Advisor Console app (`navType: Console`) + UtilityBar FlexiPage committed.
- Escalation subagent instructions updated to explicitly call `{!@actions.handoff_to_human}` (Version 3 active). Previous instructions caused the LLM to reply with text and skip the tool call.
- MessagingSession record page created in App Builder (Enhanced Conversation component, assigned to Home Advisor Console) — FlexiPage retrieved and committed.

**Next:** verify the live handoff end-to-end in the sandbox (chat → escalation → Case created → Omni-Channel queue → agent sees Enhanced Conversation in the console), then freeze an agent version before the demo.

**Testing Center (2026-10-29):** T10 done: 17 Trust & Safety cases added (8 bias, 9 perturbation); the suite now has **140 cases** (IDs HA-T001 to HA-T140). Next (T09): Leandro runs the full suite "Home Advisor V6 full" once with the same 4 scorers and sends the export.


1. GitHub setup done on 2026-10-29 (issues #10-#32, board projects/1). Next: assign owners and due dates on the board once collaborators join.
2. Pilot done, names calibrated, bias and perturbation added. Next: run the 140-case suite (new suite "Home Advisor V6 full", same 4 scorers); record pass rate per category. Look at bundle latency (9.1 s).
3. Business: Business Value Statement, consumption model, deployment plan, performance tracking, roadmap aligned to Williams Sonoma.
4. Org: latency measurement, 30-minute session timeout, Omni-Channel route (optional MIAW), freeze an agent version.
5. Team: confirm roster, assign owners and due dates, add collaborators, get the Capstone Slide Deck Template, build the final deck, rehearse live.

## 8. How we work together (Leandro + Claude)

- Leandro prefers that Claude or Claude Code do the manual work; Leandro approves.
- Every instruction must say **where** each step happens (GitHub web, Claude Code chat, normal VS Code terminal, sandbox UI) and what to expect.
- Claude chat cannot reach the repo, GitHub or the org: work that touches them goes to Claude Code with a ready-to-paste prompt.
- Ask for the trace or the exact output before changing anything; do not guess twice.
- Be proactive: flag risks and housekeeping (state file, backups, versions) without waiting to be asked.
- Conversations get long and are summarised: rely on this file, not on chat memory. Start a new session per phase.
- Security: never commit or paste passwords, tokens, auth URLs, sandbox usernames or real customer data.
