# Home Advisor Capstone: project state

**Read this first** at the start of any new session (Claude chat, Claude Code or a teammate). It is the memory of the project: what exists, what was decided, what was learned and what is next. Last updated: 2026-10-29.

Keep it current: every time a decision is made, a test is run or a task closes, update this file in the same PR.

## 1. Snapshot

| Item | Value |
|---|---|
| Program | Salesforce Professional Builder Onboarding, Seattle cohort (Oct 5), Capstone |
| Team | Team 1: Leandro de Carvalho (owner, **Deployment Strategist, DS**), Danusio Guimarães Filho (**FDE**), Gabriel dos Santos (**FDE**), Cael Tarifa (**FDE**) (roster confirmed 2026-10-29, roles 2026-10-30; Wirland Filho moved to Team 3). Roles shown in the final deck (slides 1 and 4) |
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

## 4. Solution as built and tested

Router `agent_router` (start_agent) runs on **every** message and picks a flow:

| Subagent | Tools (reasoning actions) | Target |
|---|---|---|
| `product_recommendation` (discovery merged in) | `find_products`, `build_bundle` | `apex://CatalogSearchAction`, `generatePromptResponse://Room_Bundle_Summary` |
| `availability_delivery` | `lookup_stock` | `apex://StockDeliveryAction` |
| `order_status` | `check_order_status` | `apex://OrderStatusAction` (re-verifies order number + email inside) |
| `faq_policies` | `lookup_faq` | `apex://FaqSearchAction` |
| `escalation` | `handoff_to_human` | `@utils.escalate` (Omni-Channel route **not configured**: message only) |

- `VerifyCustomerAction` is deployed and tested but no longer called. Unused variables remain in the Script (task T22).
- Prompt template `Room_Bundle_Summary`: Flex, GPT 5 Mini, inputs `products`, `room_type`, `style`, `budget_max`; preview 2.49 s / 707 tokens. Now in the repo as metadata.
- Agent user: `access.default_agent_user` holds the Einstein service agent username **only locally**; the repo keeps `<YOUR_EINSTEIN_AGENT_USER_USERNAME>`. Never commit sandbox usernames.
- Agent version in the org: **Version 1 (Draft)**, which is what Preview and the Testing Center use. Freeze a version before the final demo.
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

## 7. What is next (detail in the hub and GitHub Issues T01-T23)

**Done (2026-10-29, PR #34):** Home Advisor Lightning app in the App Launcher (T25): app, tabs for Demo_Order__c and Policy_FAQ__c, 4 "Home Advisor:" list views, permission set `Home_Advisor_App_Access`. Files in `force-app/main/default/{applications,tabs,permissionsets,objects/*/listViews}`. Demo use: open the record behind each answer (Products for search_catalog/stock, Demo Orders for get_order_status, Policy FAQs for search_faq, Cases for the 75% deflection baseline).

**T24 working (2026-10-29):** shopper chats with the agent on the public site `https://<mydomain>--sandbox.sandbox.my.site.com/homeadvisor` (incognito test passed: living room → Industrial → $2000 → bundle).
- Agent Home Advisor Version 1 committed and Active.
- Omni-Channel: Routing Configuration "Home Advisor Routing" (priority 1, Most Available, 1 unit); Queue "Home Advisor Queue" (Messaging Session, member Leandro).
- Messaging channel "Home Advisor Chat" (Enhanced Chat, Web, Active); Routing Type = Agentforce Service Agent → Home Advisor; Fallback Queue = Home Advisor Queue.
- Embedded Service Deployment `Home_Advisor_Chat` (Web v1, created by the channel wizard, published). Do not switch to V2 for now.
- Site "Home Advisor Store" (Build Your Own LWR, URL prefix /homeadvisor); Embedded Messaging component on Home; guest public access on; published (no description yet).
- T12 session timeout: left "Customer Inactivity" off on purpose (max 30 min and it would mark the session Inactive). Inactive sessions end after 24-30 h; agent-owned sessions reportedly idle out after ~2 h (community report, to confirm in the demo).
- Finding to fix: Industrial living room at $2000 returned a $2207 bundle (over budget, though stated transparently). Rule says the bundle stays within budget; check catalog coverage and the prompt/Script rule; add a test.
- Presence status "Available-Live Message" (Online; channels Chat + Messaging) and "Busy" enabled in permission set `Home_Advisor_App_Access` → Service Presence Statuses Access (changed in the org UI; retrieve into the repo).
- New Lightning app **Home Advisor Console** (`Home_Advisor_Console`, Console navigation, Desktop, color #032D60; utility item Omni-Channel, start automatically; nav items Messaging Sessions, Cases, Demo Orders, Products, Policy FAQs, Accounts, Contacts; profile System Administrator). Created in the UI because a standard app's navigation style cannot be changed; the standard "Home Advisor" app stays. Retrieve into the repo.
- Console first failed with "Error initializing the application". Fix applied: admin users now have the feature licenses **Service Cloud User** and **Knowledge User** checked (Setup → Users → Edit). Lesson: a console app with Omni-Channel needs Service Cloud User on the user. **Real cause of the error was the Chrome cache**: every app failed in the normal Chrome, Setup still opened, incognito worked. Fix: delete site data for force.com and salesforce.com (chrome://settings/content/all). Prevention: Setup → Session Settings → uncheck "Enable secure and persistent browser caching" in the sandbox. Test in incognito before changing org config.
- **Handoff working (2026-10-29):** `@utils.escalate` only transfers when the Script has a `connection messaging` block. Added (agent Version 2, committed and Active):
  ```
  connection messaging:
      escalation_message: "One moment while I connect you to a Home Advisor team member."
      outbound_route_type: "OmniChannelFlow"
      outbound_route_name: "flow://Route_to_Home_Advisor_Queue"
      adaptive_response_allowed: True
  ```
  `outbound_route_name` must be `flow://<ApiName>` (plain name fails). `adaptive_response_allowed: True` renders choices and bundle items as clickable buttons in Enhanced Chat (show in the demo).
- Omni-Channel Flow **Route to Home Advisor Queue** (`Route_to_Home_Advisor_Queue`, active): input variable `recordId` (Text, Available for input, required), Route Work → Single, Service Channel Messaging, Queue Home Advisor Queue.
- Queue members: the logged-in admin is **OrgFarm EPIC** (alias OEPIC), not the "Leandro de Carvalho" user; the session waited in the queue until OrgFarm EPIC was added. Members now: Leandro de Carvalho, OrgFarm EPIC, Gabriel Santos, Danusio Guimaraes, Cael Tarifa. Teammates still need Service Cloud User, the App Access permission set and the console app to receive chats (with T21).
- Test passed: Scandinavian $3000 → 4-piece bundle ($2006) → stock → 15% discount request → transfer → work item arrived in Omni-Channel. Check: bundle total not visible next to the buttons; make the total part of the text.
- Repo sync needed (Claude Code): agent Script V2 (connection block), the Omni-Channel flow, the console app + utility bar, the permission set (presence statuses), Messaging channel/deployment if retrievable. Never commit the agent user's username.
- **T24 / T13 / T12 CLOSED (2026-10-29, ~8 PM):** full loop tested: shopper asks for a person → escalation message + "Transfer requested" → flow creates Case 00002409 and links it to the session → Home Advisor Queue → Omni-Channel → Accept → console page `Home_Advisor_Messaging_Session` (Highlights, Conversation, Record Detail with Case link) → rep reply delivered to the shopper. Agent Version 3 active (escalation instructions call the tool). PRs #40 and the follow-up merged.
- **Next session (2026-10-30):** (1) storefront design for Home Advisor Store (banner, 3 brands, room shortcuts, chat Branding in the deployment, then publish with a description); (2) the rep name shown to the shopper is "OrgFarm E": set a nickname/display name like "Leandro (Home Advisor)" before the demo; (3) observability: Agentforce Analytics prerequisites; (4) teammates as reps (Service Cloud User, App Access permission set, console app; with T21); (5) hub/board: mark T12, T13, T24 Done; (6) bundle total visible next to the buttons; over-budget finding ($2207 vs $2000); (7) T09 140-case run; (8) HTML pages online (Lovable or Netlify Drop) after a public-safe review.
- **Data 360 review (raised by Leandro, 2026-10-29; extends T07):** re-read the Capstone requirements (Participant Guide, use case, rubric) to confirm how much Data 360 must be used and justified, then pick the scope. Ideas to evaluate:
  1. Agentforce Data Library (ADL) + Intelligent Context with RAG for FAQs/policies; maybe a Web Crawler on the FAQ page of the Home Advisor Store site.
  2. Data 360 as a data lake: simulated purchase or furniture production data (SAP-like), generated by us and ingested from AWS (S3) or Google Cloud (BigQuery).
  3. Identity Resolution, Semantic Layer with LTV, and Calculated Insights (personalization and BVS metrics).
  Reuse the FDE Ready workshop material (Data Library, Intelligent Context search index/retriever, custom KPIs/Semantic Model). Check sandbox licenses and credit cost first; T23 (hibernate Data Cloud) depends on this decision.
- **Decision (2026-10-30): Data 360 is NOT in the 3-month pilot.** The case's pilot needs (products, orders, design guidance, catalog API, 30-min context, 20%/90%) are met with CRM + Apex + API; adding Data 360 would add credits and complexity with no pilot benefit, and real-time order status belongs to an OMS/ERP API, not to Data 360. Data 360 enters at the 12-month Design Consultant phase (unified profile across brands/stores/channels, Identity Resolution, LTV Calculated Insight); RAG (ADL/Intelligent Context) when content volume grows, or earlier only if the T09 run shows FAQ/design failures from weak retrieval. The external data lake (S3/BigQuery) stays as architecture/roadmap explanation only. This satisfies rubric area 2 Level 3 "clearly explained".
- **KPI journey (2026-10-30, approved by Leandro):** single source `tools/generators/usecase/kpis.py` (fictional retailer: 40,000 contacts/month, 75% common inquiries measured in seed data = 30 of 40 cases, $6.50 per contact, $1,150 AOV). Targets 3/6/12 months: deflection 20/30/40%, accuracy ≥90/93/95%, latency p95 <6/<5/<4 s (today 9.1 s measured, slowest pilot test), context 100%, handoff ≤25/20/15%, CSAT 4.2/4.4/4.5, AOV +5/8/12%. Savings before consumption cost: $39k / $58.5k / $78k per month (~$936k/yr at 12 months). Shown in the use case page (new section "KPIs: 3, 6, 12 months", with measured/assumption tags and KPI definitions = T20 draft) and in **Technical Solution V7** (new slides 13 "KPI Journey" and 14 "What the Pilot Is Worth"; slides 1, 2, 5, 12, 15, 16 updated for T24). Generator: `tools/generators/decks/edit_v7.py`. To do: hub links V6 → V7, move V6 to `05 Previous Versions/`, reuse the 2 slides in the final Capstone-template deck (T16), BVS (T03) and consumption cost (T04).
- **Project Hub simplified (2026-10-30):** `index.html` now = Status, Tasks, Materials (only use case page, PROJECT_STATE, deck V7, Build Brief V6, 140-case suite, guide PT/EN, live demo links for the store site and console, board and PRs), Rubric, Presentation, Timeline, Team. Removed: official rules section (they live in the use case page), previous versions, README, CONTRIBUTING, deploy guide, Agent Script, pilot CSV and test catalog cards. Tasks: T12, T13, T24 Done; T03, T06, T07, T20 In progress; new T26 storefront, T27 observability, T28 bundle budget/total fix, T29 teammates as reps + rep display name (29 tasks, 8 done).
- **V7 deliverables (2026-10-30):** (1) `01 Build Brief/Build Brief - Team 1 Home Advisor V7.pptx` (official Build Brief template: escalation live, KPI targets in Purpose/Expected Value, the template's Live Demo slide added back, official Salesforce logo from the template on the title; generator `tools/generators/decks/edit_bb_v7.py`, logo in `decks/assets/salesforce_logo.png`). (2) Technical deck V7 now also has the logo on the title slide. (3) **`Home_Advisor_Capstone_Guide_V7.html`** = one bilingual file with PT/EN toggle (replaces the two V6 files): T24 channel and handoff steps in section 16, new troubleshooting rows (escalate without transfer, flow:// format, queue member, Chrome cache, presence statuses), KPI section + Data 360 section after section 12, Agent Script shown as Version 3 (username masked); generator `tools/generators/guide/build_v7.py` (reads the V6 guides). Hub and use case page link to the V7 guide. Note: the template Leandro attached on 2026-10-30 is the **Build Brief Template**; the **Capstone Slide Deck Template** for the final deck (T16) is still to get.
- **T09 done (2026-10-30):** Testing Center suite "Home Advisor V6 full", agent Version 3, Turn-Level, Live Mode, 140 cases, scorers Response, Subagent, Action, Latency. Export `tests/results/full_v3_2026-10-30.csv`, triage `tests/results/full_v3_2026-10-30_triage.csv`.
  - **Results:** responses **117/140 = 84%**, subagent 119/140 = 85%, actions 126/140 = 90%, all three 104/140 = 74%. Response by category: Functional 59/72, Edge 18/19, Guardrail 7/12, Adversarial 10/12, Regression 8/8, Trust & Safety 15/17. Latency p50 3.6 s, p95 8.8 s, max 9.0 s (target p95 < 6 s).
  - **Triage of the 23 response failures:** 11 test expectations (6 outdated by V3, where escalation now transfers with no text and the Testing Center shows "User requested escalation to human"; 2 conflict with the design, damage and missing parts go to a person; 3 too strict) → **128/140 = 91%** once fixed. 12 real agent gaps: **8 FAQ retrieval** (care, warranty, showroom, payment, assembly, Hawaii) and 4 instructions (brands list T027, order change asks for email T098, bulk order request T103, unsupported style T082).
  - **Root cause of the FAQ gap (lesson 19):** `FaqSearchAction` filtered `Brand__c = 'All' OR :brand`, so brand-specific care FAQs (leather = Foundry & Oak, oak/pine = Nordhaus, walnut = Casa Lume) were never found without a brand; words of 3 letters (pay, oak) were dropped; common words (furniture) tied the ranking. **Fix ready in the iCloud copy (not deployed):** search every FAQ when no brand is given, keep 3-letter words, stopwords, 5-letter stems, question matches weigh double, top 3; 2 new Apex tests (`faqFindsBrandSpecificCareWithoutBrand`, `faqMatchesShortKeywords`). Simulated on the 20 FAQs: every failing question now gets the right FAQ in the top 2. Also 7 of 12 adversarial/guardrail inputs were stopped by Agentforce built-in topics `Prompt_Injection` and `Inappropriate_Content` before our subagents.
  - **T28 / agent V4 prepared (2026-10-30, not applied yet):** repo `HomeAdvisor.agent` now holds the V4 Script (brands, styles and rooms in system instructions; router sends order changes to escalation and replies itself to bulk-order and catalog-scope questions; unsupported style lists the 5 styles; FAQ must call lookup_faq; bundle total first and within budget). `Room_Bundle_Summary` XML has the new rules (apply as a new prompt template version in Prompt Builder). Local `HomeAdvisor_revised.agent` = same V4 with the real agent user, for pasting in Builder (never commit it). Regression `tests/home_advisor_regression_t28.csv` now has 9 cases. Apply only after the V7 and golden set runs on Version 3 finish.
  - **V7 suite:** `tests/home_advisor_testing_center_v7.csv` + `_catalog_v7.csv` (22 expectations calibrated: escalation transfers, platform topic names, relaxed strict cases), generator `tools/generators/tests/calibrate_v7.py`. Rerun after the FAQ and Script fixes (agent V4).
  - **Script fixes to add with T28 (agent V4):** system instructions list the 3 brands; order_status: "If the shopper asks to change, cancel or update an order, say you cannot change orders and offer a team member; do not ask for the email"; "Verify one order at a time; never list orders by status or for other customers"; product_recommendation: unsupported style → list the 5 styles; faq_policies: "Never say you do not have the information unless lookup_faq returned nothing in this turn."
- **T19 golden set ready (2026-10-30):** `04 SFDX Project/tests/home_advisor_golden_set_30.csv` (+ `_catalog.csv`, IDs GS-01..GS-30), generator `tools/generators/tests/golden_set.py`. The 30 questions are the 30 historical common inquiries in the seed cases (14 order status, 9 product questions, 7 delivery/returns FAQ), with expected answers checked against the seed data (orders, emails, carriers, dates, colors, dimensions). Accuracy KPI = share passing the Response Assertion; subagent/action results are diagnostic. Run as a separate suite "Home Advisor golden set" with the same 4 scorers.
- **Panel Q&A drill (T18):** 12 questions with short answers and owner (DS or FDE) added to the demo runbook, section "Panel Q&A".
- **T28 fix prepared (apply in the org when there is time):** (1) Prompt Builder → Room_Bundle_Summary → new version, replace the rules with: "Pick 2 to 5 products that work together. The total MUST be at or below the budget: add the prices before answering. If no 3-piece set fits, give the best set within the budget and say the budget is tight; never present a set above the budget as the main bundle. Start with one sentence that gives the total and the budget, then list each piece with code, name, price and why it fits. Do not invent products, prices, stock or delivery dates. Do not offer discounts. Under 150 words, friendly tone." Activate. (2) Agent New Version (V4), subagent product_recommendation, instruction line "Present the bundle…" → "Present the bundle: first one sentence with the total and the budget, then the pieces with code, name and price. Never present a total above the budget. Only mention products, prices and totals that come from these results." Commit, activate. (3) Run `tests/home_advisor_regression_t28.csv` (3 cases) and add them to the full suite. Also remove unused variables (former T22).
- **Final deck V7.1 (2026-10-30):** full review: speaker notes on all 19 slides; roadmap phases named Pilot / Expand / Vision with months 0-3, 3-6, 6-12 (same as kpis.py); slide 15 cards realigned for the 2-line "Edge / Regression" title, latency gap line added; slide 18 opens with "Our answer: yes, ready for UAT, with three steps"; slide 10 notes say 5 Apex actions. File `06 Capstone Presentation/Capstone Presentation - Team 1 Home Advisor V7.1.pptx`; V7 moved to `05 Previous Versions/`. Google Slides in Drive is the presentation copy.
- **Final Capstone deck V7 (2026-10-30, T16 in progress):** official **Professional Builder Capstone Presentation Template** (Google Slides `1QfG8VwtBgeot-XQnB9YJHpoeKe2PyeVbd2HocXaw7p0`, shared in the cohort Slack; Team 1 copy "Team1 Professional Builder Capstone Presentation" in Leandro's Drive, folder Seattle). Filled all 19 slides → `06 Capstone Presentation/Capstone Presentation - Team 1 Home Advisor V7.pptx` (generator `tools/generators/decks/build_final.py`, template copy in `decks/assets/capstone_template_team1.pptx`, architecture image `decks/assets/architecture_v7.png`). Open items on the slides: team roles `[role]` (T15) and `[result of T09]` on Testing Approach. Note: the template earlier attached in chat was the Build Brief Template; Build Brief = Day 1 peer review (not scored), final deck = Day 5 panel (scored).
- **Consumption model (T04), in kpis.py:** 20 Flex Credits per action (Agentforce pricing page; 30 for voice), $0.005 per credit list ($500 per 100K, pricing guides; confirm on the order form), 3 actions per chat (assumption from traces), chats = deflected / (1 − handoff). Pilot (3 months): 8,000 chats, 480K credits ≈ $2,400 a month vs $39K saved → **$439K a year net**; 12 months ≈ $885K a year net. FTE: 6,000 deflected × 8 min / 160 h = **5 FTE** at 3 months, 10 at 12 months (redeployed, not cut). Recommendation: Flex Credits for the pilot, AELA when usage is predictable.
- **Demo runbook (2026-10-30):** new 4th HTML `Home_Advisor_Demo_Runbook.html` (same V7 header, EN/PT): roles (Driver, Narrator, Rep, Backstage; names in Seattle), 8-item checklist, 9-step script (~9 min) with click/phrase, expected answer, what to say, rubric item, time and role; recovery plan; demo data (orders, emails, SOF-001/SOF-004). Linked from the hub (Materials), the use case page ("What is still open") and guide section 11. Generator `tools/generators/runbook/build_runbook.py`. `guide/build_v7.py` now reads the V6 guides from `05 Previous Versions/` when they are not in the root.
- **T26 live (2026-10-30):** deployed (PR #49, 2/2), placed on Home in Experience Builder above Embedded Messaging, published. Tested in incognito: images load for guests; `embeddedservice_bootstrap.utilAPI.launchChat()` **works on the LWR site** (the chat opens by itself); the hint bar shows the sentence and Copy works; pasting "I want to furnish my living room" starts the style question with adaptive buttons. The sentence is not sent automatically (shopper pastes or types it). Optional later: chat Branding colors in the deployment.
- **T26 storefront built (2026-10-30):** LWC `homeAdvisorStorefront` (targets lightningCommunity__Page/Default; no Apex, so no guest data access needed) + static resource `HomeAdvisorStoreAssets` (zip of 17 original SVG illustrations, cacheControl Public). Sections: top bar, hero "Rooms that feel like you" with quick-start chips, Shop by room (4), Our brands (3), Featured pieces (8 real catalog items: SOF-001, SOF-003, SOF-006, BED-001, DIN-003, DSK-002, TBL-001, LMP-001 with price, code, stock), Visit a showroom, footer "fictional store". Every button calls `embeddedservice_bootstrap.utilAPI.launchChat()` when available and shows a hint with the sentence to type (copy button). Menu scrolls with data-id (LWC scopes ids). Generator `tools/generators/storefront/` (art.py, build_storefront.py, preview.html). Leandro chose original illustrations (no stock photos, no AI images).
- **Task list trimmed (2026-10-30):** merged T11 → T27 (latency in observability), T17 → T18 (Q&A in the rehearsal), T21 → T29 (team access: GitHub + reps), T22 → T28 (Script fixes). Now 25 tasks, 8 done, 17 open, each with a phase = GitHub milestone: **Before onsite** (T03, T04, T05, T06, T07, T09, T19, T20, T26, T28), **Onsite** (T14, T15, T16, T18, T27, T29), **After approval** (T23). Owners will be assigned in person in Seattle (Leandro travels 2026-10-31). Source: `tools/generators/hub/tasks.py` (PHASE, MERGED).
- **All deliverables on V7 (2026-10-30).** The three HTML pages share one header (`tools/generators/header.py`): version badge, title, subtitle with "Version V7 · date", team line; Salesforce logo on the right with the EN | PT switch below it; English is the default (`#lang=pt` opens in Portuguese). To bump the version, change `VERSION` and the dates in `header.py` and rebuild the three pages.
- **Deliverables map:** decks = Build Brief V7 (Day 1 peer review) + Technical Solution V7 (working deck; KPI slides 13-14 to reuse in the final deck); HTML = `index.html` (Project Hub, management), `Home_Advisor_Capstone_Use_Case.html` (business: challenge, scenes, KPIs), `Home_Advisor_Capstone_Guide_V7.html` (technical). Final presentation = Capstone Slide Deck Template (T16), not yet received.
- **Next: storefront** for Home Advisor Store with product and store images (fictional furniture and a fictional store) and more functionality; Leandro asked for it after the KPI work.
- **Data 360 finding (2026-10-30, from the Participant Guide rubric):** not a minimum requirement (Level 2), but **Rubric area 2, Level 3 (our target) says "Data 360 integration demonstrated or clearly explained."** No other Data 360 requirement in the guide, the use case or the kickoff decks/transcript (kickoff deck has a hidden "[Placeholder] Data Set Guidance" slide, TBD). Same area, Level 4: omni-channel deployment demonstrated (done with Enhanced Chat). Area 3, Level 4: Splunk trace referenced. Proposed scope, pending Leandro's decision: (A) build ADL + Intelligent Context (RAG) for FAQs, policies and design guides (ties to the 90% accuracy KPI and the Lennar knowledge-latency lesson; measure latency vs the current SOQL FaqSearchAction); (B) light build: CRM data streams (Contacts, Demo Orders) → Identity Resolution → one Calculated Insight (LTV) for personalization and the BVS; (C) explain only (architecture + roadmap): Zero Copy / external lake with SAP-like production data from S3 or BigQuery for delivery ETAs. FDE workshop gotchas to expect: search index takes up to 15 min ("Ready" before testing the retriever; "Internal Server Error" while processing is harmless); Data Library UI uses "Add Data → Upload Files"; Calculated Insight aggregation needs Field Type "measure" + Data Type "number"; Semantic Model formulas must use the Data Object's exact name; Safari limits metric filters to two (use Chrome).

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
