# Prompt: build the 4 Capstone project pages (Hub, Use case, Technical guide, Demo runbook)

Copy everything below the line into Claude (or another AI assistant). Fill in the `[brackets]` first, or let the assistant ask you for them. Never paste passwords, tokens, login URLs, org usernames or real customer data.

---

You are helping my team build the control and information pages for our **Salesforce Professional Builder Onboarding Capstone**. The panel plays a **CTO at the UAT stage** asking "Is this ready to proceed to UAT?". We are scored on 6 rubric areas: Use Case Identification & Relevance, Solution Design & Walkthrough, Testing Suite, Security Measures, Business Impact & Consultative Readiness, and Strategic Presentation & Communication.

## Our project

- **Team:** [Team number]. Members and roles: [Name, Deployment Strategist (DS)], [Name, Forward Deployed Engineer (FDE)], …
- **Use case:** [official use case title], company short name [e.g. HFR]
- **Official requirements and KPIs from the case:** [paste them, e.g. "deflect 20% of common inquiries and reach 90% accuracy in 3 months"]
- **What we built:** [agent built in New Agent Builder with Agent Script; subagents; actions (Apex, Flow, prompt templates); channel (e.g. Enhanced Chat on an Experience Cloud site); handoff (e.g. Omni-Channel flow that creates a Case)]
- **Data:** [objects and record counts; all fictional]
- **Test results:** [suite size and pass rate; golden set result; latency p95; Apex tests]
- **Business numbers:** [baseline volume, cost per contact, targets at 3, 6 and 12 months, consumption model]
- **Links:** [repo, shared drive folder, final deck]
- **Presentation date and length:** [e.g. Fri, 50 min = 30-35 min presentation + 15-20 min Q&A]

## What to build

Four **self-contained HTML pages** in English (optional EN | PT or EN | ES switch in the header, English as the default):

### 1. `index.html`: Project Hub (management view)

- **Where we are:** 4 status cards (e.g. Apex tests, golden set %, channel live, tasks done) and a 3-line note with what is done and what is left.
- **Tasks:** a table with ID, phase (before onsite / onsite / after approval), owner, status (To do / In progress / Done) and a "done when" line, plus filter buttons (All, To do, Done, High priority).
- **Materials:** cards linking to every deliverable (decks, the other 3 pages, test files, PROJECT_STATE).
- **Rubric:** the 6 areas with our honest level today (1 to 4), the evidence and the gap to the next level.
- **Presentation:** the agenda blocks with presenter and minutes per block (equal parts, about 8 min each).
- **Timeline:** milestones up to the presentation day.
- **Team and workflow:** roles and the working rules (branch and pull request, who approves, agent version freeze).

### 2. `use_case.html`: Use case (business view)

- The business challenge with numbers, and the personas.
- Official requirements versus our solution: covered, partial, pending.
- **KPI journey** table: today, 3, 6 and 12 months. Tag every value as `measured`, `case target`, `our target` or `assumption`.
- The business value math written out (volume × % × cost = savings; consumption cost; net value; FTE freed).
- Definitions (common inquiry, deflection, accuracy) and the rubric explained in plain words.

### 3. `technical_guide.html`: Technical guide (build view)

- An architecture diagram as inline SVG (channel → router → subagents → actions → data).
- A subagents and actions table: what each one does and which Apex, Flow or prompt template sits behind it.
- The data model, the security layers (platform access, agent guardrails, Trust Layer) and the agentic design patterns used.
- **Testing:** the full suite versus the golden set (what question each one answers), results per category and the fixes made.
- Deploy steps, org configuration, troubleshooting and lessons learned.

### 4. `demo_runbook.html`: Live demo runbook

- **Roles:** Driver (types in the chat), Narrator (talks to the panel), Rep (accepts the handoff in the console), Backstage (has the Builder Preview open as plan B), with a name in each.
- A checklist for the 5 minutes before the slot.
- The script, step by step: the exact phrase to type, the expected agent behavior and the KPI it proves.
- A recovery plan (what to do if the chat does not load, the handoff does not arrive or an answer is wrong).
- **Panel Q&A:** 15 to 20 likely CTO questions, each with a short evidence-based answer and an owner.
- The demo data to use (fictional order numbers, emails and products).

## Rules

1. **One shared header** on all 4 pages: version badge, title, subtitle with "Version Vx · date", team line, logo and language switch in the same place. Use the same colors and fonts everywhere.
2. **One source of truth for numbers:** keep KPIs, test results and tasks in one data file (JSON or Python) and generate the pages from it with a small script, so a number changes in one place only.
3. **Self-contained:** inline CSS and JS, inline SVG, no external CDNs or fonts. The pages must work offline and inside a Google Sites full-page embed.
4. **Links:** relative links between the 4 pages; external links open in a new tab.
5. **Security:** no passwords, tokens, login URLs, org usernames or real customer data. Fictional data only, emails on example.com.
6. **Honest content:** never invent results. If a number is pending, say "pending" and name the task that will produce it.
7. **Readable:** plain, short sentences, tables for comparisons, works on a laptop screen and prints cleanly.
8. Keep a `PROJECT_STATE.md` (what exists, decisions, results, lessons, what is next) and update it whenever a page changes.

## How to work

1. First ask me for anything missing in "Our project". Do not guess numbers.
2. Build the shared header and the data file, then the **Hub**. Show it to me before the other pages.
3. Then build the Use case, the Technical guide and the Demo runbook, and check that every number matches the data file.
4. At the end, list what each page contains and what is still pending.

**Optional, sharing with the team:** publish the 4 pages on Google Sites (one page each, *Insert > Embed > Embed code*, full-page embed), restricted to our company domain. Rewrite the links between pages to the Sites page URLs before pasting.
