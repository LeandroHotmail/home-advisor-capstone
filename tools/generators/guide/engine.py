import re, html, sys, importlib

ROOT = "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/"

def svg(router, boxes, service, data):
    """boxes: list of (title1, title2, [sub lines])"""
    out = ['<svg viewBox="0 0 760 400" role="img" aria-label="architecture" xmlns="http://www.w3.org/2000/svg"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#0176D3"/></marker></defs>']
    out.append('<rect x="150" y="6" width="460" height="38" rx="10" fill="#032D60"/><text x="380" y="31" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">%s</text>' % router[0])
    out.append('<line x1="380" y1="44" x2="380" y2="62" stroke="#0176D3" stroke-width="2.5" marker-end="url(#a)"/>')
    out.append('<rect x="110" y="66" width="540" height="38" rx="10" fill="#0176D3"/><text x="380" y="91" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">%s</text>' % router[1])
    w, gap = 140, 15
    for i, (t1, t2, subs) in enumerate(boxes):
        x = 1 + i * (w + gap)
        cx = x + w / 2
        out.append('<line x1="380" y1="104" x2="%d" y2="132" stroke="#0176D3" stroke-width="1.8" marker-end="url(#a)"/>' % cx)
        out.append('<rect x="%d" y="136" width="%d" height="62" rx="9" fill="#032D60"/>' % (x, w))
        out.append('<text x="%d" y="162" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">%s</text>' % (cx, t1))
        out.append('<text x="%d" y="180" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">%s</text>' % (cx, t2))
        out.append('<line x1="%d" y1="198" x2="%d" y2="218" stroke="#0176D3" stroke-width="1.8" marker-end="url(#a)"/>' % (cx, cx))
        out.append('<rect x="%d" y="222" width="%d" height="76" rx="9" fill="#D8E9FF" stroke="#9cc3f2"/>' % (x, w))
        for j, s in enumerate(subs):
            out.append('<text x="%d" y="%d" text-anchor="middle" fill="#181E2B" font-size="10.5">%s</text>' % (cx, 246 + 16 * j, s))
    out.append('<rect x="1" y="316" width="758" height="34" rx="9" fill="#EAF2FF" stroke="#9cc3f2"/><text x="380" y="338" text-anchor="middle" fill="#181E2B" font-size="12" font-weight="700">%s</text>' % service)
    out.append('<rect x="1" y="358" width="758" height="34" rx="9" fill="#032D60"/><text x="380" y="380" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">%s</text>' % data)
    out.append('</svg>')
    return "<div class='diagram'>" + "".join(out) + "</div>"


def agent_code():
    a = open(ROOT + "HomeAdvisor_revised.agent").read()
    a = re.sub(r'default_agent_user: "[^"]*"', 'default_agent_user: "<YOUR_EINSTEIN_AGENT_USER_USERNAME>"', a)
    assert "orgfarm" not in a
    return html.escape(a)


def table(head, rows):
    h = "".join("<th>%s</th>" % c for c in head)
    b = "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows)
    return "<div class='tw'><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (h, b)


def tc_table(lang):
    import csv
    rows = list(csv.reader(open(ROOT + "04 SFDX Project/tests/home_advisor_test_catalog_v6.csv", encoding="utf-8")))[1:]
    pt = {"Functional": "Funcional", "Edge": "Borda", "Guardrail": "Guardrail", "Adversarial": "Adversarial", "Regression": "Regressão", "Trust & Safety": "Confiança e segurança"}
    head = ["ID", "Category", "Utterance", "Subagent", "Actions", "Expected response"] if lang == "en" else ["ID", "Categoria", "Frase", "Subagent", "Actions", "Resposta esperada"]
    body = []
    for i, cat, scen, u, s, a, r in rows:
        c = cat if lang == "en" else pt[cat]
        body.append([i, c + "<br><span class='mut'>" + html.escape(scen) + "</span>", html.escape(u), "<code>%s</code>" % s, "<code>%s</code>" % html.escape(a), html.escape(r)])
    return table(head, body)


def replace_section(h, sid, new):
    s = h.index('<section id="%s"' % sid)
    e = h.index('</section>', s) + len('</section>')
    return h[:s] + new + h[e:]


def build(lang):
    C = importlib.import_module("content_" + lang)
    src = ROOT + "Home_Advisor_Capstone_Guide_V5_%s.html" % lang.upper()
    h = open(src).read()
    # sections
    for sid, new in C.SECTIONS.items():
        h = replace_section(h, sid, new)
    # insert results section after overview
    i = h.index('</section>', h.index('<section id="overview"')) + len('</section>')
    h = h[:i] + C.RESULTS + h[i:]
    # nav
    h = h.replace('<a href="#capstone">', '<a href="#results"><b>%s</b></a><a href="#capstone">' % C.NAV_RESULTS, 1)
    # simple replacements
    for a, b in C.REPLACE:
        if a not in h:
            sys.exit("missing in %s: %s" % (lang, a[:80]))
        h = h.replace(a, b)
    h, n = re.subn(r'<div class="note info"><b>(Version|Versão) V5\.</b>.*?</div>', lambda m: C.OVERVIEW_NOTE, h, count=1, flags=re.S)
    assert n == 1
    # code: agent details
    s = h.index('<details><summary>HomeAdvisor.agent')
    e = h.index('</details>', s) + len('</details>')
    h = h[:s] + '<details><summary>%s</summary><pre><code>%s</code></pre></details>' % (C.AGENT_SUMMARY, agent_code()) + h[e:]
    left = [h[m.start()-60:m.start()+20] for m in re.finditer('V5', h)]
    if left:
        print("V5 left:", left)
    out = ROOT + "Home_Advisor_Capstone_Guide_V6_%s.html" % lang.upper()
    open(out, "w").write(h)
    print("wrote", out, len(h))


if __name__ == "__main__":
    sys.path.insert(0, "/sessions/cool-gallant-darwin/mnt/outputs/v6")
    for l in sys.argv[1:]:
        build(l)
