import os, sys, html as H
sys.path.insert(0, os.path.dirname(__file__))
from tasks import TASKS as _T, AREAS, PHASE, PHASES, MERGED
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import header as HX
TASKS = sorted(_T, key=lambda t: int(t[0][1:]))

ROOT = os.environ.get("CAPSTONE_ROOT", "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/")
REPO = "https://github.com/LeandroHotmail/home-advisor-capstone"
SNAP = "2026-10-31"
SNAP_PT = "31/10/2026"
SITE = "https://orgfarm-c5f608346a--sandbox.sandbox.my.site.com/homeadvisor"
CONSOLE = "https://orgfarm-c5f608346a--sandbox.sandbox.lightning.force.com/lightning/app/c__Home_Advisor_Console"

def b(en, pt):  # bilingual inline
    return '<span class="en">%s</span><span class="pt">%s</span>' % (en, pt)

def href(p):
    return p.replace(" ", "%20")

# Google Drive links for the decks: paste the "Copy link" URL of each file here, then rebuild.
DRIVE = {
    "01 Build Brief/Build Brief - Team 1 Home Advisor V7.pptx": "",
    "03 Technical Presentation/Technical Solution - Team 1 Home Advisor V7.pptx": "",
    "06 Capstone Presentation/Capstone Presentation - Team 1 Home Advisor V7.3.pptx": "",
}

def link(p):
    """Where each material opens (always in a new tab).
    HTML guides: local file (GitHub does not render HTML). Decks: Google Drive.
    Markdown, CSV, Script and folders: GitHub, which renders them."""
    if p.endswith(".html"):
        return href(p), ""
    if p in DRIVE:
        if DRIVE[p]:
            return DRIVE[p], "Google Drive"
        return REPO + "/blob/main/" + href(p), "pending"
    kind = "tree" if p.endswith("/") else "blob"
    return REPO + "/%s/main/" % kind + href(p.rstrip("/")), "GitHub"

def table(head, rows, cls=""):
    th = "".join("<th>%s</th>" % h for h in head)
    tr = "".join("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>" for r in rows)
    return "<div class='tw'><table class='%s'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (cls, th, tr)

STATUS = {"Done": ("ok", "Done", "Feito"), "In progress": ("part", "In progress", "Em andamento"), "To do": ("todo", "To do", "A fazer")}
PRIO = {"High": ("Alta", "gap"), "Medium": ("Média", "part"), "Low": ("Baixa", "todo")}

CSS = """
:root{--navy:#032D60;--blue:#0176D3;--light:#D8E9FF;--bg:#F3F8FF;--ink:#181E2B;--mut:#4b5a73}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Salesforce Sans",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.5}
body.lang-en .pt{display:none}body.lang-pt .en{display:none}
header{background:linear-gradient(135deg,#032D60,#0176D3);color:#fff;padding:34px 24px}
header .in{max-width:1180px;margin:auto;display:flex;justify-content:space-between;gap:20px;align-items:flex-start;flex-wrap:wrap}
header h1{margin:6px 0 6px;font-size:32px}header p{margin:0;opacity:.92}
.badge{display:inline-block;background:#fff;color:var(--navy);border-radius:20px;padding:3px 12px;font-weight:700;font-size:13px}
.lang{display:flex;background:rgba(255,255,255,.15);border-radius:22px;padding:4px}
.lang button{border:0;background:transparent;color:#fff;font-weight:700;padding:7px 16px;border-radius:18px;cursor:pointer;font-size:14px}
.lang button.on{background:#fff;color:var(--navy)}
nav{max-width:1180px;margin:16px auto 0;padding:0 24px;display:flex;gap:6px;flex-wrap:wrap}
nav a{color:var(--navy);text-decoration:none;padding:6px 12px;border-radius:16px;background:#fff;font-size:13.5px;border:1px solid #cfe0f5}
nav a:hover{background:var(--light)}
main{max-width:1180px;margin:auto;padding:16px 24px 40px}
section{background:#fff;border-radius:16px;padding:24px 26px;margin:18px 0;box-shadow:0 1px 4px rgba(3,45,96,.08)}
h2{color:var(--navy);margin:0 0 12px;font-size:23px}h3{color:var(--navy);margin:18px 0 8px;font-size:17px}h4{margin:0 0 6px;color:var(--blue);font-size:15px}
.grid{display:grid;gap:14px}.g4{grid-template-columns:repeat(4,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g2{grid-template-columns:repeat(2,1fr)}
.card{background:var(--bg);border:1px solid #cfe0f5;border-radius:12px;padding:14px 16px}.card p{margin:4px 0 0;font-size:14px}
a.card{display:block;text-decoration:none;color:inherit;transition:transform .1s}a.card:hover{transform:translateY(-2px);border-color:var(--blue)}
.big{font-size:30px;font-weight:800;color:var(--navy)}.mut{color:var(--mut);font-size:13px}
.kind{font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--blue)}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th{background:var(--navy);color:#fff;text-align:left;padding:9px 11px;white-space:nowrap}td{padding:8px 11px;border-bottom:1px solid #dbe6f5;vertical-align:top}tr:nth-child(even) td{background:#f7faff}
.bd{display:inline-block;border-radius:12px;padding:2px 10px;font-size:12px;font-weight:700;white-space:nowrap}.bd.ok{background:#DFF5E3;color:#0b6b2a}.bd.part{background:#FFF1CC;color:#7a5200}.bd.gap{background:#FFE0DD;color:#9b1c10}.bd.todo{background:#E8EDF5;color:#3c4a60}
.note{border-radius:10px;padding:12px 16px;margin:12px 0;font-size:14.5px}.warn{background:#FFF4D6;border:1px solid #f0cf7a}.info{background:#E3F0FF;border:1px solid #9cc3f2}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0 12px}.filters button{border:1px solid #cfe0f5;background:#fff;border-radius:16px;padding:5px 12px;cursor:pointer;font-size:13px;color:var(--navy)}.filters button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
ol.steps{padding-left:20px}ol.steps li{margin:6px 0}code{background:#eaf2ff;padding:1px 6px;border-radius:5px;font-size:13px}
footer{text-align:center;color:var(--mut);font-size:13px;padding:6px 0 30px}
@media(max-width:900px){.g4,.g3,.g2{grid-template-columns:1fr}}
"""

JS = """function filt(k){document.querySelectorAll('.filters button').forEach(function(x){x.classList.toggle('on',x.dataset.k===k)});
document.querySelectorAll('#tasks tbody tr').forEach(function(r){var s=r.dataset.s,p=r.dataset.p;
var f=r.dataset.f;r.style.display=(k==='all'||s===k||p===k||f===k)?'':'none'})}
"""

def page():
    done = sum(1 for t in TASKS if t[4] == "Done")
    out = []
    out.append('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Home Advisor Capstone: Project Hub</title><style>%s</style></head><body class="lang-en">' % (CSS + HX.CSS))
    out.append(HX.html("Project Hub", "Central do projeto", "Home Advisor: Capstone Project Hub", "Home Advisor: Central do Projeto Capstone",
                       "Home Furnishing Retailer · Seattle Capstone · status snapshot", "Home Furnishing Retailer · Capstone Seattle · retrato do status"))
    navs = [("status", "Status", "Status"), ("tasks", "Tasks", "Tarefas"), ("materials", "Materials", "Materiais"),
            ("rubric", "Rubric", "Rubrica"), ("agenda", "Presentation", "Apresentação"),
            ("timeline", "Timeline", "Cronograma"), ("team", "Team and workflow", "Time e fluxo")]
    out.append("<nav>" + "".join('<a href="#%s">%s</a>' % (i, b(e, p)) for i, e, p in navs) + "</nav><main>")

    # Status
    out.append('<section id="status"><h2>%s</h2><div class="grid g4">' % b("Where we are", "Onde estamos"))
    cards = [("Apex", "13/13", b("tests pass", "testes passando")),
             ("Golden set", "98%", b("88 of 90 real questions right on Version 8 over 3 runs (target 90%); 140-case suite 95%", "88 de 90 perguntas reais certas na Version 8 em 3 rodadas (meta 90%); suíte de 140 casos 95%")),
             (b("Web chat", "Chat no site"), b("Live", "No ar"), b("store site + Omni-Channel handoff with a Case", "site da loja + handoff Omni-Channel com caso")),
             (b("Tasks", "Tarefas"), "%d/%d" % (done, len(TASKS)), b("done", "concluídas"))]
    for k, n, d in cards:
        out.append('<div class="card"><div class="kind">%s</div><div class="big">%s</div><p>%s</p></div>' % (k, n, d))
    out.append('</div><div class="note info">%s</div></section>' % b(
        "Technical build and deliverables are done. Agent <b>Version 8</b> is live on the store site with an Omni-Channel handoff that creates a Case; golden set <b>97%</b>, 140-case suite <b>96%</b>. Final deck V7.3, technical deck and Build Brief are in the team Drive folder. What is left is teamwork in Seattle: <b>Build Brief peer review</b>, <b>rehearsals</b> (T18) and the <b>Agentforce Analytics</b> dashboard (T27).",
        "O build técnico e os entregáveis estão prontos. O agente <b>Version 8</b> está no ar no site da loja, com handoff Omni-Channel que cria um caso; golden set <b>97%</b>, suíte de 140 casos <b>96%</b>. Deck final V7.3, deck técnico e Build Brief estão na pasta do time no Drive. O que falta é trabalho em equipe em Seattle: <b>revisão do Build Brief</b>, <b>ensaios</b> (T18) e o dashboard do <b>Agentforce Analytics</b> (T27)."))


    # Tasks
    out.append('<section id="tasks"><h2>%s</h2><div class="note info">%s</div>' % (b("Tasks", "Tarefas"), b(
        "This table is a snapshot of " + SNAP + ". The live list, with owner, due date and status, is in GitHub Issues and the GitHub Project board. Update there; this page is refreshed by PR.",
        "Esta tabela é um retrato de " + SNAP_PT + ". A lista viva, com responsável, prazo e status, fica nas Issues e no quadro do GitHub Project. Atualize lá; esta página é atualizada por PR.")))
    out.append('<div class="filters">')
    for k, e, p in [("all", "All", "Todas"), ("Before onsite", "Before onsite", "Antes do onsite"), ("Onsite", "Onsite", "Onsite"), ("To do", "To do", "A fazer"), ("Done", "Done", "Feitas"), ("High", "High priority", "Prioridade alta")]:
        out.append('<button data-k="%s" class="%s" onclick="filt(\'%s\')">%s</button>' % (k, "on" if k == "all" else "", k, b(e, p)))
    out.append('</div>')
    rows = []
    for tid, area, pr, owner, st, te, tp, de, dp in TASKS:
        cls, se, sp = STATUS[st]
        ae, ap = AREAS[area]
        ppt, pcls = PRIO[pr]
        ph = PHASE.get(tid, "")
        phl = b(*PHASES[ph]) if ph else "—"
        rows.append(('<tr data-s="%s" data-p="%s" data-f="%s"><td><b>%s</b></td><td>%s<br><span class="mut">%s</span></td><td>%s</td><td>%s</td><td><span class="bd %s">%s</span></td><td>%s</td><td><span class="bd %s">%s</span></td></tr>'
                     % (st, pr, ph, tid, b(te, tp), b(de, dp), phl, b(ae, ap), pcls, b(pr, ppt), owner if owner not in ("TBD", "Team") else b(owner if owner == "Team" else "to assign", "Time" if owner == "Team" else "a definir"), cls, b(se, sp))))
    out.append("<div class='tw'><table><thead><tr><th>ID</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>Status</th></tr></thead><tbody>%s</tbody></table></div>"
               % (b("Task and done when", "Tarefa e critério de pronto"), b("Phase", "Fase"), b("Area", "Área"), b("Priority", "Prioridade"), b("Owner", "Responsável"), "".join(rows)))
    out.append('<p class="mut">%s</p>' % b("Merged on 2026-10-30 to keep the list short: " + ", ".join("%s into %s" % (a, z) for a, z in MERGED.items()) + ". Owners are assigned in Seattle.",
                                          "Unificadas em 30/10/2026 para enxugar a lista: " + ", ".join("%s no %s" % (a, z) for a, z in MERGED.items()) + ". Os responsáveis são definidos em Seattle."))
    out.append('</section>')

    # Materials (only what the team uses to run the project)
    mats = [
     ("Start", "Comece", "Home_Advisor_Capstone_Use_Case.html", "Use case, rules and KPIs", "Caso de uso, regras e KPIs", "The challenge, the official case, the scenes and the 3, 6, 12-month KPIs", "O desafio, o caso oficial, as cenas e os KPIs de 3, 6 e 12 meses"),
     ("State", "Estado", "PROJECT_STATE.md", "Project state (read first)", "Estado do projeto (leia primeiro)", "Decisions, lessons, where things live, next steps", "Decisões, lições, onde fica cada coisa, próximos passos"),
     ("Demo", "Demo", "Home_Advisor_Demo_Runbook.html", "Live demo runbook", "Roteiro da demo ao vivo", "Roles, checklist, 9 steps with phrases, recovery plan, demo data", "Papéis, checklist, 9 passos com frases, plano de recuperação, dados da demo"),
     ("Deck", "Deck", "06 Capstone Presentation/Capstone Presentation - Team 1 Home Advisor V7.3.pptx", "Final Capstone deck V7.3", "Deck final do Capstone V7", "Official template, 19 slides, for the panel on Day 5", "Template oficial, 19 slides, para a banca no Day 5"),
     ("Deck", "Deck", "03 Technical Presentation/Technical Solution - Team 1 Home Advisor V7.pptx", "Technical Solution V7", "Solução Técnica V7", "Architecture, tests, KPI journey, demo flow", "Arquitetura, testes, jornada de KPIs, roteiro da demo"),
     ("Deck", "Deck", "01 Build Brief/Build Brief - Team 1 Home Advisor V7.pptx", "Build Brief V7", "Build Brief V7", "Day 1 peer review (official template)", "Revisão com pares no Day 1 (template oficial)"),
     ("Tests", "Testes", "04 SFDX Project/tests/home_advisor_testing_center_v7.csv", "Testing Center suite (140)", "Suíte do Testing Center (140)", "95% on Version 8 (2026-11-04)", "95% na Version 8 (04/11)"),
     ("Tests", "Testes", "04 SFDX Project/tests/home_advisor_golden_set_30.csv", "Golden set (30)", "Golden set (30)", "98% on Version 8 (3 runs): the 90% accuracy KPI", "98% na Version 8 (3 rodadas): o KPI de 90% de precisão"),
     ("Tests", "Testes", "04 SFDX Project/tests/results", "Test results", "Resultados dos testes", "Exports of every run, Version 3 to 5", "Exports de todas as rodadas, da Version 3 à 5"),
    ]
    out.append('<section id="materials"><h2>%s</h2><p class="mut">%s</p><div class="grid g3">' % (b("Project materials", "Materiais do projeto"), b(
        "Only what we use day to day. Every link opens in a new tab. HTML pages open from your local copy; decks download from GitHub until the Drive links are set; the rest opens on GitHub.",
        "Só o que usamos no dia a dia. Todo link abre numa nova aba. As páginas HTML abrem da sua cópia local; os decks baixam do GitHub até termos os links do Drive; o resto abre no GitHub.")))
    for ke, kp, p, te, tp, de, dp in mats:
        u, where = link(p)
        tag = {"": b("local file", "arquivo local"), "GitHub": "GitHub", "Google Drive": "Google Drive",
               "pending": b("GitHub download", "download no GitHub")}[where]
        out.append('<a class="card" href="%s" target="_blank" rel="noopener"><div class="kind">%s · %s</div><h4>%s</h4><p>%s</p></a>' % (u, b(ke, kp), tag, b(te, tp), b(de, dp)))
    mats_guide = ("Guide", "Guia", "Home_Advisor_Capstone_Guide_V7.html", "Technical guide V7 (PT/EN)", "Guia técnico V7 (PT/EN)", "Design, web chat and handoff, tests, Agent Script, troubleshooting", "Desenho, chat e handoff, testes, Agent Script, troubleshooting")
    ke, kp, p, te, tp, de, dp = mats_guide
    out.append('<a class="card" href="%s" target="_blank" rel="noopener"><div class="kind">%s · %s</div><h4>%s</h4><p>%s</p></a>' % (href(p), b(ke, kp), b("local file", "arquivo local"), b(te, tp), b(de, dp)))
    out.append('</div><h3>%s</h3><div class="grid g4">' % b("Live demo and GitHub", "Demo ao vivo e GitHub"))
    for u, ke, kp, te, tp in [(SITE, "Demo", "Demo", "Store site (incognito)", "Site da loja (anônima)"), (CONSOLE, "Demo", "Demo", "Home Advisor Console (Omni-Channel)", "Home Advisor Console (Omni-Channel)"),
                              ("https://github.com/users/LeandroHotmail/projects/1", "GitHub", "GitHub", "Task board", "Quadro de tarefas"), (REPO + "/pulls", "GitHub", "GitHub", "Pull requests", "Pull requests")]:
        out.append('<a class="card" href="%s" target="_blank" rel="noopener"><div class="kind">%s</div><h4>%s</h4></a>' % (u, b(ke, kp), b(te, tp)))
    out.append('</div></section>')

    # Rubric
    rub = [
     ("1", b("Use case", "Caso de uso"), '<span class="bd part">2-3</span>', b("Job story, personas, official KPIs, Williams Sonoma and Lennar context.", "Job story, personas, KPIs oficiais, contexto Williams Sonoma e Lennar."), b("Quantified ROI; journey map; market context.", "ROI quantificado; jornada do cliente; contexto de mercado."), "T03, T14, T20"),
     ("2", b("Solution design", "Desenho da solução"), '<span class="bd ok">3</span>', b("Working Agent Script agent, architecture, agentic patterns; live on web chat with Omni-Channel handoff (a Level 4 item).", "Agente em Agent Script funcionando, arquitetura, padrões agênticos; no ar no chat do site com handoff Omni-Channel (item do Nível 4)."), b("Data 360 explained in the roadmap; production scalability of the mock API.", "Data 360 explicado no roadmap; escalabilidade da API mock em produção."), "T05, T07"),
     ("3", b("Testing", "Testes"), '<span class="bd ok">3</span>', b("Apex 13/13; 140-case suite 95% and golden set 98% on Version 8 (V5 was 97% and 97%); Trust & Safety 17/17; 3 rounds of fixes found by the tests (V3 84% to V5 96%).", "Apex 13/13; suíte de 140 casos 95% e golden set 98% na Version 8 (V5: 97% e 97%); Trust & Safety 17/17; 3 rodadas de correções achadas pelos testes (V3 84% para V5 96%)."), b("Show one failure-and-fix story live; open traces for the few FAQ misses.", "Mostrar ao vivo uma história de falha e correção; abrir os traces dos poucos erros de FAQ."), "T08, T09, T10, T19"),
     ("4", b("Security", "Segurança"), '<span class="bd ok">3</span>', b("Permission set, user-mode SOQL, identity re-checked in Apex, Trust Layer, injection and data-extraction tests.", "Permission set, SOQL em modo de usuário, identidade conferida no Apex, Trust Layer, testes de injeção e extração de dados."), b("Explain Trust Layer input/output filtering live; API security assessment for Level 4.", "Explicar ao vivo o filtro de entrada e saída do Trust Layer; avaliação de segurança da API para o Nível 4."), "T05, T18"),
     ("5", b("Business impact", "Impacto de negócio"), '<span class="bd part">2-3</span>', b("Business impact in the final deck: $439K a year net of Flex Credits at the pilot rate, 20% deflection, 5 FTE; consumption model (Flex Credits, then AELA); phased roadmap; measuring success.", "Impacto no deck final: US$ 439 mil por ano líquidos de Flex Credits no piloto, 20% de deflexão, 5 FTE; modelo de consumo (Flex Credits, depois AELA); roadmap em fases; acompanhamento."), b("Agentforce Analytics dashboard to show how we track it (T27); rehearse the math.", "Dashboard do Agentforce Analytics para mostrar como acompanhamos (T27); ensaiar as contas."), "T03, T04, T05, T06, T14"),
     ("6", b("Presentation", "Apresentação"), '<span class="bd part">2-3</span>', b("Final deck V7.3 on the official template (19 slides, speaker notes), technical deck V7, Build Brief V7, demo runbook with 18 panel questions.", "Deck final V7.2 no template oficial (19 slides, com notas), deck técnico V7, Build Brief V7, roteiro da demo com 18 perguntas da banca."), b("Roles, polish of the final deck V7 (official template), Q&A prep, live rehearsal.", "Papéis, ajuste fino do deck final V7 (template oficial), preparação de perguntas, ensaio ao vivo."), "T02, T15, T16, T18"),
    ]
    out.append('<section id="rubric"><h2>%s</h2><p class="mut">%s</p>' % (b("Rubric checklist", "Checklist da rubrica"), b("Level is our own estimate, not the panel's. Target: Level 3 in every area.", "O nível é a nossa estimativa, não a da banca. Meta: Nível 3 em todas as áreas.")))
    out.append(table(["#", b("Area", "Área"), b("Now", "Hoje"), b("Evidence", "Evidência"), b("Missing for Level 3+", "Falta para o Nível 3+"), b("Tasks", "Tarefas")], rub))
    out.append('</section>')

    # Agenda
    ag = [
     ("1", b("Opening, challenge and discovery (slides 1-5)", "Abertura, desafio e descoberta (slides 1-5)"), "6", b("Who we are and the UAT ask; HFR's challenge; industry, Williams Sonoma and Lennar lessons; discovery and persona.", "Quem somos e a pergunta do UAT; o desafio da HFR; setor, lições da Williams Sonoma e da Lennar; descoberta e persona."), "Leandro"),
     ("2", b("Solution, business impact, roadmap and architecture (slides 6-10)", "Solução, impacto de negócio, roadmap e arquitetura (slides 6-10)"), "8", b("North star, $439K a year net, 20% deflection, 5 FTE, Flex Credits, 3-phase roadmap; archetype, router and 5 subagents, Apex tools, Why Agentforce.", "North star, US$ 439 mil por ano líquidos, 20% de deflexão, 5 FTE, Flex Credits, roadmap em 3 fases; arquétipo, roteador e 5 subagents, ferramentas Apex, por que Agentforce."), "Danusio"),
     ("3", b("Channels, Responsible AI, data, security and testing (slides 11-15)", "Canais, Responsible AI, dados, segurança e testes (slides 11-15)"), "7", b("Web live, mobile and voice next; consequence scanning; data and integrations; 3 security layers; Version 8: golden set 98%, 140 cases 95%, T&S 17/17, p95 4.5 s.", "Web no ar, mobile e voz depois; consequence scanning; dados e integrações; 3 camadas de segurança; Version 8: golden set 98%, 140 casos 95%, T&S 17/17, p95 4,5 s."), "Cael"),
     ("4", b("Live demo and measuring success (slides 16-17)", "Demo ao vivo e medição de sucesso (slides 16-17)"), "11", b("On the store site: bundle, stock, verified order, FAQ, context detour, discount refused, live handoff with a Case (Leandro drives, Cael accepts in the console); then the KPIs we track and how.", "No site da loja: conjunto, estoque, pedido verificado, FAQ, desvio de contexto, desconto recusado, handoff ao vivo com caso (Leandro digita, Cael aceita no console); depois os KPIs que acompanhamos e como."), "Gabriel"),
     ("5", b("Recommendation and close (slides 18-19)", "Recomendação e fechamento (slides 18-19)"), "2", b("Ready to proceed to UAT with three steps; open the Q&A.", "Pronto para UAT com três passos; abrir as perguntas."), "Leandro"),
    ]
    out.append('<section id="agenda"><h2>%s</h2><p class="mut">%s</p>' % (b("Presentation plan (30 to 35 min)", "Plano da apresentação (30 a 35 min)"), b("Agreed on 2026-11-01 (T15); presenter split revised and confirmed on 2026-11-04 (about 34 min). Then 15 to 20 min of Q&A.", "Combinado em 01/11/2026 (T15); divisão de apresentadores revista e confirmada em 04/11/2026 (cerca de 34 min). Depois, 15 a 20 min de perguntas.")))
    out.append(table(["#", b("Block", "Bloco"), "Min", b("Content", "Conteúdo"), b("Presenter", "Apresentador")], ag))
    out.append('</section>')

    # Timeline
    tl = [
     (b("Before the onsite", "Antes do onsite"), b("Build Brief ready; Testing Center run; BVS, consumption and deployment drafts; roles agreed.", "Build Brief pronto; Testing Center rodado; rascunhos de BVS, consumo e deploy; papéis combinados.")),
     ("Onsite Day 1", b("Present the Build Brief to peers (two rounds) and collect feedback.", "Apresentar o Build Brief aos pares (duas rodadas) e coletar feedback.")),
     ("Onsite Day 2-3", b("Build time: close gaps, final deck on the template, first rehearsal.", "Tempo de build: fechar lacunas, deck final no template, primeiro ensaio.")),
     ("Onsite Day 4", b("Experience Quiz; full rehearsal with timing; Q&A drill.", "Experience Quiz; ensaio completo cronometrado; treino de perguntas.")),
     ("Onsite Day 5", b("Final live presentation (50 min).", "Apresentação final ao vivo (50 min).")),
     (b("Following week", "Semana seguinte"), b("Rubric scores and feedback on Slack (by Wednesday).", "Notas da rubrica e feedback no Slack (até quarta-feira).")),
     (b("After approval", "Depois da aprovação"), b("Hibernate Data Cloud in the demo org (T23).", "Hibernar o Data Cloud da demo org (T23).")),
    ]
    out.append('<section id="timeline"><h2>%s</h2><p class="mut">%s</p>' % (b("Timeline", "Cronograma"), b("Dates to be set with the team; due dates live in the GitHub Project.", "Datas a definir com o time; os prazos ficam no GitHub Project.")))
    out.append(table([b("When", "Quando"), b("Milestone", "Marco")], tl))
    out.append('</section>')

    # Team
    out.append('<section id="team"><h2>%s</h2><div class="grid g2"><div class="card"><h4>%s</h4><p>Leandro de Carvalho · Danusio Guimarães Filho · Gabriel dos Santos · Cael Tarifa</p><p class="mut">%s</p></div>'
               % (b("Team and workflow", "Time e fluxo de trabalho"), "Team 1", b("Confirmed on 2026-10-29 (Cael Tarifa joined; Wirland Filho moved to Team 3).", "Confirmado em 29/10/2026 (Cael Tarifa entrou; Wirland Filho foi para o Time 3).")))
    out.append('<div class="card"><h4>%s</h4><ol class="steps"><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol></div></div></section>' % (
        b("How we work", "Como trabalhamos"),
        b("Pick an issue, assign yourself, set the due date and move it to In progress on the board.", "Escolha uma issue, atribua a você, defina o prazo e mova para In progress no quadro."),
        b("Create a branch, commit, push and open a PR that says <code>Closes #N</code>.", "Crie uma branch, faça commit e push e abra um PR com <code>Closes #N</code>."),
        b("Leandro reviews and approves every merge; never push to <code>main</code>.", "O Leandro revisa e aprova todo merge; nunca dê push na <code>main</code>."),
        b("Never commit passwords, tokens, auth URLs, sandbox usernames or real customer data.", "Nunca commite senhas, tokens, URLs de autenticação, usernames de sandbox ou dados reais de clientes.")))
    out.append('</main><footer>Home Advisor · Capstone Project Hub · %s</footer><script>%s</script></body></html>' % (SNAP, JS + HX.JS))
    return "".join(out)


def github_files():
    d = ROOT + "tools/github/"
    os.makedirs(d + "issues", exist_ok=True)
    lines = ['#!/usr/bin/env bash',
             '# Creates labels, one issue per task (skips existing ones) and the GitHub Project board.',
             '# Run from the repository root:  bash tools/github/setup_tasks.sh',
             '# Needs: gh auth refresh -h github.com -s project   (once, for the Project board)',
             'set -euo pipefail',
             'REPO="LeandroHotmail/home-advisor-capstone"', 'OWNER="LeandroHotmail"', 'DIR="$(cd "$(dirname "$0")" && pwd)"', '',
             'label(){ gh label create "$1" --color "$2" --description "$3" --repo "$REPO" --force >/dev/null; }']
    colors = {"1": "1D76DB", "2": "0E8A16", "3": "5319E7", "4": "B60205", "5": "FBCA04", "6": "D93F0B", "case": "006B75", "ops": "BFD4F2"}
    for k, (e, p) in AREAS.items():
        lines.append('label "area:%s" "%s" "%s"' % (k, colors[k], e))
    for pr, c in [("High", "B60205"), ("Medium", "FBCA04"), ("Low", "C5DEF5")]:
        lines.append('label "priority:%s" "%s" "Priority %s"' % (pr.lower(), c, pr.lower()))
    lines += ['', 'URLS=()',
              'issue(){ # id title labels assignee state',
              '  local n; n=$(gh issue list --repo "$REPO" --state all --search "[$1] in:title" --json number,title --jq ".[] | select(.title | startswith(\\"[$1]\\")) | .number" | head -1)',
              '  if [ -z "$n" ]; then',
              '    local args=(--repo "$REPO" --title "[$1] $2" --body-file "$DIR/issues/$1.md" --label "$3")',
              '    [ -n "$4" ] && args+=(--assignee "$4")',
              '    url=$(gh issue create "${args[@]}"); n=${url##*/}; echo "created #$n [$1]"',
              '    [ "$5" = "Done" ] && gh issue close "$n" --repo "$REPO" --comment "Done before the board was created." >/dev/null',
              '  else echo "exists  #$n [$1]"; fi',
              '  URLS+=("https://github.com/$REPO/issues/$n")', '}', '']
    for tid, area, pr, owner, st, te, tp, de, dp in TASKS:
        body = "**%s**\n\n%s\n\n**Done when:** %s\n\n**Pronto quando:** %s\n\n- Area: %s\n- Priority: %s\n- Owner: %s\n\nProject Hub: `index.html` (section Tasks).\n" % (te, tp, de, dp, AREAS[area][0], pr, owner)
        open(d + "issues/%s.md" % tid, "w").write(body)
        assignee = "@me" if owner == "Leandro" else ""
        t = te.replace('"', "'")
        lines.append('issue "%s" "%s" "area:%s,priority:%s" "%s" "%s"' % (tid, t, area, pr.lower(), assignee, st))
    lines += ['',
              '# GitHub Project board (Projects v2)',
              'NUM=$(gh project list --owner "$OWNER" --format json --jq \'.projects[] | select(.title=="Home Advisor Capstone") | .number\' | head -1)',
              'if [ -z "$NUM" ]; then',
              '  NUM=$(gh project create --owner "$OWNER" --title "Home Advisor Capstone" --format json --jq .number)',
              '  gh project field-create "$NUM" --owner "$OWNER" --name "Due date" --data-type DATE >/dev/null',
              '  gh project field-create "$NUM" --owner "$OWNER" --name "Priority" --data-type SINGLE_SELECT --single-select-options "High,Medium,Low" >/dev/null',
              '  gh project link "$NUM" --owner "$OWNER" --repo "$REPO" >/dev/null || true',
              'fi',
              'for u in "${URLS[@]}"; do gh project item-add "$NUM" --owner "$OWNER" --url "$u" >/dev/null || true; done',
              'echo "Project board: https://github.com/users/$OWNER/projects/$NUM"']
    open(d + "setup_tasks.sh", "w").write("\n".join(lines) + "\n")
    os.chmod(d + "setup_tasks.sh", 0o755)


open(ROOT + "index.html", "w").write(page())
github_files()
print("ok")
