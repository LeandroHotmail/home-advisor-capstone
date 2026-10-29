import sys
sys.path.insert(0, '.')
from deckedit import Slide
from common import diagram, T, F

R = 'ts'
log = []

def S(name):
    return Slide(R, name)

# 1 Title
s = S('slide1.xml')
s.text(863, ["Leandro de Carvalho · Danusio Guimarães Filho", "Gabriel dos Santos · Cael Tarifa"])
s.text(865, ["Capstone Technical Walkthrough V6"])
log.append(s.notes("Intro: team, use case and what we built. V6 = deployed and tested in a sandbox on 2026-10-28. Say who presents which section."))
s.save()

# 2 Architecture
s = S('slide4.xml')
diagram(s)
s.text(903, ["From shopper question to answer in five subagents"])
s.text(908, [
    [("Archetype: ", T), ("customer-facing service agent.", F)],
    [("Reasoning: ", T), ("Agent Script; router on every message; Apex actions as tools.", F)],
    [("Pattern: ", T), ("tool use with grounded retrieval; verify-then-act; human-in-the-loop.", F)],
    [("Tradeoff: ", T), ("one channel, mock catalog API.", F)],
])
log.append(s.notes("Walk the diagram top to bottom. The router runs on every message and picks the flow. Five subagents, four Apex actions used as tools, one prompt template. Discovery was merged into recommendation after the sandbox tests. The catalog API is a mock by design; the Omni-Channel route is still to configure."))
s.save()

# 3 Hybrid reasoning
s = S('slide2.xml')
s.text(875, ["The router runs on every message. Deterministic code guards the critical steps; the LLM fills the tool inputs from the conversation."])
s.text(878, ["Router picks the flow on every message.", "OrderStatusAction re-checks identity itself.", "Prompt sees only catalog results."])
s.text(881, ["Understands asks like “scandi, about 3k”.", "Fills tool inputs from the chat.", "Writes the bundle; chooses tools."])
log.append(s.notes("Sandbox lesson: a deterministic run only works when its inputs are already in variables. When they come from the conversation, the action must be a tool the LLM fills. Show a snippet of the .agent file and one trace."))
s.save()

# 4 Subagents 1/2
s = S('slide5.xml')
s.text(917, ["DISCOVERY"])
s.text(918, ["Asks only what is missing: room, style, budget.", "Brand is optional.", "Same subagent as the recommendation."])
s.text(921, ["find_products: CatalogSearchAction.", "build_bundle: Room_Bundle_Summary.", "Codes, prices and total."])
s.text(924, ["lookup_stock: StockDeliveryAction.", "Called as soon as a product is named.", "Out of stock: suggests alternatives."])
s.text(927, ["Brand__c on products, FAQs and orders. If the chosen brand has no match in the style, the agent says so and offers the other brands."])
log.append(s.notes("Discovery and recommendation are one subagent since V6: the LLM asks for what is missing and calls the two tools as soon as it has room, style and budget. Tested: living room, budget change, Nordhaus-only bedroom, Industrial dining room."))
s.save()

# 5 Subagents 2/2
s = S('slide8.xml')
s.text(918, ["check_order_status: OrderStatusAction.", "No data before the email matches."])
s.text(921, ["lookup_faq: FaqSearchAction, 20 FAQs.", "Called right away; no match, offer a human."])
s.text(924, ["@utils.escalate.", "Complaints, refunds, discounts, safety, a person.", "Omni-Channel route still to configure."])
s.save()

# 6 Verify
s = S('slide6.xml')
s.text(934, ["Identity check built into the action"])
s.text(937, ["1. Ask for order number and email.", "2. The LLM calls check_order_status.", "3. OrderStatusAction matches the email, then returns the status."])
s.text(940, ["OrderStatusAction re-checks the email itself.", "A wrong email never says which field failed.", "No variable to forget: the check lives in Apex."])
s.text(943, ["Tested: right email, another customer's email, delayed order (apology) and cancelled order with a refund request (handoff): 4 of 4 pass."])
log.append(s.notes("Demo: HA-100001 with bianca.almeida2@example.com (refused), then alex.almeida1@example.com (In Transit). Avoid fake-looking emails such as wrong@example.com: the model treats them as no email."))
s.save()

# 7 Data
s = S('slide3.xml')
s.text(891, ["30 accounts, 40 contacts, 42 products (41 in stock), 60 orders, 40 cases, 20 FAQs.", "Emails use example.com."])
s.save()

# 8 Prompt and guardrails
s = S('slide12.xml')
s.text(937, ["Inputs: products, room, style, budget.", "3 to 5 pieces in budget, total, under 150 words.", "generatePromptResponse://; 2.49 s in preview."])
s.text(940, ["Only catalog data; nothing invented.", "No discounts, safety advice or card data.", "Only offers it can fulfil; shopper's language."])
s.text(943, ["Enforced by system instructions, the router and routing to a human. Tested in the sandbox: discount, safety advice, card data and prompt injection are refused."])
s.save()

# 10 Testing suite
s = S('slide13.xml')
s.text(934, ["Apex 7/7 · Preview 19/20 · Testing Center: 123 cases"])
s.text(937, ["Functional 72 · Edge 19 · Guardrail 12", "Adversarial 12 · Regression 8", "Regression: one case per sandbox finding."])
s.text(940, ["Pilot of 6 cases to calibrate the names.", "Then 123 cases from CSV, by rubric category.", "Multi-turn flows stay in Preview."])
s.text(943, ["Apex 7/7 after assigning the permission set. Preview: 19 of 20 scenarios pass (16 on the first run); 9 findings fixed and retested. Testing Center suite of 123 cases ready: add the pass rate per category after the run."])
log.append(s.notes("Real results from 2026-10-28. The one open Preview scenario is Portuguese input (fix applied, retest pending; the Testing Center is English only). Files in 04 SFDX Project/tests: the 123-case CSV, a 6-case pilot and a catalog with IDs HA-T001 to HA-T123. Run the pilot first to confirm how the Testing Center names Agent Script tools, then the full suite. After the run, replace the last sentence of the Results box with the real pass rate."))
s.save()

# 11 NEW: lessons (copy of slide8)
s = S('slide14.xml')
s.text(914, ["What We Learned in the Sandbox"])
s.text(915, ["9 findings in the first deploy, each fixed and retested"])
s.text(917, ["SYNTAX (BUILDER)"])
s.text(918, ["access: block for the agent user.", "Flat conditions, no nested if.", "Prompt action: generatePromptResponse://.", "API 66.0 for the agent bundle."])
s.text(920, ["BEHAVIOR (PREVIEW)"])
s.text(921, ["The router runs on every message.", "Actions as tools, not run blocks.", "Call the FAQ lookup right away.", "Offer only what the agent can do."])
s.text(923, ["PLATFORM AND DATA"])
s.text(924, ["Permission set before Apex tests.", "Renamed 1 product, added 2.", "Retrieve may bring an older bundle."])
s.text(926, ["LESSON"])
s.text(927, ["Use a deterministic run only when its inputs are already in variables; when they come from the chat, make the action a tool. Open the trace before changing the Script."])
s.save()

# 12 Requirements
s = S('slide10.xml')
s.text(918, ["Product inquiries and order status (tested)", "Initial design guidance (tested)", "Catalog API (mock)", "Multi-brand and guardrails (tested)"])
s.text(921, ["20% deflection: 75% baseline; measure to define.", "90% accuracy: Preview 19/20; golden set next.", "Latency: prompt 2.49 s; end to end not measured.", "Handoff: message only."])
s.text(924, ["Session timeout of 30+ minutes.", "Omni-Channel route.", "Business Value Statement."])
s.text(927, ["Deployed and tested in the sandbox on 2026-10-28. Next: Testing Center, golden set, latency target, session timeout and Omni-Channel."])
s.save()

# 13 Demo flow
s = S('slide7.xml')
s.text(872, ["About seven minutes, every line tested in the sandbox"])
s.text(875, ["“I want to furnish my living room.”, then “Scandinavian”, then “$3000”."])
s.text(878, ["1. One question at a time, then a bundle.", "2. Stock: in stock, out of stock, not found.", "3. Order: wrong customer refused, then verified."])
s.text(881, ["4. FAQ answered without a human.", "5. Context kept across an order detour.", "6. Guardrails refused; results and a fix story."])
log.append(s.notes("Say data is fictional, the API is a mock and the handoff is a message only (no Omni-Channel route yet). Start each block with a fresh Preview conversation. The 30-minute timeout cannot be shown live. The demo must be live (no pre-recorded demo, per the Participant Guide). If the agent misbehaves, open the trace, explain and rerun in a fresh conversation."))
s.save()

# 14 Roadmap
s = S('slide11.xml')
s.text(914, ["Roadmap: Pilot to Design Consultant"])
s.text(918, ["Web chat, 5 subagents, read-only actions, mock API, fictional data."])
s.save()
print("ts ok", log)
