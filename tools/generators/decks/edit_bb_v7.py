"""Build Brief V7 = V6 + live handoff, KPI targets (from usecase/kpis.py), the template's Live Demo slide
and the official Salesforce logo (taken from the Build Brief Template, assets/salesforce_logo.png).
Also adds the logo to the title slide of another deck: python3 edit_bb_v7.py --logo-only in.pptx out.pptx
Usage: python3 edit_bb_v7.py "Build Brief - Team 1 Home Advisor V6.pptx" out.pptx
"""
import os, sys
from pptx import Presentation
from pptx.util import Inches

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from edit_v7 import set_lines, shape, notes  # noqa: E402
sys.path.insert(0, os.path.join(HERE, "..", "usecase"))
import kpis as K  # noqa: E402

LOGO = os.path.join(HERE, "assets", "salesforce_logo.png")
LIVE_DEMO_LAYOUT = "TITLE_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1"


def add_logo(slide):
    """Same place and size as in the template's Live Demo layout (top right)."""
    pic = slide.shapes.add_picture(LOGO, Inches(9.05), Inches(0.46), Inches(0.52), Inches(0.37))
    pic.name = "Salesforce logo"
    return pic


def build(prs):
    S = prs.slides
    s = S[0]
    set_lines(shape(s, 865), ["Build Brief V7"])
    add_logo(s)
    notes(s, "Build Brief V7 (2026-10-30): the agent is live on the store site with an Omni-Channel handoff that creates a Case, and the KPI targets for 3, 6 and 12 months are agreed. Same numbers as the use case page and the technical deck V7.")
    s = S[1]
    m3, m12 = K.IMPACT[0], K.IMPACT[2]
    set_lines(shape(s, 881), [
        "3 months: 20%% deflection (about %s contacts and $%dk a month), 90%% accuracy, 30+ min context." % (format(m3[1], ","), m3[2] / 1000),
        "6 and 12 months: 30% and 40% deflection, 93% and 95% accuracy, +12% AOV.",
    ])
    for para in shape(s, 881).text_frame.paragraphs:
        for r in para.runs:
            r.font.bold = False
    notes(s, "Challenge and goals come from the official case. Baseline is a fictional retailer: 40,000 contacts a month, 75% common inquiries (measured in our seed data), $6.50 per contact. Deflection = chat sessions that end without a Case, over all common inquiries. Savings are before the Flex Credit consumption cost (T04).")
    s = S[3]
    set_lines(shape(s, 917), ["Escalation", "Omni-Channel flow + auto Case"])
    s = S[5]
    set_lines(shape(s, 940), ["Complaints, damage, refunds, discount requests, no FAQ match, safety questions, request for a human. Live: an Omni-Channel flow creates a Case and routes to the team queue; the rep sees the whole conversation."])
    # Live Demo slide from the template layout
    layout = [l for m in prs.slide_masters for l in m.slide_layouts if l.name == LIVE_DEMO_LAYOUT][0]
    d = prs.slides.add_slide(layout)
    ph = list(d.placeholders)
    ph[0].text_frame.text = "Live Demo"
    if len(ph) > 1:
        ph[1].text_frame.text = "Home Advisor Store web chat · handoff to the Home Advisor Console"
    notes(d, "Live, never pre-recorded. Incognito window on the Home Advisor Store site; Omni-Channel set to Available in the Home Advisor Console. Script: living room → Scandinavian → $3000 → stock → 15% discount (refused) → live handoff with a Case → a teammate replies from the console.")


if __name__ == "__main__":
    if sys.argv[1] == "--logo-only":
        prs = Presentation(sys.argv[2]); add_logo(prs.slides[0]); prs.save(sys.argv[3])
    else:
        prs = Presentation(sys.argv[1]); build(prs); prs.save(sys.argv[2])
    print("wrote", sys.argv[-1])
