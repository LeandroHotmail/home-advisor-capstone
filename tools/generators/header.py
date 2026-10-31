"""Shared header for the three HTML pages (Project Hub, use case, technical guide).

Same layout everywhere: left = version badge, title, subtitle, team; right = Salesforce logo and the
EN | PT switch (English is the default). The logo is the official one from the Build Brief Template,
embedded as a data URI so the pages stay self-contained.
"""
import base64, os

HERE = os.path.dirname(os.path.abspath(__file__))
VERSION = "V7"
DATE_EN, DATE_PT = "2026-10-31", "31/10/2026"
TEAM = "Leandro de Carvalho · Danusio Guimarães Filho · Gabriel dos Santos · Cael Tarifa"
_LOGO = base64.b64encode(open(os.path.join(HERE, "decks", "assets", "salesforce_logo_small.png"), "rb").read()).decode()

CSS = """
header.hx{background:linear-gradient(135deg,#032D60,#0176D3);color:#fff;padding:30px 24px 28px;margin:0}
header.hx .hx-in{max-width:1180px;margin:auto;display:flex;justify-content:space-between;align-items:flex-start;gap:24px}
header.hx .hx-badge{display:inline-block;background:#fff;color:#032D60;border-radius:20px;padding:3px 12px;font-weight:700;font-size:13px}
header.hx h1{margin:10px 0 6px;font-size:32px;line-height:1.2;color:#fff}
header.hx .hx-sub{margin:0;font-size:15.5px;opacity:.95}
header.hx .hx-team{margin:6px 0 0;font-size:14px;opacity:.85}
header.hx .hx-right{display:flex;flex-direction:column;align-items:flex-end;gap:14px;flex-shrink:0}
header.hx .hx-logo{width:74px;height:auto;display:block}
header.hx .hx-lang{display:flex;background:rgba(255,255,255,.15);border-radius:22px;padding:4px}
header.hx .hx-lang button{border:0;background:transparent;color:#fff;font-weight:700;padding:7px 16px;border-radius:18px;cursor:pointer;font-size:14px}
header.hx .hx-lang button.on{background:#fff;color:#032D60}
@media(max-width:700px){header.hx .hx-in{flex-direction:column-reverse}header.hx .hx-right{flex-direction:row;align-items:center;width:100%;justify-content:space-between}}
"""

JS = """function setLang(l){document.body.classList.remove('lang-en','lang-pt');document.body.classList.add('lang-'+l);
document.documentElement.lang=(l==='pt'?'pt-BR':'en');
document.querySelectorAll('.hx-lang button').forEach(function(x){x.classList.toggle('on',x.dataset.l===l)});
try{history.replaceState(null,'','#lang='+l)}catch(e){}}
setLang(location.hash.indexOf('lang=pt')>-1?'pt':'en');"""


def html(kind_en, kind_pt, title_en, title_pt, sub_en, sub_pt):
    """kind = page type for the badge; sub = what the page is (the version and date are added here)."""
    def b(en, pt):
        return '<span class="en">%s</span><span class="pt">%s</span>' % (en, pt)
    return ('<header class="hx"><div class="hx-in"><div class="hx-left">'
            '<span class="hx-badge">%s</span><h1>%s</h1><p class="hx-sub">%s</p><p class="hx-team">%s</p></div>'
            '<div class="hx-right"><img class="hx-logo" alt="Salesforce" src="data:image/png;base64,%s">'
            '<div class="hx-lang"><button data-l="en" onclick="setLang(\'en\')">EN</button><button data-l="pt" onclick="setLang(\'pt\')">PT</button></div></div>'
            '</div></header>') % (
        b("%s · %s" % (VERSION, kind_en), "%s · %s" % (VERSION, kind_pt)),
        b(title_en, title_pt),
        b("%s · Version %s · %s" % (sub_en, VERSION, DATE_EN), "%s · Versão %s · %s" % (sub_pt, VERSION, DATE_PT)),
        b("Team 1: " + TEAM, "Time 1: " + TEAM),
        _LOGO)
