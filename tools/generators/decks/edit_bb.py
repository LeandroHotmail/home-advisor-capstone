import sys
sys.path.insert(0, '.')
from deckedit import Slide
from common import diagram, T, F

R = 'bb'
s = Slide(R, 'slide1.xml')
s.text(863, ["Leandro de Carvalho · Danusio Guimarães Filho", "Gabriel dos Santos · Cael Tarifa"])
s.text(865, ["Build Brief V6"])
s.notes("Build Brief V6. Design updated after the first deploy and tests in the sandbox (2026-10-28). Some values (latency target, deflection and accuracy definitions) are still to be agreed by the team.")
s.save()

s = Slide(R, 'slide4.xml')
diagram(s)
s.text(908, [
    [("Guided Design: ", T), ("TRO. Trigger: chat on a brand site; outcome: bundle, answer or handoff.", F)],
    [("Pattern: ", T), ("tool use with grounded retrieval; verify-then-act for orders; human-in-the-loop.", F)],
    [("Agent Script: ", T), ("router on every message; Apex actions as tools; identity re-checked in the action.", F)],
    [("Tradeoff: ", T), ("one channel, read-only actions, mock catalog API.", F)],
])
s.notes("Five subagents behind one router. Discovery was merged into the recommendation subagent after the sandbox tests. Apex invocable actions are called as tools and one prompt template writes the bundle. The catalog API is a mock by design (training exercise).")
s.save()

s = Slide(R, 'slide5.xml')
s.text(918, ["Product2 catalog: 42 products, 3 brands.", "Demo orders: 60.", "FAQs: 20. Contacts and Cases."])
s.text(924, ["Read-only tools: find products, room bundle (prompt template), stock and delivery, order status (verifies inside), FAQ lookup."])
s.save()

s = Slide(R, 'slide6.xml')
s.text(940, ["Complaints, damage, refunds, discount requests, no FAQ match, safety questions, request for a human. Handoff via Omni-Channel with summary (route still to configure)."])
s.text(943, ["Off-limits: discounts, price matching, competitor pricing, safety or structural advice, card data, offers the agent cannot fulfil. Enforced by system instructions, Script logic and routing to a human. Tested in the sandbox: discount, safety, card data, prompt injection and human request all pass."])
s.save()
print("bb ok")
