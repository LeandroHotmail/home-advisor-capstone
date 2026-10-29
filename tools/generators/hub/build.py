import os, sys, html as H
sys.path.insert(0, os.path.dirname(__file__))
from tasks import TASKS, AREAS

ROOT = "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/"
REPO = "https://github.com/LeandroHotmail/home-advisor-capstone"
SNAP = "2026-10-29"

def b(en, pt):  # bilingual inline
    return '<span class="en">%s</span><span class="pt">%s</span>' % (en, pt)

def href(p):
    return p.replace(" ", "%20")

# Google Drive links for the decks: paste the "Copy link" URL of each file here, then rebuild.
DRIVE = {
    "01 Build Brief/Build Brief - Team 1 Home Advisor V6.pptx": "",
    "03 Technical Presentation/Technical Solution - Team 1 Home Advisor V6.pptx": "",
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

JS = """
function setLang(l){document.body.className='lang-'+l;document.documentElement.lang=(l==='pt'?'pt-BR':'en');
document.querySelectorAll('.lang button').forEach(function(x){x.classList.toggle('on',x.dataset.l===l)});
try{history.replaceState(null,'','#lang='+l)}catch(e){}}
function filt(k){document.querySelectorAll('.filters button').forEach(function(x){x.classList.toggle('on',x.dataset.k===k)});
document.querySelectorAll('#tasks tbody tr').forEach(function(r){var s=r.dataset.s,p=r.dataset.p;
r.style.display=(k==='all'||s===k||p===k)?'':'none'})}
setLang(location.hash.indexOf('lang=en')>-1?'en':'pt');
"""

def page():
    done = sum(1 for t in TASKS if t[4] == "Done")
    out = []
    out.append('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Home Advisor Capstone: Project Hub</title><style>%s</style></head><body class="lang-pt">' % CSS)
    out.append('<header><div class="in"><div><span class="badge">Project Hub · Team 1</span><h1>Home Advisor: %s</h1><p>%s</p></div>'
               '<div class="lang"><button data-l="pt" onclick="setLang(\'pt\')">PT</button><button data-l="en" onclick="setLang(\'en\')">EN</button></div></div></header>'
               % (b("Capstone Project Hub", "Central do Projeto Capstone"),
                  b("Home Furnishing Retailer · Seattle Capstone · status snapshot " + SNAP, "Home Furnishing Retailer · Capstone Seattle · retrato do status em 29/10/2026")))
    navs = [("status", "Status", "Status"), ("materials", "Materials", "Materiais"), ("rules", "Official rules", "Regras oficiais"),
            ("rubric", "Rubric", "Rubrica"), ("tasks", "Tasks", "Tarefas"), ("agenda", "Presentation", "Apresentação"),
            ("timeline", "Timeline", "Cronograma"), ("team", "Team and workflow", "Time e fluxo")]
    out.append("<nav>" + "".join('<a href="#%s">%s</a>' % (i, b(e, p)) for i, e, p in navs) + "</nav><main>")

    # Status
    out.append('<section id="status"><h2>%s</h2><div class="grid g4">' % b("Where we are", "Onde estamos"))
    cards = [("Apex", "7/7", b("tests pass", "testes passando")),
             ("Preview", "19/20", b("scenarios pass (16 on the first run)", "cenários passando (16 na primeira)")),
             ("Testing Center", "6/6", b("pilot responses pass; 123 cases calibrated, full run next", "respostas do piloto aprovadas; 123 casos calibrados, rodada completa a seguir")),
             (b("Tasks", "Tarefas"), "%d/%d" % (done, len(TASKS)), b("done", "concluídas"))]
    for k, n, d in cards:
        out.append('<div class="card"><div class="kind">%s</div><div class="big">%s</div><p>%s</p></div>' % (k, n, d))
    out.append('</div><div class="note info">%s</div></section>' % b(
        "The agent is deployed and tested in the sandbox and meets the minimum build. The biggest gaps are in <b>business impact</b> (Business Value Statement, consumption model, deployment plan) and <b>presentation</b> (roles, final deck, rehearsal). Live task status: GitHub Project.",
        "O agente está implantado e testado na sandbox e atende ao build mínimo. As maiores lacunas estão em <b>impacto de negócio</b> (Business Value Statement, modelo de consumo, plano de deploy) e <b>apresentação</b> (papéis, deck final, ensaio). Status vivo das tarefas: GitHub Project."))

    # Materials
    mats = [
     ("Capstone", "Capstone", "Home_Advisor_Capstone_Use_Case.html", "Capstone use case (start here)", "Caso de uso do Capstone (comece aqui)", "The challenge, the rules, the official case and the solution in pictures", "O desafio, as regras, o caso oficial e a solução em desenhos"),
     ("State", "Estado", "PROJECT_STATE.md", "Project state (read first)", "Estado do projeto (leia primeiro)", "Decisions, lessons, where things live, next steps", "Decisões, lições, onde fica cada coisa, próximos passos"),
     ("Guide", "Guia", "Home_Advisor_Capstone_Guide_V6_PT.html", "Capstone guide V6 (PT)", "Guia do Capstone V6 (PT)", "Use case, design, deploy, tests, demo", "Caso de uso, desenho, deploy, testes, demo"),
     ("Guide", "Guia", "Home_Advisor_Capstone_Guide_V6_EN.html", "Capstone guide V6 (EN)", "Guia do Capstone V6 (EN)", "English version for Seattle", "Versão em inglês para Seattle"),
     ("Deck", "Deck", "01 Build Brief/Build Brief - Team 1 Home Advisor V6.pptx", "Build Brief V6", "Build Brief V6", "Day 1 peer review", "Revisão com pares no Day 1"),
     ("Deck", "Deck", "03 Technical Presentation/Technical Solution - Team 1 Home Advisor V6.pptx", "Technical Solution V6", "Solução Técnica V6", "Architecture, tests, lessons, demo flow", "Arquitetura, testes, lições, roteiro da demo"),
     ("Build", "Build", "04 SFDX Project/DEPLOY_GUIDE.md", "Deploy guide", "Guia de deploy", "Step by step for the sandbox", "Passo a passo para a sandbox"),
     ("Build", "Build", "04 SFDX Project/force-app/agent/aiAuthoringBundles/HomeAdvisor/HomeAdvisor.agent", "Agent Script", "Agent Script", "HomeAdvisor.agent, 5 subagents", "HomeAdvisor.agent, 5 subagents"),
     ("Tests", "Testes", "04 SFDX Project/tests/home_advisor_testing_center_v6.csv", "Testing Center suite", "Suíte do Testing Center", "123 cases to upload", "123 casos para subir"),
     ("Tests", "Testes", "04 SFDX Project/tests/home_advisor_testing_center_pilot.csv", "Testing Center pilot", "Piloto do Testing Center", "6 cases to calibrate names", "6 casos para calibrar nomes"),
     ("Tests", "Testes", "04 SFDX Project/tests/home_advisor_test_catalog_v6.csv", "Test catalog", "Catálogo de testes", "IDs HA-T001 to HA-T123 by rubric area", "IDs HA-T001 a HA-T123 por área da rubrica"),
     ("Repo", "Repo", "README.md", "README", "README", "Repository layout and status", "Estrutura e status do repositório"),
     ("Repo", "Repo", "CONTRIBUTING.md", "Contributing", "Como contribuir", "Branch, PR, owner approves every merge", "Branch, PR, o dono aprova todo merge"),
     ("Repo", "Repo", "05 Previous Versions/", "Previous versions", "Versões anteriores", "Guides and decks V1 to V5", "Guias e decks V1 a V5"),
    ]
    out.append('<section id="materials"><h2>%s</h2><p class="mut">%s</p><div class="grid g3">' % (b("Project materials", "Materiais do projeto"), b(
        "Every link opens in a new tab. Guides open from your local copy (open this page from the repository folder); decks open in Google Drive; documents, tests and code open on GitHub (sign in with an account that has access).",
        "Todo link abre numa nova aba. Os guias abrem da sua cópia local (abra esta página pela pasta do repositório); os decks abrem no Google Drive; documentos, testes e código abrem no GitHub (entre com uma conta que tenha acesso).")))
    for ke, kp, p, te, tp, de, dp in mats:
        u, where = link(p)
        tag = {"": b("local file", "arquivo local"), "GitHub": "GitHub", "Google Drive": "Google Drive",
               "pending": b("GitHub download · Drive link pending", "download no GitHub · link do Drive pendente")}[where]
        out.append('<a class="card" href="%s" target="_blank" rel="noopener"><div class="kind">%s · %s</div><h4>%s</h4><p>%s</p><p class="mut"><code>%s</code></p></a>' % (u, b(ke, kp), tag, b(te, tp), b(de, dp), H.escape(p)))
    out.append('</div><h3>GitHub</h3><div class="grid g4">')
    for u, te, tp in [(REPO, "Repository", "Repositório"), (REPO + "/issues", "Issues (tasks)", "Issues (tarefas)"), (REPO + "/pulls", "Pull requests", "Pull requests"), ("https://github.com/users/LeandroHotmail/projects/1", "Project board (tasks, owners, due dates)", "Quadro do Project (tarefas, responsáveis, prazos)")]:
        out.append('<a class="card" href="%s" target="_blank" rel="noopener"><div class="kind">GitHub</div><h4>%s</h4><p class="mut">%s</p></a>' % (u, b(te, tp), u))
    out.append('</div></section>')

    # Rules
    rules = [
     (b("Live demo, never pre-recorded", "Demo ao vivo, nunca gravada"), b("Run it in the Dev Org (sandbox). The panel watches how the team adapts to unexpected agent behavior.", "Na Dev Org (sandbox). A banca observa como o time reage a um comportamento inesperado do agente.")),
     (b("50 minutes", "50 minutos"), b("30 to 35 min presentation plus 15 to 20 min Q&A and feedback, to a panel playing a CTO at UAT: “Is this ready to proceed to UAT?”", "30 a 35 min de apresentação mais 15 a 20 de perguntas e feedback, para uma banca no papel de CTO em UAT: “Is this ready to proceed to UAT?”")),
     (b("Equal roles", "Papéis iguais"), b("Every member presents a clear, equal part and explains what they contributed. DS and FDE contribute to the build; managers to the engagement.", "Cada membro apresenta uma parte clara e igual e explica o que fez. DS e FDE contribuem no build; gestores no engajamento.")),
     (b("Minimum build", "Build mínimo"), b("New Agent Builder with Agent Script, at least one topic, one action and one prompt template. Apex and Flow are additions.", "New Agent Builder com Agent Script, ao menos um topic, uma action e um prompt template. Apex e Flow são complementos.")),
     (b("Scoring", "Avaliação"), b("6 rubric areas, levels 1 to 4. Pass at 50% (Level 2); aim for Level 3. Same score for the whole team.", "6 áreas da rubrica, níveis 1 a 4. Aprovação com 50% (Nível 2); mire no Nível 3. Mesma nota para o time todo.")),
     (b("Individual", "Individual"), b("Experience Quiz on Day 4 (30 questions, 60 min); retake on Day 5 if needed. Documentation is for the team only.", "Experience Quiz no Day 4 (30 perguntas, 60 min); nova tentativa no Day 5 se preciso. A documentação é só para o time.")),
    ]
    out.append('<section id="rules"><h2>%s</h2><div class="grid g3">' % b("Official rules (Participant Guide)", "Regras oficiais (Participant Guide)"))
    for t, d in rules:
        out.append('<div class="card"><h4>%s</h4><p>%s</p></div>' % (t, d))
    out.append('</div></section>')

    # Rubric
    rub = [
     ("1", b("Use case", "Caso de uso"), '<span class="bd part">2-3</span>', b("Job story, personas, official KPIs, Williams Sonoma and Lennar context.", "Job story, personas, KPIs oficiais, contexto Williams Sonoma e Lennar."), b("Quantified ROI; journey map; market context.", "ROI quantificado; jornada do cliente; contexto de mercado."), "T03, T14, T20"),
     ("2", b("Solution design", "Desenho da solução"), '<span class="bd ok">3</span>', b("Working Agent Script agent, archetype, Guided Design, AIforce, agentic patterns, architecture.", "Agente em Agent Script funcionando, arquétipo, Guided Design, AIforce, padrões agênticos, arquitetura."), b("Data 360 explained; production scalability of the mock API; omni-channel deployment.", "Data 360 explicado; escalabilidade da API mock em produção; deploy omnicanal."), "T05, T07, T13"),
     ("3", b("Testing", "Testes"), '<span class="bd part">2-3</span>', b("Apex 7/7; 20 multi-turn Preview scenarios; 123-case suite covering functional, edge, guardrail, adversarial, regression.", "Apex 7/7; 20 cenários multi-turno no Preview; suíte de 123 casos com funcional, borda, guardrail, adversarial, regressão."), b("Run the suite; one T&S dimension (bias or perturbation); golden set.", "Rodar a suíte; uma dimensão de T&S (bias ou perturbação); conjunto de referência."), "T08, T09, T10, T19"),
     ("4", b("Security", "Segurança"), '<span class="bd ok">3</span>', b("Permission set, user-mode SOQL, identity re-checked in Apex, Trust Layer, injection and data-extraction tests.", "Permission set, SOQL em modo de usuário, identidade conferida no Apex, Trust Layer, testes de injeção e extração de dados."), b("Explain Trust Layer input/output filtering live; API security assessment for Level 4.", "Explicar ao vivo o filtro de entrada e saída do Trust Layer; avaliação de segurança da API para o Nível 4."), "T05, T17"),
     ("5", b("Business impact", "Impacto de negócio"), '<span class="bd gap">1-2</span>', b("KPIs and a roadmap draft.", "KPIs e rascunho de roadmap."), b("Business Value Statement, consumption model, deployment plan, performance tracking.", "Business Value Statement, modelo de consumo, plano de deploy, acompanhamento de performance."), "T03, T04, T05, T06, T14"),
     ("6", b("Presentation", "Apresentação"), '<span class="bd todo">—</span>', b("Build Brief V6 and technical deck V6 ready.", "Build Brief V6 e deck técnico V6 prontos."), b("Roles, final deck on the template, Q&A prep, live rehearsal.", "Papéis, deck final no template, preparação de perguntas, ensaio ao vivo."), "T02, T15, T16, T17, T18"),
    ]
    out.append('<section id="rubric"><h2>%s</h2><p class="mut">%s</p>' % (b("Rubric checklist", "Checklist da rubrica"), b("Level is our own estimate, not the panel's. Target: Level 3 in every area.", "O nível é a nossa estimativa, não a da banca. Meta: Nível 3 em todas as áreas.")))
    out.append(table(["#", b("Area", "Área"), b("Now", "Hoje"), b("Evidence", "Evidência"), b("Missing for Level 3+", "Falta para o Nível 3+"), b("Tasks", "Tarefas")], rub))
    out.append('</section>')

    # Tasks
    out.append('<section id="tasks"><h2>%s</h2><div class="note info">%s</div>' % (b("Tasks", "Tarefas"), b(
        "This table is a snapshot of " + SNAP + ". The live list, with owner, due date and status, is in GitHub Issues and the GitHub Project board. Update there; this page is refreshed by PR.",
        "Esta tabela é um retrato de 29/10/2026. A lista viva, com responsável, prazo e status, fica nas Issues e no quadro do GitHub Project. Atualize lá; esta página é atualizada por PR.")))
    out.append('<div class="filters">')
    for k, e, p in [("all", "All", "Todas"), ("To do", "To do", "A fazer"), ("Done", "Done", "Feitas"), ("High", "High priority", "Prioridade alta")]:
        out.append('<button data-k="%s" class="%s" onclick="filt(\'%s\')">%s</button>' % (k, "on" if k == "all" else "", k, b(e, p)))
    out.append('</div>')
    rows = []
    for tid, area, pr, owner, st, te, tp, de, dp in TASKS:
        cls, se, sp = STATUS[st]
        ae, ap = AREAS[area]
        ppt, pcls = PRIO[pr]
        rows.append(('<tr data-s="%s" data-p="%s"><td><b>%s</b></td><td>%s<br><span class="mut">%s</span></td><td>%s</td><td><span class="bd %s">%s</span></td><td>%s</td><td class="mut">%s</td><td><span class="bd %s">%s</span></td></tr>'
                     % (st, pr, tid, b(te, tp), b(de, dp), b(ae, ap), pcls, b(pr, ppt), owner if owner not in ("TBD", "Team") else b(owner if owner == "Team" else "to assign", "Time" if owner == "Team" else "a definir"), b("not set", "a definir"), cls, b(se, sp))))
    out.append("<div class='tw'><table><thead><tr><th>ID</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>Status</th></tr></thead><tbody>%s</tbody></table></div>"
               % (b("Task and done when", "Tarefa e critério de pronto"), b("Area", "Área"), b("Priority", "Prioridade"), b("Owner", "Responsável"), b("Due", "Prazo"), "".join(rows)))
    out.append('</section>')

    # Agenda
    ag = [
     ("1", b("Opening and business challenge", "Abertura e desafio de negócio"), "3", b("Why this matters to a multi-brand retailer; Williams Sonoma and Lennar lessons.", "Por que importa para uma varejista multimarca; lições Williams Sonoma e Lennar.")),
     ("2", b("Personas, KPIs and business value", "Personas, KPIs e valor de negócio"), "5", b("Job story, 20% deflection, 90% accuracy, AOV and retention, ROI.", "Job story, 20% de deflexão, 90% de precisão, AOV e retenção, ROI.")),
     ("3", b("Solution design and architecture", "Desenho e arquitetura da solução"), "6", b("Archetype, Guided Design, AIforce, patterns, Agent Script, APIs, Data 360.", "Arquétipo, Guided Design, AIforce, padrões, Agent Script, APIs, Data 360.")),
     ("4", b("Live demo", "Demo ao vivo"), "8-10", b("Bundle, stock, verified order, FAQ, context detour, guardrails.", "Conjunto, estoque, pedido verificado, FAQ, desvio de contexto, guardrails.")),
     ("5", b("Testing and results", "Testes e resultados"), "5", b("Apex, Preview, Testing Center pass rate, one failure-and-fix story.", "Apex, Preview, taxa do Testing Center, uma história de falha e correção.")),
     ("6", b("Security and trust", "Segurança e confiança"), "3", b("Trust Layer, access control, verification inside Apex, adversarial tests.", "Trust Layer, controle de acesso, verificação dentro do Apex, testes adversariais.")),
     ("7", b("Consumption, deployment and roadmap", "Consumo, deploy e roadmap"), "5", b("Consumption model, sandbox to production, performance tracking, Personal Design Consultant.", "Modelo de consumo, sandbox até produção, acompanhamento de performance, Personal Design Consultant.")),
     ("8", b("Close and the UAT ask", "Fechamento e pedido de UAT"), "1-2", b("Ready to proceed to UAT: what is proven, what is next.", "Pronto para seguir para UAT: o que está provado e o que vem a seguir.")),
    ]
    out.append('<section id="agenda"><h2>%s</h2><p class="mut">%s</p>' % (b("Presentation plan (30 to 35 min)", "Plano da apresentação (30 a 35 min)"), b("Suggested split; owners to agree in task T15. Then 15 to 20 min of Q&A.", "Divisão sugerida; responsáveis a combinar na tarefa T15. Depois, 15 a 20 min de perguntas.")))
    out.append(table(["#", b("Block", "Bloco"), "Min", b("Content", "Conteúdo"), b("Presenter", "Apresentador")], [r + (b("to assign", "a definir"),) for r in ag]))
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
    out.append('</main><footer>Home Advisor · Capstone Project Hub · %s</footer><script>%s</script></body></html>' % (SNAP, JS))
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
