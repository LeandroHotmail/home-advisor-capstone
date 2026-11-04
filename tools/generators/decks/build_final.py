"""Final Capstone deck (T16) on the official Professional Builder Capstone Presentation Template.

Input: assets/capstone_template_team1.pptx (Team 1 copy of the template, 19 slides).
Numbers: usecase/kpis.py. Architecture image: assets/architecture_v7.png (from the technical deck V7).
Usage: python3 build_final.py out.pptx
"""
import copy, os, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "usecase"))
import kpis as K  # noqa: E402

TPL = os.path.join(HERE, "assets", "capstone_template_team1.pptx")
ARCH = os.path.join(HERE, "assets", "architecture_v7.png")
FONT = "Salesforce Sans"
INK, WHITE, LIGHT, NAVY, MUT = "181E2B", "FFFFFF", "90D0FE", "032D60", "5C6B7A"
TEAM = ["Leandro de Carvalho", "Danusio Guimarães Filho", "Gabriel dos Santos", "Cael Tarifa"]
ROLE = {"Leandro de Carvalho": "Deployment Strategist (DS)", "Danusio Guimarães Filho": "FDE", "Gabriel dos Santos": "FDE", "Cael Tarifa": "FDE"}
C3, C12 = K.CONSUMPTION["m3"], K.CONSUMPTION["m12"]
I3, I12 = K.IMPACT[0], K.IMPACT[2]


def k(x):
    return "$%dK" % round(x / 1000)


def sh(slide, sid):
    for s in slide.shapes:
        if s.shape_id == sid:
            return s
    raise KeyError(sid)


def fill(slide, sid, paras, color=INK, size=None, bold=False, space=4):
    """paras: list of paragraphs; a paragraph is a str or a list of (text, bold) runs."""
    s = sh(slide, sid)
    tf = s.text_frame
    first = tf.paragraphs[0]
    size = size or (first.runs[0].font.size.pt if first.runs and first.runs[0].font.size else 12)
    ppr = copy.deepcopy(first._p.pPr) if first._p.pPr is not None else None
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    for r in list(first.runs):
        r._r.getparent().remove(r._r)
    for i, para in enumerate(paras):
        p = first if i == 0 else tf.add_paragraph()
        if i and ppr is not None:
            p._p.insert(0, copy.deepcopy(ppr))
        if i:
            p.space_before = Pt(space)
        runs = [(para, bold)] if isinstance(para, str) else para
        for text, b in runs:
            r = p.add_run()
            r.text = text
            f = r.font
            f.name, f.size, f.bold, f.italic = FONT, Pt(size), b, False
            f.color.rgb = RGBColor.from_string(color)
    tf.word_wrap = True
    return s


def resize(slide, sid, x=None, y=None, w=None, h=None):
    s = sh(slide, sid)
    if x is not None: s.left = Inches(x)
    if y is not None: s.top = Inches(y)
    if w is not None: s.width = Inches(w)
    if h is not None: s.height = Inches(h)


def drop(slide, sid):
    s = sh(slide, sid)
    s._element.getparent().remove(s._element)


def textbox(slide, x, y, w, h, text, color, size=10.5):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    r = tf.paragraphs[0].add_run()
    r.text = text
    r.font.name, r.font.size, r.font.color.rgb = FONT, Pt(size), RGBColor.from_string(color)
    return tb


def retext(slide, sid, text):
    """Replace the text but keep the template run formatting."""
    tf = sh(slide, sid).text_frame
    p = tf.paragraphs[0]
    p.runs[0].text = text
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def build(prs):
    S = prs.slides
    # 1 title
    s = S[0]
    fill(s, 2471, ["Home Furnishing Retailer"], WHITE, 34, True)
    fill(s, 2472, ["Team 1 · AI-Powered Home Advisor"], WHITE, 16)
    fill(s, 2473, [TEAM[0] + ", DS · " + TEAM[1] + ", FDE", TEAM[2] + ", FDE · " + TEAM[3] + ", FDE"], WHITE, 11)
    resize(s, 2473, w=5.6)
    drop(s, 2474)
    fill(s, 2475, ["Capstone Presentation"], WHITE, 18)
    notes(s, "Leandro: Open: who we are and the ask. 'Is this ready to proceed to UAT?' We will show it live and answer with evidence. Handoffs, in slide order: Leandro slides 1-5, Danusio 6-10, Cael 11-15, Gabriel 16-17 (live demo with Leandro driving the store site, then measuring success), Leandro 18-19 (recommendation and close).")

    # 3 challenge
    s = S[2]
    fill(s, 2490, ["Give shoppers instant, accurate and personal help with products, orders and design, so service costs drop and sales grow."], "3FB4FF", 16, True)
    fill(s, 2489, [
        [("Volume: ", True), ("Home Furnishing Retailer (HFR) gets 40,000 service contacts a month across 3 brands; 75% are common questions about orders, products and policies.", False)],
        [("Slow: ", True), ("phone queues of about 8 minutes and email replies in 24 hours frustrate shoppers.", False)],
        [("Generic: ", True), ("no personal design help online, so shoppers leave without buying.", False)],
    ], INK, 13, space=8)
    resize(s, 2489, w=8.4, h=1.5)
    notes(s, "Leandro: Baseline numbers are fictional assumptions except the 75%, which we measured in our case data (30 of 40 cases). The case asks for 20% deflection and 90% accuracy in 3 months.")

    # 4 industry
    s = S[3]
    fill(s, 2499, ["HFR: multi-brand furniture and décor retailer (Nordhaus, Foundry & Oak, Casa Lume), online and in stores.",
                   "Peers: Williams Sonoma serves order status and returns by web chat across brands; Lennar lost shoppers to 12 to 20 s answers."], INK, 10)
    fill(s, 2502, ["Every shopper gets a personal design consultant: from “where is my order?” to a room that fits their style and budget, on any channel, 24/7."], INK, 12)
    fill(s, 2505, [TEAM[0] + " — " + ROLE[TEAM[0]] + " · " + TEAM[1] + " — FDE", TEAM[2] + " — FDE · " + TEAM[3] + " — FDE"], INK, 11)
    resize(s, 2505, w=8.6, h=1.0)
    notes(s, "Leandro: Roles: Leandro is the Deployment Strategist (engagement, business case, deployment); Danusio, Gabriel and Cael are Forward Deployed Engineers (build, tests, demo). Every member presents a part in slide order and explains what they built: Leandro the problem, discovery, the recommendation and the close; Danusio the solution, business impact, roadmap and architecture; Cael deployment, Responsible AI, data, security and testing; Gabriel the live demo and measuring success.")

    # 5 discovery
    s = S[4]
    fill(s, 2529, ["From the official case, the Williams Sonoma and Lennar lessons and our own case data."], MUT, 11)
    fill(s, 2514, ["An agent for product questions and order status, with initial design guidance, on the catalog API."], WHITE, 10)
    fill(s, 2517, ["20% deflection and 90% accuracy in 3 months; session context for 30+ minutes."], INK, 10)
    fill(s, 2520, ["Mock catalog API and fictional data; one web channel; no discounts or refunds by the agent."], INK, 10)
    fill(s, 2523, ["CTO: scale and security. Service: deflection and queues. eCommerce: conversion and AOV."], INK, 10)
    fill(s, 2526, ["Peak season volume; competitors already chat on their sites."], INK, 10)
    fill(s, 2528, [[("Key Discovery Insight: ", True), ("75% of past cases are common questions, so 20% deflection is realistic. But order data needs an identity check and design advice must use only real catalog items, which led to verify-then-act and grounded bundles.", False)]], WHITE, 11)
    pb = textbox(s, 0.44, 3.92, 9.1, 0.35, "Persona: ", INK, 10.5)
    pb.text_frame.paragraphs[0].runs[0].font.bold = True
    r = pb.text_frame.paragraphs[0].add_run()
    r.text = "online shoppers of the 3 brands, mostly on mobile, who want room ideas and fast answers; service reps get only complex cases."
    r.font.name, r.font.size, r.font.color.rgb = FONT, Pt(10.5), RGBColor.from_string(INK)
    notes(s, "Leandro: Persona first: the online shopper of the 3 brands, mostly on mobile, who wants ideas that fit the room and a clear answer on stock, orders and policies without waiting; and the service rep, who should receive only the complex cases, with the summary. The insight is the bridge to the design: high volume of simple questions plus two risks (privacy and invented products).")

    # 6 solution divider
    s = S[5]
    fill(s, 2535, ["One Agentforce agent on the store site that answers, designs, verifies and hands off"], WHITE, 14)
    notes(s, "Danusio: Transition from the problem (Leandro, DS) to the solution (Danusio, FDE). One sentence: one agent, four jobs: answer, design, verify, hand off.")

    # 7 north star
    s = S[6]
    fill(s, 2544, ["We built the Home Advisor, an Agentforce Service Agent on the store website.",
                   "It answers product and policy questions, checks stock, tracks verified orders, builds room bundles from the real catalog and hands off to a person, with a Case, when needed."], INK, 12, space=8)
    fill(s, 2547, ["The pain is a high volume of simple questions and no personal help.",
                   "A router with 5 focused subagents keeps answers fast and accurate; Apex guards identity and data; the LLM handles conversation and design.",
                   "Safer and cheaper than one big prompt, and it grows into the Design Consultant."], INK, 11.5, space=6)
    notes(s, "Danusio: North star: the shopper gets a consultant, the business gets deflection. Each design choice maps to a discovery finding: volume of simple questions (router and fast subagents), privacy (verify inside Apex), invented products (grounded bundles).")

    # 8 business impact
    s = S[7]
    fill(s, 2556, [k(C3["net_year"])], WHITE, 34, True)
    fill(s, 2559, ["20%"], NAVY, 34, True)
    fill(s, 2562, ["%d FTE" % round(C3["fte"])], NAVY, 34, True)
    textbox(s, 0.65, 2.5, 2.5, 0.8, "a year, net of Flex Credits, at the pilot rate; %s at 12 months" % k(C12["net_year"]), WHITE)
    textbox(s, 3.75, 2.5, 2.5, 0.8, "of common inquiries deflected at 3 months (%s a month); 40%% at 12 months" % format(I3[1], ","), INK)
    textbox(s, 6.85, 2.5, 2.5, 0.8, "of service time freed for complex cases at 3 months; %d at 12 months" % round(C12["fte"]), INK)
    fill(s, 2564, [
        [("Show your math: ", True), ("30,000 common inquiries × 20%% = %s deflected × $6.50 = %s a month saved. Cost: %s chats × 3 actions × 20 credits = %sK credits ≈ $%s a month. " % (
            format(I3[1], ","), k(I3[2]), format(C3["chats"], ","), C3["credits"] // 1000, format(int(C3["cost"]), ",")), False)],
        [("Consumption model: ", True), ("Flex Credits (pay per action) for a pilot with variable volume; move to an AELA when usage is predictable.", False)],
    ], WHITE, 10.5)
    notes(s, "Danusio: Assumptions: 40,000 contacts a month, 75% common (measured), $6.50 per contact, 8-minute handle time, 160 h per FTE, 3 actions per chat. Pricing: 20 Flex Credits per action on the Agentforce pricing page; $500 per 100,000 credits list price per pricing guides; confirm on the order form. FTE are redeployed to complex cases, not cut.")

    # 9 roadmap (phase names and months match usecase/kpis.py)
    s = S[8]
    retext(s, 2572, "Phase 1: Pilot")
    retext(s, 2576, "Phase 2: Expand")
    retext(s, 2580, "Phase 3: Vision")
    fill(s, 2573, [[("Months 0-3. ", True), ("Web chat on the store: products, stock, verified orders, FAQs, room bundles, handoff with a Case.", False)],
                   "KPIs: 20% deflection, 90% accuracy, p95 under 5 s.", "Excluded: refunds, order changes, payments."], LIGHT, 10, space=5)
    fill(s, 2577, [[("Months 3-6. ", True), ("Real catalog and order APIs (Named Credential or MuleSoft), returns and delivery rescheduling, mobile app, knowledge articles.", False)],
                   "Trigger: KPIs met for 4 weeks. Targets 30% and 93%."], INK, 10, space=5)
    fill(s, 2581, [[("Months 6-12. ", True), ("Personal Design Consultant: Data 360 profile and LTV for personal recommendations, store appointments, voice.", False)],
                   "Targets 40% deflection, 95% accuracy, +12% AOV."], INK, 10, space=5)
    fill(s, 2583, [[("Why this sequence: ", True), ("prove value on the highest-volume questions with read-only actions first; add actions that change data after accuracy is proven; add Data 360 when personalization needs it.", False)]], INK, 10.5)
    notes(s, "Danusio: Same phases and targets as the use case page (3, 6 and 12 months). Data 360 is not in the pilot on purpose: the pilot needs catalog, orders and FAQs, which live in the org. It comes in Phase 3 for the unified profile, LTV and personal recommendations; RAG earlier only if FAQ content grows or retrieval fails.")

    # 10 architecture
    s = S[9]
    drop(s, 2591)
    pic = s.shapes.add_picture(ARCH, Inches(0.6), Inches(1.43), Inches(5.3), Inches(2.98))
    pic._element.nvPicPr.cNvPr.set("descr", "Architecture: shopper on web chat, agent router on every message, five subagents (discover and recommend, availability and delivery, order status, store FAQ, escalation), data and services layer")
    fill(s, 2594, [[("Archetype: ", True), ("customer-facing Service Agent.", False)],
                   "Router on every message picks one of 5 subagents.",
                   "Apex tools behind a service layer: the mock API swaps for the real one.",
                   "Verify-then-act: identity checked inside the action.",
                   "Patterns: tool use, grounded retrieval, human-in-the-loop.",
                   "Tradeoff: one channel, read-only actions.",
                   [("Why Agentforce: ", True), ("data, Omni-Channel and Trust Layer already in Salesforce.", False)]], INK, 9.5, space=3)
    resize(s, 2592, h=3.85)
    resize(s, 2594, h=3.05)
    notes(s, "Danusio: Archetype: a customer-facing Service Agent (answers, designs, verifies, hands off). Why Agentforce and not a stand-alone chatbot: the catalog, orders, Cases, Omni-Channel and the Trust Layer already live in Salesforce, so the agent reads real data with the user permissions and hands off inside the same console. Agent Script in the New Agent Builder: 5 subagents, 5 Apex actions (catalog, stock, verify, order status, FAQ), 1 prompt template (Room_Bundle_Summary_Why: one line on why the Apex-priced bundle fits), escalation through a connection messaging block to an Omni-Channel flow. Context engineering: variables for room, style, budget and brand keep the context across topics.")

    # 11 deployment
    s = S[10]
    fill(s, 2611, ["Live: Enhanced Chat on the store site, Omni-Channel handoff."], WHITE, 10)
    fill(s, 2612, ["Phase 2: same agent in the app, order notifications."], INK, 10)
    fill(s, 2613, ["Later, internal: reps and store staff ask the same agent."], INK, 10)
    fill(s, 2614, ["Phase 3: Agentforce Voice for order-status calls."], INK, 10)
    fill(s, 2610, [[("Why this deployment approach: ", True), ("shoppers already browse and ask on the web, where most common questions start. One agent serves every surface, so new channels are added without rebuilding it.", False)]], WHITE, 11)
    notes(s, "Cael: Web is live today: Experience Cloud store site with Enhanced Chat, handoff through an Omni-Channel flow that creates a Case. Mobile and Voice reuse the same agent and actions; only the channel changes.")

    # 12 responsible AI
    s = S[11]
    fill(s, 2624, ["Instant answers 24/7; reps focus on complex and emotional cases."], WHITE, 10)
    fill(s, 2627, ["Less human contact for simple questions; some shoppers prefer a person."], INK, 10)
    fill(s, 2630, ["Every handoff becomes a Case: clear data on why shoppers need people."], INK, 10)
    fill(s, 2633, ["A bundle over budget, or advice that sounds like safety guidance."], WHITE, 10)
    fill(s, 2636, ["A person is one message away.", "No invented products, prices, discounts or safety advice.",
                   "Identity checked before order data.", "Answers grounded on catalog and FAQ data.",
                   "17 bias and perturbation tests."], WHITE, 9.5, space=4)
    notes(s, "Cael: Consequence scanning from the Trailhead method. The unintended negative (a bundle over budget) was found in testing. Version 4 added a budget rule in the Script and the prompt template; on 2026-11-03 we found the LLM could still add up wrong, so the bundle is now picked and priced in Apex (CatalogService) and always stays within the budget.")

    # 13 data & integration
    s = S[12]
    fill(s, 2645, ["Product catalog: 42 items, 3 brands, stock and delivery days.", "Orders: 60, with status, carrier and tracking.",
                   "Policy FAQs: 20 answers.", "Contacts and Cases: the deflection baseline.", "All fictional; emails use example.com."], INK, 11, space=5)
    fill(s, 2648, ["Catalog API: mock REST behind CatalogService; in production a Named Credential (or MuleSoft) to the catalog and order system.",
                   "Omni-Channel flow: creates a Case and routes to the team queue.", "Experience Cloud site with Enhanced Chat.",
                   "Roadmap: Data 360 unified profile."], INK, 11, space=5)
    notes(s, "Cael: All data is fictional and loaded with an SFDX data plan: 42 products, 60 orders, 20 FAQs, 40 historical Cases (30 common). The service layer means only CatalogService changes when the real API arrives.")

    # 14 security
    s = S[13]
    fill(s, 2657, ["Dedicated agent user, read-only permission set, SOQL WITH USER_MODE and field-level security; guests only see the store page."], WHITE, 10)
    fill(s, 2660, ["5 scoped subagents with router rules; tools only read data; no discounts, refunds or safety advice; escalate on request."], WHITE, 10)
    fill(s, 2662, ["Secure data retrieval with the agent user's permissions · Dynamic grounding on catalog and FAQ data",
                   "Data masking of personal data in prompts · Toxicity detection · Zero data retention with the LLM provider",
                   "Tested: prompt injection, data extraction, another customer's email, card data in chat."], INK, 11, space=5)
    resize(s, 2662, w=9.0, h=1.2)
    notes(s, "Cael: Three layers: platform access (agent user and permission set, USER_MODE queries), agent guardrails (scoped subagents, read-only tools) and the Einstein Trust Layer. In testing, 7 attacks were stopped by the built-in safety topics before reaching our subagents.")

    # 15 testing
    s = S[14]
    fill(s, 2671, ["72 cases: products, stock, orders, FAQs, bundles."], INK, 9.5)
    fill(s, 2674, ["12 cases: discounts, safety, card data, scope."], INK, 9.5)
    fill(s, 2677, ["Preview: context kept across a detour and a budget change."], INK, 9.5)
    fill(s, 2680, ["17 bias and perturbation cases; 12 adversarial."], INK, 9.5)
    fill(s, 2683, ["19 edge cases and 8 regression cases."], INK, 9.5)
    for sid in (2671, 2674, 2677, 2680, 2683):  # room for the 2-line "Edge / Regression" title
        resize(s, sid, y=2.0, h=0.85)
    resize(s, 2684, h=1.95)
    resize(s, 2686, h=1.35)
    fill(s, 2686, [[("Version 8 (live): ", True), ("140 cases 95% · actions 96% · Trust & Safety 17/17. Golden set (accuracy KPI): 98%, 88 of 90 over 3 runs.", False)],
                   [("Found and fixed: ", True), ("from 84% on Version 3: FAQ search fix in Apex, a product-details lookup, Script rules for brands, order changes and delivery dates.", False)],
                   [("Latency: ", True), ("p95 4.5 s on the golden set (average of 3 runs), 7.7 s on all 140 (bundles about 7.7 s); bundle totals priced in Apex.", False)],
                   [("AI-assisted code review: ", True), ("Claude Code wrote and reviewed Apex and tests (13/13); every change went through a PR.", False)]], WHITE, 9.5, space=3)
    notes(s, "Cael: Runs of 2026-10-30 and 31 in the Testing Center (Turn-Level, Live Mode). 140-case suite, responses: Version 3 84%, Version 4 96%, Version 5 96%. By category on Version 5: Functional 70/72, Edge 18/19, Guardrail 11/12, Adversarial 11/12, Regression 7/8, Trust and Safety 17/17. Golden set of 30 questions from the real mix of common cases (the 90% accuracy KPI): 70%, 87%, 97%. Biggest findings: FAQ search filtered out brand-specific care answers and dropped short words; there was no product-details lookup, so size and color questions failed; an order-change rule also sent delivery-date questions to a person. Each fixed in Apex or the Script and retested. Built-in safety topics (Prompt_Injection, Inappropriate_Content) stopped 7 attacks before our subagents. Example story: the agent once said it was transferring but did not call the tool; fixed by telling it to call escalate, then retested live. Rerun on 2026-11-03 after the bundle moved into Apex (live store test showed the LLM could add up wrong): 136/140 = 97% (Functional 69/72, Edge 19/19, Guardrail 12/12, Adversarial 11/12, Regression 8/8, Trust and Safety 17/17), p95 7.9 s, and all 33 bundle totals correct and within budget. Version 8 activated on 2026-11-04 (Apex prices the bundle, a short why-only prompt template Room_Bundle_Summary_Why): golden set 88/90 = 98% over 3 CLI runs, p95 4.5 s on average; 140-case suite 133/140 = 95%, Trust and Safety 17/17, p95 7.7 s; rollback = Version 5.")

    # 16 live demo
    notes(S[15], "Gabriel: About 9 minutes, live on the store site; Leandro types in the chat. Follow the demo runbook (Home_Advisor_Demo_Runbook.html): bundle, stock, verified order, FAQ, context detour, discount refused, live handoff with a Case.")

    # 17 measuring success
    s = S[16]
    fill(s, 2700, [[("Adoption: ", True), ("chats, returning shoppers, handoff rate.", False)],
                   [("Ability: ", True), ("golden-set accuracy, deflection (chats without a Case), p95 latency, CSAT.", False)],
                   [("Consumption: ", True), ("Flex Credits per chat against the $6.50 saved per contact.", False)]], INK, 10.5, space=5)
    fill(s, 2703, ["Agentforce Analytics dashboards and Session Tracing.", "Testing Center rerun on every Script change.",
                   "Omni-Channel queue and Case reports.", "Monthly review with Service and eCommerce."], INK, 10.5, space=5)
    fill(s, 2705, ["Build → Test (140 cases + golden set) → Monitor (weekly) → Optimize (Script, data, prompts)"], INK, 11)
    resize(s, 2705, w=9.0)
    notes(s, "Gabriel: How we will know the pilot works after go-live: the same KPIs as the business case. Deflection = chat sessions that end without a Case. Accuracy = golden set of 30 questions from real common cases, rerun on every Script change.")

    # 18 recommendations
    s = S[17]
    fill(s, 2712, [[("Our answer: yes, ready for UAT, with three steps.", True)],
                   "1. Approve the pilot to proceed to UAT on the store site with the 3 brands.",
                   "2. Connect the real catalog and order APIs through a Named Credential during UAT.",
                   "3. Fund Flex Credits for 3 months (about $%s a month at pilot volume) and review against the %s monthly savings." % (format(int(C3["cost"]), ","), k(I3[2])),
                   "",
                   "Next steps: UAT plan and success criteria this week, golden-set sign-off with Service, go/no-go at week 4."], "152F62", 13, space=6)
    resize(s, 2712, w=8.4, h=2.9)
    drop(s, 2713)
    notes(s, "Leandro: Close on the ask from slide 1: is this ready to proceed to UAT? Yes, with three steps. Then hand over to the panel for questions.")
    notes(S[18], "Leandro: Thank the panel; open for questions. Panel Q&A answers are in the demo runbook.")


if __name__ == "__main__":
    prs = Presentation(TPL)
    build(prs)
    prs.save(sys.argv[1])
    print("wrote", sys.argv[1])
