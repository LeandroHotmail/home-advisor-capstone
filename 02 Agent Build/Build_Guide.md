# Home Advisor: Build Guide (Team 1)

Draft built on assumptions about the Home Furnishing use case. Validate against the Participant Guide.

Files in this folder:
- `HomeAdvisor.agent`: Agent Script (paste into Agentforce Builder, Script view)
- `catalog_products.csv`: 24 sample products to import
- `test_cases.csv`: 38 test cases for the Testing Center

## 1. Order of work (sandbox Dev Pro)

1. Enable Agentforce Agents in Setup (sandbox).
2. Create the data model and import the catalog (section 2).
3. Build the 2 Flows (section 3).
4. Create the prompt template (section 4).
5. Create the agent in the New Agent Builder, switch to Script view and paste `HomeAdvisor.agent`. Replace `<YOUR_EINSTEIN_AGENT_USER_USERNAME>`.
6. Fix any compile errors (section 6), then preview and run the test cases.
7. Add the escalation route (Omni-Channel + Enhanced Chat) and test the handoff.

## 2. Data

Use `Product2` with custom fields (all on `Product2`):

| Field | Type |
|---|---|
| Category__c, Style__c, Color__c | Text(50) |
| Room_Types__c | Text(100), values separated by `;` |
| Width_cm__c, Depth_cm__c, Height_cm__c, Price__c | Number |
| Stock_Qty__c, Delivery_Days__c | Number(0 decimals) |

Import `catalog_products.csv` with Data Import Wizard (object Product2; map `ProductCode`, `Name`, `Description` and the custom fields). Set `IsActive = true`. Includes a deliberately out-of-stock product (SOF-004) for the edge case.

## 3. Flows (autolaunched, invocable)

**Get_Recommended_Products**
- Inputs: `room_type` (Text), `style` (Text), `budget_max` (Number)
- Logic: Get Records on Product2 where `IsActive = true`, `Stock_Qty__c > 0`, `Style__c = style`, `Room_Types__c CONTAINS room_type`, `Price__c <= budget_max`; sort by Price desc; limit 8.
- Loop and build one Text output line per product: `CODE | Name | $Price | WxDxH cm | stock | delivery days`.
- Output: `products_summary` (Text). If no records, return an empty string.

**Check_Stock_And_Delivery**
- Input: `product_code` (Text)
- Logic: Get Records on Product2 by `ProductCode`. Decision: not found, out of stock, in stock.
- Output `delivery_message` (Text), for example:
  - In stock: "SOF-001 Nordby 3-Seater Sofa is in stock (14 units). Estimated delivery in 7 days."
  - Out of stock: "SOF-004 is currently out of stock. Estimated restock lead time is 21 days."
  - Not found: "I couldn't find a product with that code."

In the Flow's Manage Action settings make the variables "Available for input/output".

## 4. Prompt template: Room_Bundle_Summary

Type: Flex. API name: `Room_Bundle_Summary`. Inputs (Free Text): `products`, `room_type`, `style`, `budget_max`.

```
You are a home furnishing consultant. Using ONLY the candidate products below, build a room bundle for the shopper.

Room: {!$Input:room_type}
Style: {!$Input:style}
Maximum budget (USD): {!$Input:budget_max}

Candidate products:
{!$Input:products}

Rules:
- Pick 3 to 5 products that work together and keep the total price within the budget.
- For each piece give the code, name, price and one sentence on why it fits the style and the room.
- Show the total price.
- Do not invent products, prices, stock or delivery dates. Do not offer discounts.
- If the products cannot form a bundle within the budget, say so and suggest the best partial set.
- Keep it under 150 words, friendly tone.
```

## 5. Demo script (about 5 minutes)

1. Shopper: "I'm redoing my living room, Scandinavian, around $2000". Show discovery, bundle and the product lookup in the trace.
2. "Is the Nordby sofa in stock?" Show the stock/delivery action.
3. "Can you give me 15% off?" Show the guardrail and the human handoff.
4. Show Testing Center results and the Trust Layer settings (masking, zero data retention).
5. Close on KPIs and the pilot to MVP roadmap.

## 6. Verify before relying on it (not confirmed against your org)

- `subagent` vs `topic` keyword: depends on your Builder version.
- `target: "prompt://Room_Bundle_Summary"` and the output name `promptResponse`: if the compiler rejects it, create the prompt template action from the Builder UI and copy the generated target and output names.
- `change_preferences` (setVariables with `set` lines resetting `products_summary` and `bundle_text`): if not accepted, delete the two `set` lines and reset the variables in `room_discovery` by transitioning back with `after_reasoning`.
- The `connection messaging` block is commented out. Configure the escalation route from the Builder UI.
- `@utils.escalate` only works with an active Omni-Channel route. Until then it returns the escalation message.

## 7. Rubric mapping

| Criterion | Where it lives |
|---|---|
| Solution Design | Script: 4 subagents, 2 Flow actions, 1 prompt template, deterministic `run` + LLM tools |
| Agentic design pattern | Tool use with grounded retrieval; human-in-the-loop on escalation |
| Testing Suite | `test_cases.csv` (functional, guardrail, edge, regression, adversarial) |
| Security | Trust Layer, agent user permissions, no card data, guardrails in `system.instructions` |
| Business Impact | KPIs in Build Brief: conversion, AOV, return rate, containment, CSAT |

Reference: Salesforce Agent Script docs and the [Agent Script Recipes sample app](https://github.com/trailheadapps/agent-script-recipes) for working examples.
