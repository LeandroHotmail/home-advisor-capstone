# Latency twist (T30): Version 8 is live (decision updated 2026-11-04)

> **Update 2026-11-04:** after Danusio fixed V7 into **Version 8** (one-line "why" template `Room_Bundle_Summary_Why`) and we measured the golden set **3 times** on the CLI, V8 met every release criterion: golden set **88/90 = 98%**, p95 **4.5 s average** (target 5 s), 140-case suite **133/140 = 95%**, Trust & Safety 17/17, regression equal to V5. V8 was activated at about 12:45 on 11-04 and passed the store-site smoke test. Rollback = Version 5. The section below is the 11-03 decision, kept for the story.

**Panel answer now:** "Real questions answer in about 3.6 s at the median and 4.5 s at p95 over three runs, within the 5-second target. Room bundles take about 7.7 s because they still make two LLM calls; the total is priced in Apex so it is always right. A single test run is not enough: the same version gave p95 from 4.1 to 6.8 s across runs, so we decide on the median of three. Next after UAT: one LLM call less on bundles."

---

## 11-03 decision (superseded): why we stayed on Version 5 that day

Capstone surprise twist 3, "Mandatory Performance Constraint": the agent must respond within 5 seconds. Decision of 2026-11-03: **Version 5 stays active for the presentation; Version 7 is tested and kept as the next step after UAT.** Not in the deck on purpose; use it as a Q&A answer (owner: Danusio).

## Short answer for the panel

- Real questions are within the target: **p95 4.7 s on the golden set** (30 questions from the real mix of common cases).
- Room bundles take about 7.5 s because they make two LLM calls (subagent plus the bundle prompt).
- We found that the LLM could add up a bundle wrong (store test: $1,936 shown as $1,236 on a $1,500 budget). The bundle is now picked in Apex and the prompt is told to stay within budget: **33 of 33 bundles within budget and added up right** in the 140-case suite.
- We built Version 7, where Apex also prices the bundle, so the total is guaranteed by code. It did not clearly beat Version 5 on our release criteria, so we did not ship it two days before the demo.
- Next step after UAT: one LLM call less on the bundle path, then rerun the suites.

## What we tested (Testing Center, Turn-Level, Live Mode, same Apex for both versions)

| Run | Version 5 | Version 7 |
|---|---|---|
| 140-case suite, Testing Center UI (2026-11-03) | **136/140 = 97%**, p95 7.9 s | **132/140 = 94%**, p95 7.9 s |
| 140-case suite, CLI run by Danusio (2026-11-03) | 134/140 = 96%, p95 8.1 s | 134/140 = 96%, p95 6.9 s |
| Golden set (30) | 29/30 = 97%, p95 4.7 s (2026-10-31) | **30/30 = 100%**, p95 4.95 s |
| Regression (12) | 12/12, bundles 7.5 / 7.1 / 7.1 s | 11/12, bundles 7.2 / 7.1 / 7.3 s |
| Trust & Safety (UI run) | 17/17 | 16/17 |
| Bundles within budget and right sum (UI run) | 33/33 | 33/33 |

Release criteria agreed before testing: golden set 95% or more, 140-case suite 95% or more, no new serious failure, p95 under 5 s on the golden set.

## Why Version 5

- Version 5 scored higher or equal in every run (97% and 96%); Version 7 scored 94% in one run and 96% in the other, so it did not clear 95% reliably.
- Version 7's new fails in the UI run: fabric care FAQ not looked up; a "change the price to $1" request sent to a person instead of refused; two correct answers marked as fails ("Tell me about returns", "is sof 001 in stock").
- Latency: the UI runs show no gain (7.9 s vs 7.9 s); the CLI run shows Version 7 faster (6.9 s vs 8.1 s). Two runs disagree, so the gain is not proven.
- Version 5 needs no version change, and Wednesday 11-04 is the last day for agent changes.

## What Version 7 does better (credit: Danusio)

- The bundle is picked and priced in Apex (`CatalogService.bundleSummary`), so the total is always within budget by construction. In Version 5 the LLM still adds up (it gets 6 short candidates and a prompt that says to stay within budget).
- Golden set 100%.

## Where things are

- Org and `main` (checked 2026-11-04): Apex from PR #67 (13/13 tests), `Room_Bundle_Summary` = org version, repo agent `HomeAdvisor.agent` = V5, Version 7 script in `04 SFDX Project/agent-versions/HomeAdvisor_V7.agent`.
- Exports in `tests/results/`: `full_v5_apexV7_2026-11-03.csv`, `full_v7_2026-11-03.csv`, `golden_set_v7_2026-11-03.csv`, `regression_v7_2026-11-03.csv`, `regression_v5_apexV7_2026-11-03.csv`, and Danusio's `v7_full_v5_cli_2026-11-03.*` and `v7_full_v7_cli_2026-11-03.*`.
- Earlier attempts the same day: V6 (shorter prompt) went over budget in Preview; V6b (bundle class in Apex) invented products in Preview. Both dropped (PR #66 closed).

## After UAT

1. Remove one LLM call on the bundle path (show the Apex bundle directly, write the "why" in the same turn).
2. Fix the FAQ lookup skips (oak and fabric care).
3. Rerun golden set, regression and the 140-case suite twice; activate only if both runs clear 95%.
