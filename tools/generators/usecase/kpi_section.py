"""HTML for the "From pilot to consultant" KPI section of the use case page. Numbers come from kpis.py."""
import re
import kpis as K

CSS = """
.legend{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 14px}
.tg{display:inline-block;border-radius:10px;padding:1px 8px;font-size:11px;font-weight:700;white-space:nowrap;margin-top:3px}
.tg.measured{background:#DFF5E3;color:#0b6b2a}.tg.assumption{background:#FFF1CC;color:#7a5200}
.tg.case{background:#032D60;color:#fff}.tg.target{background:#D8E9FF;color:#032D60}.tg.none{background:#eceff3;color:#5b6577}
.base .n{font-size:26px}
.phases{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px 0 6px}
.ph{border-radius:12px;padding:10px 12px;font-size:13px;background:var(--bg);border:1px solid #cfe0f5;position:relative}
.ph b{display:block;color:var(--navy);font-size:14px;margin-bottom:2px}
.ph.today{background:#f4f5f7;border-color:#dde1e7}.ph.m3{border:2px solid var(--navy)}
.kcard{border:1px solid #cfe0f5;border-radius:14px;padding:16px 18px;margin:14px 0;background:#fff}
.kcard h3{margin:0 0 4px}.kcard .req{color:var(--mut);font-size:13.5px;margin:0 0 4px}
.kcard .now{font-size:13.5px;margin:0 0 10px}.kcard .now b{color:var(--blue)}
.kt{width:100%;border-collapse:collapse;font-size:13.5px}
.kt th{background:#EAF2FF;color:var(--navy);padding:7px 9px;text-align:left;font-size:12.5px}
.kt td{padding:8px 9px;border-bottom:1px solid #e3ecf8;vertical-align:middle;background:#fff !important}
.kt td.v{font-weight:700;color:var(--ink)}.kt td.v.m3{background:#f2f7ff !important}
.kt td.sp{width:170px}.kt svg{display:block}.kt td:first-child{min-width:170px}.kt td.v{min-width:110px}
.impact{display:grid;grid-template-columns:1.1fr 1fr;gap:16px;align-items:center}
.impact .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.impact .card .n{font-size:22px;font-weight:800;color:var(--navy)}
details.defs{margin-top:12px;background:var(--bg);border:1px solid #cfe0f5;border-radius:12px;padding:10px 16px}
details.defs summary{cursor:pointer;font-weight:700;color:var(--navy)}
details.defs dl{margin:8px 0 0}details.defs dt{font-weight:700;color:var(--blue);margin-top:8px}details.defs dd{margin:2px 0 0;font-size:14px}
@media(max-width:900px){.phases,.impact,.impact .cards{grid-template-columns:1fr}.kt td.sp{display:none}}
"""

TAGS = {"measured": ("Measured", "Medido"), "assumption": ("Assumption", "Premissa"), "case": ("Case target", "Meta do caso"),
        "target": ("Our target", "Nossa meta"), "none": ("Not today", "Não existe hoje")}
PER = ["today", "m3", "m6", "m12"]
PLAB = {"today": ("Today", "Hoje"), "m3": ("3 mo", "3 m"), "m6": ("6 mo", "6 m"), "m12": ("12 mo", "12 m")}


def pt(s):
    """English number format to Portuguese (1,208 -> 1.208; 9.1 -> 9,1; $ -> US$)."""
    s = re.sub(r"(\d)\.(\d)", r"\1§\2", s)
    s = re.sub(r"(\d),(\d{3})", r"\1.\2", s)
    s = s.replace("§", ",").replace("$", "US$ ")
    return s


def B(b, en, ptxt=None):
    return b(en, pt(en) if ptxt is None else ptxt)


def lab(b, x):
    return b(*x) if isinstance(x, tuple) else B(b, x)


def tag(b, t):
    return '<span class="tg %s">%s</span>' % (t, b(*TAGS[t]))


def spark(vals, unit, better):
    """Four small bars (today, 3, 6, 12 months). None = no bar."""
    w, h, top, bot = 168, 62, 14, 14
    nums = [v for v in vals if v is not None]
    floor = 1000 if unit == "$" else 0
    mx = (max(nums) - floor) or 1
    bw, gap = 28, 12
    x0 = (w - (4 * bw + 3 * gap)) / 2
    out = ['<svg width="%d" height="%d" viewBox="0 0 %d %d" role="img">' % (w, h, w, h)]
    cols = ["#b8c2d1", "#032D60", "#0176D3", "#0176D3"]
    for i, v in enumerate(vals):
        x = x0 + i * (bw + gap)
        if v is not None:
            bh = max(2, (h - top - bot) * ((v - floor) / mx))
            y = h - bot - bh
            out.append('<rect x="%.1f" y="%.1f" width="%d" height="%.1f" rx="3" fill="%s"/>' % (x, y, bw, bh, cols[i]))
            txt = ("$%s" % format(v, ",")) if unit == "$" else ("%g%s" % (v, unit))
            if unit == "$":
                txt = "$%.2fk" % (v / 1000) if v >= 1000 else txt
                txt = txt.replace(".00k", "k")
            for cl, t2 in (("en", txt), ("pt", pt(txt).replace("US$ ", "$"))):
                out.append('<text x="%.1f" y="%.1f" font-size="9.5" text-anchor="middle" fill="#181E2B" font-weight="700" class="%s">%s</text>' % (x + bw / 2, y - 3, cl, t2))
        out.append('<text x="%.1f" y="%d" font-size="9" text-anchor="middle" fill="#4b5a73" class="en">%s</text>' % (x + bw / 2, h - 2, PLAB[PER[i]][0]))
        out.append('<text x="%.1f" y="%d" font-size="9" text-anchor="middle" fill="#4b5a73" class="pt">%s</text>' % (x + bw / 2, h - 2, PLAB[PER[i]][1]))
    out.append("</svg>")
    return "".join(out)


def savings_chart(b):
    w, h = 420, 190
    vals = [(p, s) for p, _, s, _ in K.IMPACT]
    mx = max(s for _, s in vals)
    out = ['<svg viewBox="0 0 %d %d" width="100%%" role="img">' % (w, h)]
    out.append('<text x="10" y="18" font-size="13" font-weight="700" fill="#032D60" class="en">Operating savings per month (deflected contacts × $6.50)</text>')
    out.append('<text x="10" y="18" font-size="13" font-weight="700" fill="#032D60" class="pt">Economia operacional por mês (contatos desviados × US$ 6,50)</text>')
    bw = 80
    for i, (p, s) in enumerate(vals):
        x = 40 + i * 125
        bh = 110 * s / mx
        y = 160 - bh
        out.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" rx="6" fill="%s"/>' % (x, y, bw, bh, "#032D60" if p == "m3" else "#0176D3"))
        k = ("%.1f" % (s / 1000)).replace(".0", "")
        out.append('<text x="%d" y="%.1f" font-size="14" font-weight="800" text-anchor="middle" fill="#181E2B" class="en">$%sk</text>' % (x + bw / 2, y - 6, k))
        out.append('<text x="%d" y="%.1f" font-size="14" font-weight="800" text-anchor="middle" fill="#181E2B" class="pt">US$ %s mil</text>' % (x + bw / 2, y - 6, k.replace(".", ",")))
        out.append('<text x="%d" y="180" font-size="12" text-anchor="middle" fill="#4b5a73" class="en">%s</text>' % (x + bw / 2, PLAB[p][0].replace("mo", "months")))
        out.append('<text x="%d" y="180" font-size="12" text-anchor="middle" fill="#4b5a73" class="pt">%s</text>' % (x + bw / 2, PLAB[p][1].replace(" m", " meses")))
    out.append('<line x1="30" y1="160" x2="410" y2="160" stroke="#cfe0f5"/></svg>')
    return "".join(out)


def section(b):
    o = ['<section id="kpis"><h2>%s</h2><p class="lead">%s</p>' % (
        b("From pilot to consultant: the numbers", "Do piloto ao consultor: os números"),
        b("For each theme of the case: where a fictional multi-brand retailer is today, and the KPIs we commit to at 3, 6 and 12 months. Every number has a tag, so the panel knows what we measured and what is a premise.",
          "Para cada tema do caso: onde está hoje uma varejista multimarca fictícia e os KPIs que propomos em 3, 6 e 12 meses. Cada número tem uma etiqueta, para a banca saber o que medimos e o que é premissa."))]
    o.append('<div class="legend">%s</div>' % "".join(tag(b, t) for t in ["measured", "assumption", "case", "target", "none"]))
    # baseline
    o.append('<h3>%s</h3><div class="grid g4">' % b("The starting point (fictional retailer)", "O ponto de partida (varejista fictícia)"))
    for n, t, (en, ptx) in K.BASELINE:
        o.append('<div class="card kpi base"><div class="n">%s</div><p>%s</p>%s</div>' % (B(b, n), b(en, ptx), tag(b, t)))
    o.append('</div>')
    # phases
    o.append('<div class="phases">')
    for pid, (te, tp), (de, dp) in K.PHASES:
        o.append('<div class="ph %s"><b>%s</b>%s</div>' % (pid, b(te, tp), b(de, dp)))
    o.append('</div>')
    # themes
    for th in K.THEMES:
        o.append('<div class="kcard"><h3>%s</h3><p class="req">%s</p><p class="now"><b>%s</b> %s</p>' % (
            b(*th["title"]), b(*th["case"]), b("Where we are:", "Onde estamos:"), b(*th["now"])))
        o.append('<div class="tw"><table class="kt"><thead><tr><th>KPI</th>%s<th></th></tr></thead><tbody>' % "".join(
            "<th>%s</th>" % b(*{"today": ("Today", "Hoje"), "m3": ("3 months", "3 meses"), "m6": ("6 months", "6 meses"), "m12": ("12 months", "12 meses")}[p]) for p in PER))
        for k in th["kpis"]:
            cells = []
            for p in PER:
                val, t = k["v"][p]
                shown = "—" if t == "none" else lab(b, val)
                cells.append('<td class="v %s">%s<br>%s</td>' % (p, shown, tag(b, t)))
            arrow = b("higher is better", "quanto maior, melhor") if k["better"] == "up" else b("lower is better", "quanto menor, melhor")
            sp = spark(k["chart"], k.get("unit", ""), k["better"]) if k.get("chart") else ""
            o.append('<tr><td><b>%s</b><br><span style="color:#4b5a73;font-size:12px">%s</span></td>%s<td class="sp">%s</td></tr>' % (b(*k["name"]), arrow, "".join(cells), sp))
        o.append('</tbody></table></div></div>')
    # impact
    o.append('<h3>%s</h3><div class="impact"><div class="cards">' % b("What it is worth", "Quanto isso vale"))
    for p, n, s, up in K.IMPACT:
        o.append('<div class="card kpi"><p><b>%s</b></p><div class="n">%s</div><p>%s</p><div class="n" style="font-size:18px">%s</div><p>%s</p><div class="n" style="font-size:18px">+%s</div><p>%s</p></div>' % (
            b(*{"m3": ("3 months", "3 meses"), "m6": ("6 months", "6 meses"), "m12": ("12 months", "12 meses")}[p]),
            B(b, format(n, ",")), b("contacts deflected per month", "contatos desviados por mês"),
            B(b, "$" + format(int(s), ",")), b("saved per month", "economizados por mês"),
            B(b, "$%d" % up), b("per agent-assisted order", "por pedido assistido")))
    o.append('</div><div class="pic">%s</div></div>' % savings_chart(b))
    o.append('<div class="note">%s</div>' % b(
        "Savings are before the Agentforce consumption cost (Flex Credits, to be priced in the consumption model, task T04). At 12 months the run rate is about $936k per year in avoided contacts. Data 360 comes in only at the Design Consultant phase, when personalization needs a unified profile and LTV; it is not part of the 3-month pilot, to keep credits and complexity low.",
        "A economia é antes do custo de consumo do Agentforce (Flex Credits, a precificar no modelo de consumo, tarefa T04). Em 12 meses o ritmo é de cerca de US$ 936 mil por ano em contatos evitados. O Data 360 entra só na fase do Design Consultant, quando a personalização precisa de perfil unificado e LTV; ele não faz parte do piloto de 3 meses, para manter créditos e complexidade baixos."))
    # definitions
    o.append('<details class="defs"><summary>%s</summary><dl>' % b("How we measure each KPI (definitions)", "Como medimos cada KPI (definições)"))
    for (te, tp), (de, dp) in K.DEFINITIONS:
        o.append('<dt>%s</dt><dd>%s</dd>' % (b(te, tp), b(de, dp)))
    o.append('</dl></details></section>')
    return "".join(o)
