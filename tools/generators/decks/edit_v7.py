"""Technical deck V7 = V6 + T24 updates + 2 KPI slides (numbers from tools/generators/usecase/kpis.py).

Run in a folder that has v7_struct.pptx: the V6 deck with slide10.xml duplicated twice by the pptx
skill's add_slide.py and ordered as deck slides 13 (KPI journey) and 14 (impact).
Usage: python3 edit_v7.py v7_struct.pptx out.pptx
"""
import copy, os, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "usecase"))
import kpis as K

NAVY, DARK, BLUE, LIGHT, INK, MUT = "032D60", "002775", "0176D3", "D8E9FF", "181E2B", "4B5A73"
GREEN, AMBER, WHITE = "0B6B2A", "7A5200", "FFFFFF"
FONT = "Salesforce Sans"


def rgb(h):
    return RGBColor.from_string(h)


def shape(slide, sid):
    for sh in slide.shapes:
        if sh.shape_id == sid:
            return sh
    raise KeyError(sid)


def set_lines(sh, lines):
    """Replace paragraph texts, keeping the formatting of the first run of each paragraph."""
    tf = sh.text_frame
    paras = tf.paragraphs
    while len(paras) < len(lines):
        tf._txBody.append(copy.deepcopy(paras[-1]._p))
        paras = tf.paragraphs
    for p in paras[len(lines):]:
        p._p.getparent().remove(p._p)
    for p, text in zip(tf.paragraphs, lines):
        runs = p.runs
        if not runs:
            p.add_run()
            runs = p.runs
        runs[0].text = text
        for r in runs[1:]:
            r._r.getparent().remove(r._r)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def keep_only(slide, ids):
    for sh in list(slide.shapes):
        if sh.shape_id not in ids:
            sh._element.getparent().remove(sh._element)


def box(slide, x, y, w, h, fill, radius=True):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    s.line.fill.background()
    s.shadow.inherit = False
    if radius:
        s.adjustments[0] = 0.08
    return s


def text(slide, x, y, w, h, runs, size=11, color=INK, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """runs: list of paragraphs; each paragraph is a list of (text, {opts})."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = Inches(0.04)
    tf.vertical_anchor = anchor
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        for t, o in para:
            r = p.add_run(); r.text = t
            f = r.font; f.name = FONT; f.size = Pt(o.get("size", size)); f.bold = o.get("bold", bold)
            f.color.rgb = rgb(o.get("color", color))
    return tb


def val(v):
    return v[0] if isinstance(v, tuple) else v


TAGCOL = {"measured": GREEN, "assumption": AMBER, "case": NAVY, "target": BLUE, "none": MUT}


def kpi_journey(slide):
    keep_only(slide, {914, 915})
    set_lines(shape(slide, 914), ["KPI Journey: Today to 12 Months"])
    set_lines(shape(slide, 915), ["Each theme of the case, with what we measured and what we commit to"])
    rows = []
    short = {"inquiries": "Products and orders", "design": "Design guidance", "catalog": "Catalog API",
             "context": "30-min context", "quality": "Accuracy and CX"}
    for th in K.THEMES:
        for k in th["kpis"]:
            if k["name"][0] == "Chat CSAT":
                continue
            rows.append((short[th["id"]], k["name"][0], [k["v"][p] for p in ("today", "m3", "m6", "m12")]))
    # CSAT folded into the handoff row
    nrows = len(rows) + 1
    tbl = slide.shapes.add_table(nrows, 6, Inches(0.5), Inches(1.35), Inches(9.0), Inches(0.3 * nrows)).table
    widths = [1.45, 2.5, 1.4, 1.2, 1.2, 1.25]
    for i, wdt in enumerate(widths):
        tbl.columns[i].width = Inches(wdt)
    head = ["Theme", "KPI", "Today", "3 mo · Pilot", "6 mo · MVP", "12 mo · Consultant"]

    def cell(r, c, t, color=INK, bold=False, fill=WHITE, size=10):
        ce = tbl.cell(r, c)
        ce.fill.solid(); ce.fill.fore_color.rgb = rgb(fill)
        ce.margin_left = ce.margin_right = Inches(0.06); ce.margin_top = ce.margin_bottom = Inches(0.03)
        ce.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = ce.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]
        for rr in list(p.runs):
            rr._r.getparent().remove(rr._r)
        run = p.add_run(); run.text = t
        run.font.name = FONT; run.font.size = Pt(size); run.font.bold = bold; run.font.color.rgb = rgb(color)

    for c, h in enumerate(head):
        cell(0, c, h, WHITE, True, NAVY)
    SHORTK = {"Sessions that keep context for 30+ min": "Context kept for 30+ min", "Latency per answer, p95": "Latency per answer (p95)"}
    SHORTV = {"9.1 s (slowest of 6 pilot tests)": "9.1 s", "95% (20 scenarios, small sample)": "95% (20 tests)", "8.8 s (p95 of 140 tests; p50 3.6 s)": "8.8 s", "84% (140-case run, response check)": "84% (140 tests)", "8 min phone · 24 h email": "8 min · 24 h"}
    prev = None
    for r, (theme, name, vals) in enumerate(rows, start=1):
        zebra = "F7FAFF" if r % 2 == 0 else WHITE
        cell(r, 0, "" if theme == prev else theme, NAVY, True, zebra)
        prev = theme
        label = SHORTK.get(name, name)
        if name == "Handoff rate":
            label = "Handoff rate · chat CSAT"
            csat = [k for th in K.THEMES for k in th["kpis"] if k["name"][0] == "Chat CSAT"][0]
            vals = [(v[0] if v[1] == "none" else "%s · %s" % (v[0], csat["v"][p][0].replace(" / 5", "")), v[1])
                    for v, p in zip(vals, ("today", "m3", "m6", "m12"))]
        cell(r, 1, label, INK, False, zebra)
        for c, (v, t) in enumerate(vals, start=2):
            shown = "—" if t == "none" else SHORTV.get(val(v), val(v))
            if t == "measured":
                shown += " ✓"
            fill = "EAF2FF" if c == 3 else zebra
            cell(r, c, shown, TAGCOL[t], t in ("case", "measured"), fill)
    text(slide, 0.5, 4.5, 9.0, 0.3, [[
        ("✓ measured in the sandbox   ", {"color": GREEN, "bold": True}),
        ("Navy bold = target from the official case   ", {"color": NAVY, "bold": True}),
        ("Blue = our target   ", {"color": BLUE, "bold": True}),
        ("Amber = fictional baseline", {"color": AMBER, "bold": True})]], size=9)
    notes(slide, "One row per theme of the case. Today = a fictional multi-brand retailer (40,000 contacts a month, 75% common inquiries measured in our seed data, $6.50 per contact, $1,150 AOV). The 3-month column holds the official targets: 20% deflection, 90% accuracy, 30-minute context. Measured today: latency 9.1 s (slowest pilot test, the room bundle) and 19 of 20 Preview scenarios. Deflection is measured as chat sessions that end without a Case, over all common inquiries. Same numbers as the use case page (kpis.py).")


def impact(slide):
    keep_only(slide, {914, 915})
    set_lines(shape(slide, 914), ["What the Pilot Is Worth"])
    set_lines(shape(slide, 915), ["Fictional retailer: 40,000 contacts a month, 75% common inquiries, $6.50 per contact"])
    # chart card
    box(slide, 0.5, 1.4, 5.1, 2.75, WHITE)
    cd = CategoryChartData()
    cd.categories = ["3 months", "6 months", "12 months"]
    cd.add_series("Savings per month (USD)", [s for _, _, s, _ in K.IMPACT])
    gf = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.65), Inches(1.5), Inches(4.8), Inches(2.55), cd)
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = True
    ch.chart_title.text_frame.text = "Operating savings per month"
    tp = ch.chart_title.text_frame.paragraphs[0].runs[0].font
    tp.size = Pt(12); tp.bold = True; tp.color.rgb = rgb(NAVY); tp.name = FONT
    pl = ch.plots[0]; pl.gap_width = 70
    pl.has_data_labels = True
    dl = pl.data_labels; dl.number_format = '"$"#,##0'; dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(11); dl.font.bold = True; dl.font.color.rgb = rgb(INK)
    ser = pl.series[0]
    for i, pt in enumerate(ser.points):
        pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(NAVY if i == 0 else BLUE)
    va = ch.value_axis; va.visible = False; va.has_major_gridlines = False
    va.maximum_scale = 90000; va.minimum_scale = 0
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(10); ca.tick_labels.font.color.rgb = rgb(MUT)
    ca.format.line.color.rgb = rgb("CFE0F5"); ca.has_major_gridlines = False
    # stat cards
    m3, m12 = K.IMPACT[0], K.IMPACT[2]
    stats = [("%s" % format(m3[1], ","), "contacts deflected per month at 3 months (20% of 30,000 common inquiries)", DARK),
             ("$%dk" % round(m12[2] * 12 / 1000), "a year in avoided contacts at the 12-month run rate (40% deflection)", NAVY),
             ("+$%d → +$%d" % (m3[3], m12[3]), "per agent-assisted order, from +5% to +12% AOV", BLUE)]
    y = 1.4
    for big, small, fill in stats:
        box(slide, 5.85, y, 3.65, 0.85, fill)
        text(slide, 5.95, y + 0.05, 3.45, 0.42, [[(big, {"size": 22, "bold": True, "color": WHITE})]])
        text(slide, 5.95, y + 0.45, 3.45, 0.38, [[(small, {"size": 9.5, "color": WHITE})]])
        y += 0.95
    box(slide, 0.5, 4.32, 9.0, 0.62, LIGHT)
    text(slide, 0.6, 4.35, 8.8, 0.56, [[
        ("Before consumption cost: ", {"bold": True, "color": NAVY}),
        ("savings are gross of Agentforce Flex Credits (consumption model, T04). ", {"color": INK}),
        ("Data 360 enters at the Design Consultant phase ", {"bold": True, "color": NAVY}),
        ("(unified profile, LTV), not in the 3-month pilot, to keep credits and complexity low.", {"color": INK})]], size=10, anchor=MSO_ANCHOR.MIDDLE)
    notes(slide, "All numbers come from the same assumptions as the use case page. 20% deflection of 30,000 common inquiries = 6,000 contacts a month; at $6.50 each that is $39,000 a month at 3 months, $58,500 at 6 months (30%) and $78,000 at 12 months (40%), about $936k a year. AOV uplift: +$58 per assisted order at 3 months to +$138 at 12 months on a $1,150 base. These are gross savings: the Flex Credit cost per conversation comes in the consumption model (T04). If the panel asks about Data 360: it is in the roadmap, not in the pilot; personalization at the Design Consultant phase needs a unified profile across brands, stores and channels.")


def updates(prs):
    S = prs.slides
    s = S[0]; set_lines(shape(s, 865), ["Capstone Technical Walkthrough V7"])
    notes(s, "Intro: team, use case and what we built. V7 (2026-10-30) adds the live web chat with Omni-Channel handoff and the KPI journey. Say who presents which section.")
    s = S[1]; set_lines(shape(s, 917), ["Escalation", "Omni-Channel flow + auto Case"])
    notes(s, "Walk the diagram top to bottom. The router runs on every message and picks the flow. Five subagents, four Apex actions used as tools, one prompt template. Escalation now transfers through an Omni-Channel flow that creates a Case and routes to the Home Advisor Queue. The catalog API is a mock by design.")
    s = S[4]; set_lines(shape(s, 924), ["@utils.escalate + connection messaging.", "Complaints, refunds, discounts, safety, a person.", "Flow creates a Case, routes to the queue."])
    s = S[9]
    set_lines(shape(s, 934), ["Apex 7/7 · Preview 19/20 · Testing Center: 84% of 140"])
    set_lines(shape(s, 943), ["140-case run on Version 3: responses 84%, subagent 85%, actions 90%, p95 latency 8.8 s. Triage: 11 outdated expectations (91% once fixed) and 12 agent gaps, 8 of them FAQ retrieval, with an Apex fix ready."])
    notes(s, "Run of 2026-10-30, 140 cases, 4 scorers. Response pass by category: Functional 59/72, Edge 18/19, Guardrail 7/12, Adversarial 10/12, Regression 8/8, Trust and Safety 15/17. Platform safety topics (Prompt_Injection, Inappropriate_Content) blocked 7 attacks before our subagents. Triage file: tests/results/full_v3_2026-10-30_triage.csv. Accuracy KPI is measured on the 30-question golden set.")
    s = S[11]
    set_lines(shape(s, 918), ["Products, orders, design (tested)", "Web chat, 30+ min session (live)", "Handoff with auto Case (live)", "Multi-brand, guardrails (tested)"])
    set_lines(shape(s, 921), ["Catalog API: mock by design.", "20% deflection: sessions without a Case.", "90% accuracy: Preview 19/20; golden set next.", "Latency: 9.1 s slowest; target < 6 s."])
    set_lines(shape(s, 924), ["140-case Testing Center run.", "Golden set (30 questions).", "Business Value Statement and consumption cost."])
    set_lines(shape(s, 927), ["Updated 2026-10-30: the agent is live on the store site (Enhanced Chat) and hands off to the Omni-Channel queue with a Case. Next: 140-case run, golden set and BVS."])
    s = S[14]
    set_lines(shape(s, 881), ["4. FAQ answered without a human.", "5. Context kept across an order detour.", "6. Discount refused, then live handoff with a Case."])
    notes(s, "Run the demo on the Home Advisor Store site in an incognito window, with Omni-Channel set to Available in the Home Advisor Console. Say data is fictional and the API is a mock. For the handoff, ask for a 15% discount: the agent refuses, transfers, a Case is created and a teammate answers from the console. The demo must be live (no pre-recorded demo, per the Participant Guide). If the agent misbehaves, open the trace, explain and rerun in a fresh conversation.")
    s = S[15]
    set_lines(shape(s, 918), ["Web chat on the store site, 5 subagents, Omni-Channel handoff, mock API, fictional data."])
    set_lines(shape(s, 924), ["Personalized recommendations with Data 360 (unified profile, LTV), in-store appointments, web + app + voice."])
    set_lines(shape(s, 927), ["3 months: 20% deflection, 90% accuracy. 6 months: 30%, 93%. 12 months: 40%, 95%, +12% AOV of assisted sales."])


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    prs = Presentation(src)
    updates(prs)
    kpi_journey(prs.slides[12])
    impact(prs.slides[13])
    prs.save(out)
    print("wrote", out)
