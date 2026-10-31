"""Technical guide V7: one bilingual file (PT/EN toggle) built from the two V6 guides.

Adds the T24 web chat + Omni-Channel handoff with an auto Case, lessons 16-18, the KPI journey
(from usecase/kpis.py) and the Data 360 decision; fixes every "pending" that is now done.
Usage: python3 build_v7.py   (writes Home_Advisor_Capstone_Guide_V7.html in ROOT)
"""
import os, re, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("CAPSTONE_ROOT", "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/")
sys.path.insert(0, os.path.join(HERE, "..", "usecase"))
import kpi_section as KS  # noqa: E402
sys.path.insert(0, os.path.join(HERE, '..'))
import header as HX  # noqa: E402

OUT = ROOT + "Home_Advisor_Capstone_Guide_V7.html"

# ----------------------------------------------------------------- per-language text
T = {
 "en": {
  "title": ("<title>Home Advisor: Capstone Guide V6</title>", "<title>Home Advisor: Capstone Guide V7</title>"),
  "overview": '<div class="note info"><b>Version V7 (2026-10-30).</b> The Build Brief and the technical deck (both V7) match this page. V7 adds the live web chat on the Home Advisor Store site, the Omni-Channel handoff that creates a Case (section 16), the KPI journey for 3, 6 and 12 months and the Data 360 decision (sections after 12). Still pending: the 140-case Testing Center run, the golden set, the Business Value Statement and the consumption model.</div>',
  "results_pending": ("Still pending: the run of the 140-case Testing Center suite, the 30-question golden set, the end-to-end latency, the 30-minute session timeout, the Omni-Channel route and the Business Value Statement.",
                      "Still pending: the run of the 140-case Testing Center suite, the 30-question golden set and the Business Value Statement. <b>Added on 2026-10-29:</b> web chat on the store site and the Omni-Channel handoff with an automatic Case (section 16)."),
  "warn": ('<div class="note warn">Escalation only shows the handoff message: no Omni-Channel route is configured yet, so nobody receives the chat. Say so in the demo.</div>',
           '<div class="note info"><b>Updated 2026-10-29:</b> escalation now transfers for real. The Omni-Channel flow creates a Case, links it to the Messaging Session and routes the chat to the Home Advisor Queue; the rep answers from the Home Advisor Console (section 16).</div>'),
  "review": [
   ('<tr><td>Session context 30+ minutes</td><td>Context kept across a topic detour (scenario 14).</td><td><span class="bd gap">Pending</span></td><td>Configure the messaging session timeout.</td></tr>',
    '<tr><td>Session context 30+ minutes</td><td>Context kept across a topic detour (scenario 14); the Enhanced Chat session stays open well beyond 30 minutes.</td><td><span class="bd ok">Covered</span></td><td>None.</td></tr>'),
   ('<tr><td>Revenue and cost outcome</td><td>Business Value Statement not written.</td><td><span class="bd gap">Pending</span></td><td>Cost per contact avoided plus assisted sales; consumption model fit.</td></tr>',
    '<tr><td>Revenue and cost outcome</td><td>KPI journey and savings estimate drafted (section KPIs).</td><td><span class="bd part">Partial</span></td><td>Business Value Statement and consumption cost (Flex Credits).</td></tr>'),
   ('<tr><td>Human handoff and guardrails</td><td>Escalation subagent, system rules; discount, safety, card data and injection tested.</td><td><span class="bd part">Partial</span></td><td>Configure the Omni-Channel route (today: message only).</td></tr>',
    '<tr><td>Human handoff and guardrails</td><td>Escalation subagent, system rules; discount, safety, card data and injection tested; live handoff with an automatic Case.</td><td><span class="bd ok">Covered</span></td><td>None.</td></tr>'),
  ],
  "svg": ("(route pending)", "(flow + Case)"),
  "demo": ("the handoff is a message only (no Omni-Channel route yet).", "the handoff is live: a teammate answers from the Home Advisor Console. Run the demo on the store site in an incognito window."),
  "deploy": ("<li><b>Configure session timeout and escalation</b> (section 16): still pending.", "<li><b>Configure session timeout and escalation</b> (section 16): done on 2026-10-29."),
  "trouble_old": "<tr><td>Escalation does nothing</td><td>No Omni-Channel route yet. Configure it in the Builder UI.</td></tr>",
  "trouble_new": [
   ("<b>Seen.</b> The agent says it is connecting you, but nothing reaches Omni-Channel", "<code>@utils.escalate</code> needs a <code>connection messaging</code> block, and the escalation instructions must tell the LLM to <b>call</b> the tool. Instructions that only say “tell them you are connecting them” make it reply with text and skip the transfer."),
   ("<b>Seen.</b> Builder error: <code>outboundRouteName must be in type://name format</code>", "Use <code>flow://Route_to_Home_Advisor_Queue</code>, not the plain API name."),
   ("<b>Seen.</b> The session waits in Home Advisor Queue and never reaches the rep", "The logged-in user (OrgFarm EPIC) was not a queue member. Add the user who is online in Omni-Channel to the queue."),
   ("<b>Seen.</b> Every Lightning app shows “Error initializing the application”; Setup still opens", "Chrome cache, not the org: it works in incognito. Delete the site data for force.com and salesforce.com; in the sandbox, turn off Session Settings → “Enable secure and persistent browser caching”."),
   ("Omni-Channel status list is empty", "Give the user the presence statuses (Available-Live Message, Busy) through the permission set and the Service Cloud User feature license."),
  ],
  "files_ol": "<ol class='steps'><li>Run the 140-case Testing Center suite and record the pass rate per category (T09).</li><li>Write and run the 30-question golden set (90% accuracy, T19).</li><li>Write the Business Value Statement and the consumption model (T03, T04).</li><li>Fix the bundle rules: stay within budget and show the total (T28).</li><li>Storefront for the Home Advisor Store site with product and store images (T26).</li><li>Observability: Agentforce Analytics and traces (T27).</li><li>Teammates as reps and a friendly rep name in the chat (T29).</li><li>Build the final deck on the Capstone template, reusing the KPI slides from the technical deck V7 (T16).</li></ol>",
  "footer": ("Home Advisor: Capstone Guide · V6 · Tested in the sandbox on 2026-10-28", "Home Advisor: Capstone Guide · V7 · Live on web chat since 2026-10-29 · updated 2026-10-30"),
  "nav_kpi": "★ KPIs and Data 360 (V7)",
 },
 "pt": {
  "title": ("<title>Home Advisor: Guia do Capstone V6</title>", "<title>Home Advisor: Guia do Capstone V7</title>"),
  "overview": '<div class="note info"><b>Versão V7 (30/10/2026).</b> O Build Brief e o deck técnico (ambos V7) estão alinhados com esta página. A V7 traz o chat no site Home Advisor Store, o handoff Omni-Channel que cria um caso (seção 16), a jornada de KPIs de 3, 6 e 12 meses e a decisão sobre o Data 360 (seções depois da 12). Continuam pendentes: a rodada de 140 casos no Testing Center, o conjunto de referência, o Business Value Statement e o modelo de consumo.</div>',
  "results_pending": ("Continuam pendentes: a execução da suíte de 140 casos no Testing Center, o conjunto de referência de 30 perguntas, a latência ponta a ponta, o timeout de sessão de 30 minutos, a rota Omni-Channel e o Business Value Statement.",
                      "Continuam pendentes: a execução da suíte de 140 casos no Testing Center, o conjunto de referência de 30 perguntas e o Business Value Statement. <b>Adicionado em 29/10/2026:</b> chat no site da loja e handoff Omni-Channel com caso automático (seção 16)."),
  "warn": ('<div class="note warn">O escalonamento só mostra a mensagem de transferência: ainda não há rota Omni-Channel configurada, então ninguém recebe o chat. Diga isso na demo.</div>',
           '<div class="note info"><b>Atualizado em 29/10/2026:</b> o escalonamento agora transfere de verdade. O fluxo Omni-Channel cria um caso, liga o caso à Messaging Session e manda o chat para a Home Advisor Queue; o atendente responde pelo Home Advisor Console (seção 16).</div>'),
  "review": [
   ('<tr><td>Contexto de sessão de 30+ minutos</td><td>Contexto mantido num desvio de assunto (cenário 14).</td><td><span class="bd gap">Pendente</span></td><td>Configurar o timeout de sessão de messaging.</td></tr>',
    '<tr><td>Contexto de sessão de 30+ minutos</td><td>Contexto mantido num desvio de assunto (cenário 14); a sessão do Enhanced Chat fica aberta bem além de 30 minutos.</td><td><span class="bd ok">Coberto</span></td><td>Nada.</td></tr>'),
   ('<tr><td>Resultado de receita e custo</td><td>Business Value Statement não escrito.</td><td><span class="bd gap">Pendente</span></td><td>Custo por contato evitado mais vendas assistidas; aderência do modelo de consumo.</td></tr>',
    '<tr><td>Resultado de receita e custo</td><td>Jornada de KPIs e estimativa de economia rascunhadas (seção KPIs).</td><td><span class="bd part">Parcial</span></td><td>Business Value Statement e custo de consumo (Flex Credits).</td></tr>'),
   ('<tr><td>Handoff para humano e guardrails</td><td>Subagent de escalonamento, regras de sistema; desconto, segurança, dados de cartão e injeção testados.</td><td><span class="bd part">Parcial</span></td><td>Configurar a rota Omni-Channel (hoje: só a mensagem).</td></tr>',
    '<tr><td>Handoff para humano e guardrails</td><td>Subagent de escalonamento, regras de sistema; desconto, segurança, dados de cartão e injeção testados; handoff ao vivo com caso automático.</td><td><span class="bd ok">Coberto</span></td><td>Nada.</td></tr>'),
  ],
  "svg": ("(rota pendente)", "(fluxo + caso)"),
  "demo": ("o handoff hoje é só uma mensagem (ainda sem rota Omni-Channel).", "o handoff é real: um colega responde pelo Home Advisor Console. Faça a demo no site da loja, numa janela anônima."),
  "deploy": ("<li><b>Configure o timeout de sessão e o escalonamento</b> (seção 16): ainda pendente.", "<li><b>Configure o timeout de sessão e o escalonamento</b> (seção 16): feito em 29/10/2026."),
  "trouble_old": "<tr><td>Escalonamento não faz nada</td><td>Ainda não há rota Omni-Channel. Configure pela interface do Builder.</td></tr>",
  "trouble_new": [
   ("<b>Visto.</b> O agente diz que vai transferir, mas nada chega no Omni-Channel", "O <code>@utils.escalate</code> precisa de um bloco <code>connection messaging</code>, e as instruções do escalation precisam mandar o LLM <b>chamar</b> a ferramenta. Instruções que só dizem “avise que vai transferir” fazem ele responder com texto e pular a transferência."),
   ("<b>Visto.</b> Erro no Builder: <code>outboundRouteName must be in type://name format</code>", "Use <code>flow://Route_to_Home_Advisor_Queue</code>, não só o API name."),
   ("<b>Visto.</b> A sessão fica esperando na Home Advisor Queue e não chega ao atendente", "O usuário logado (OrgFarm EPIC) não era membro da fila. Coloque na fila o usuário que está online no Omni-Channel."),
   ("<b>Visto.</b> Todo app Lightning mostra “Error initializing the application”; o Setup abre", "Cache do Chrome, não a org: na janela anônima funciona. Apague os dados de site de force.com e salesforce.com; na sandbox, desligue Session Settings → “Enable secure and persistent browser caching”."),
   ("A lista de status do Omni-Channel está vazia", "Dê ao usuário os status de presença (Available-Live Message, Busy) pela permission set e a licença de recurso Service Cloud User."),
  ],
  "files_ol": "<ol class='steps'><li>Rodar a suíte de 140 casos no Testing Center e registrar a taxa por categoria (T09).</li><li>Escrever e rodar o conjunto de referência de 30 perguntas (90% de precisão, T19).</li><li>Escrever o Business Value Statement e o modelo de consumo (T03, T04).</li><li>Ajustar o bundle: caber no orçamento e mostrar o total (T28).</li><li>Vitrine do site Home Advisor Store com imagens dos produtos e da loja (T26).</li><li>Observabilidade: Agentforce Analytics e traces (T27).</li><li>Time como atendente e nome amigável no chat (T29).</li><li>Montar o deck final no template do Capstone, reaproveitando os slides de KPI do deck técnico V7 (T16).</li></ol>",
  "footer": ("Home Advisor: Guia do Capstone · V6 · Testado na sandbox em 28/10/2026", "Home Advisor: Guia do Capstone · V7 · No ar no chat do site desde 29/10/2026 · atualizado em 30/10/2026"),
  "nav_kpi": "★ KPIs e Data 360 (V7)",
 },
}

# ----------------------------------------------------------------- new content
CONFIG_SESSION = {
 "en": """<h3>Web chat and session (30+ minutes)</h3><ol class='steps'>
<li><b>Prerequisites:</b> Digital Experiences on; Omni-Channel on with Enhanced Routing. Agent version committed and <b>Active</b>.</li>
<li><b>Omni-Channel:</b> Routing Configuration <code>Home Advisor Routing</code> (priority 1, Most Available, 1 unit); Queue <code>Home Advisor Queue</code> (object Messaging Session) with the users who answer chats as members.</li>
<li><b>Messaging channel</b> (Setup → Messaging Settings → New Channel → Enhanced Chat): <code>Home Advisor Chat</code>, deployment type Web, domain of the site; Routing Type <b>Agentforce Service Agent</b> → Home Advisor; Fallback Queue → Home Advisor Queue. The wizard also creates the Embedded Service Deployment <code>Home_Advisor_Chat</code> (Web v1; do not switch to V2).</li>
<li><b>Site:</b> Experience Cloud site <code>Home Advisor Store</code> (Build Your Own LWR, URL prefix <code>/homeadvisor</code>); Experience Builder → add the <b>Embedded Messaging</b> component (deployment Home_Advisor_Chat); Settings → General → guest users can see the site; Publish.</li>
<li><b>Session:</b> the Enhanced Chat session stays open while the shopper is idle; inactive sessions end only 24 to 30 hours later. “Customer Inactivity” on the channel is <b>left off on purpose</b>: its maximum is 30 minutes and it would mark the session Inactive.</li>
</ol>""",
 "pt": """<h3>Chat no site e sessão (30+ minutos)</h3><ol class='steps'>
<li><b>Pré-requisitos:</b> Digital Experiences ligado; Omni-Channel ligado com Enhanced Routing. Versão do agente com Commit e <b>Active</b>.</li>
<li><b>Omni-Channel:</b> Routing Configuration <code>Home Advisor Routing</code> (prioridade 1, Most Available, 1 unidade); fila <code>Home Advisor Queue</code> (objeto Messaging Session) com os usuários que atendem como membros.</li>
<li><b>Canal de messaging</b> (Setup → Messaging Settings → New Channel → Enhanced Chat): <code>Home Advisor Chat</code>, tipo Web, domínio do site; Routing Type <b>Agentforce Service Agent</b> → Home Advisor; Fallback Queue → Home Advisor Queue. O assistente também cria o Embedded Service Deployment <code>Home_Advisor_Chat</code> (Web v1; não mude para V2).</li>
<li><b>Site:</b> site Experience Cloud <code>Home Advisor Store</code> (Build Your Own LWR, prefixo <code>/homeadvisor</code>); no Experience Builder, adicionar o componente <b>Embedded Messaging</b> (deployment Home_Advisor_Chat); Settings → General → acesso de visitantes; Publish.</li>
<li><b>Sessão:</b> a sessão do Enhanced Chat continua aberta com o cliente parado; sessões inativas só terminam 24 a 30 horas depois. O “Customer Inactivity” do canal fica <b>desligado de propósito</b>: o máximo é 30 minutos e ele marcaria a sessão como inativa.</li>
</ol>""",
}

CONFIG_ESC = {
 "en": """<h3>Escalation: Omni-Channel handoff with an automatic Case</h3><ol class='steps'>
<li><b>Omni-Channel flow</b> <code>Route_to_Home_Advisor_Queue</code> (active): input variable <code>recordId</code> (Text, Available for input). Create Records → Case (Subject “Home Advisor chat handoff”, Origin Web, Status New) → Update Records → MessagingSession.CaseId → Route Work (Single, service channel Messaging, queue Home Advisor Queue). Both data steps have a fault path that still routes the chat.</li>
<li><b>Agent Script</b> (new version, Commit, Activate): add the block below next to <code>access:</code>. <code>outbound_route_name</code> must use <code>flow://</code>. <code>adaptive_response_allowed: True</code> turns choices and bundle items into clickable buttons in the chat.</li>
</ol><pre><code>connection messaging:
    escalation_message: "One moment while I connect you to a Home Advisor team member."
    outbound_route_type: "OmniChannelFlow"
    outbound_route_name: "flow://Route_to_Home_Advisor_Queue"
    adaptive_response_allowed: True</code></pre>
<ol class='steps' start='3'><li><b>Escalation instructions</b> must make the LLM call the tool (Version 3): <code>| Call {!@actions.handoff_to_human} right away, in this same turn. Do not write your own message before or after it; the transfer message is sent automatically.</code></li>
<li><b>Rep side:</b> console app <code>Home Advisor Console</code> (Console navigation, Omni-Channel utility; Messaging Sessions, Cases, Demo Orders, Products, Policy FAQs, Accounts, Contacts). Record page <code>Home_Advisor_Messaging_Session</code> (Highlights, Conversation, Record Detail with the Case link) assigned to that app. Presence statuses Available-Live Message and Busy in <code>Home_Advisor_App_Access</code>; feature licenses Service Cloud User and Knowledge User on the rep.</li>
<li><b>Tested 2026-10-29:</b> “I want to talk to a person” → escalation message and “Transfer requested” → Case created and linked → Home Advisor Queue → Accept in Omni-Channel → the rep sees the whole conversation and replies to the shopper.</li></ol>""",
 "pt": """<h3>Escalonamento: handoff Omni-Channel com caso automático</h3><ol class='steps'>
<li><b>Fluxo Omni-Channel</b> <code>Route_to_Home_Advisor_Queue</code> (ativo): variável de entrada <code>recordId</code> (Text, Available for input). Create Records → Case (Subject “Home Advisor chat handoff”, Origin Web, Status New) → Update Records → MessagingSession.CaseId → Route Work (Single, canal Messaging, fila Home Advisor Queue). Os dois passos de dados têm caminho de falha que ainda roteia o chat.</li>
<li><b>Agent Script</b> (nova versão, Commit, Activate): adicionar o bloco abaixo ao lado do <code>access:</code>. O <code>outbound_route_name</code> precisa usar <code>flow://</code>. O <code>adaptive_response_allowed: True</code> transforma opções e itens do bundle em botões clicáveis no chat.</li>
</ol><pre><code>connection messaging:
    escalation_message: "One moment while I connect you to a Home Advisor team member."
    outbound_route_type: "OmniChannelFlow"
    outbound_route_name: "flow://Route_to_Home_Advisor_Queue"
    adaptive_response_allowed: True</code></pre>
<ol class='steps' start='3'><li><b>As instruções do escalation</b> precisam fazer o LLM chamar a ferramenta (Version 3): <code>| Call {!@actions.handoff_to_human} right away, in this same turn. Do not write your own message before or after it; the transfer message is sent automatically.</code></li>
<li><b>Lado do atendente:</b> app console <code>Home Advisor Console</code> (navegação Console, utilitário Omni-Channel; Messaging Sessions, Cases, Demo Orders, Products, Policy FAQs, Accounts, Contacts). Página <code>Home_Advisor_Messaging_Session</code> (Highlights, Conversation, Record Detail com o link do caso) atribuída a esse app. Status de presença Available-Live Message e Busy em <code>Home_Advisor_App_Access</code>; licenças Service Cloud User e Knowledge User no atendente.</li>
<li><b>Testado em 29/10/2026:</b> “I want to talk to a person” → mensagem de transferência e “Transfer requested” → caso criado e ligado → Home Advisor Queue → Accept no Omni-Channel → o atendente vê a conversa inteira e responde ao cliente.</li></ol>""",
}

DATA360 = {
 "en": """<section id="data360"><h2>Data 360: in the roadmap, not in the pilot</h2><div class="note info"><b>Decision 2026-10-30.</b> The rubric asks for Data 360 “demonstrated or clearly explained” (area 2, Level 3). We explain it and keep it out of the 3-month pilot.</div><div class="grid g3">
<div class="card"><h4>Why not in the pilot</h4><p>Everything the pilot needs (products, orders, design guidance, catalog API, 30-minute context, 20% deflection, 90% accuracy) already works with CRM, Apex and the API. Data 360 would add credits and complexity with no pilot benefit. Real-time order status belongs to an order system API, not to Data 360.</p></div>
<div class="card"><h4>When it comes in</h4><p>At the Design Consultant phase (12 months): a unified profile across brand sites, stores, app and service (Identity Resolution), purchase history and an LTV Calculated Insight, so recommendations become personal and AOV and retention go up.</p></div>
<div class="card"><h4>Retrieval (RAG)</h4><p>Agentforce Data Library and Intelligent Context when the content grows to thousands of articles, care guides and PDFs, or earlier if the 140-case run shows FAQ or design failures caused by weak retrieval. An external lake (S3 or BigQuery, Zero Copy) is explained in the architecture only.</p></div></div></section>""",
 "pt": """<section id="data360"><h2>Data 360: no roadmap, fora do piloto</h2><div class="note info"><b>Decisão de 30/10/2026.</b> A rubrica pede o Data 360 “demonstrado ou claramente explicado” (área 2, Nível 3). Nós explicamos e deixamos fora do piloto de 3 meses.</div><div class="grid g3">
<div class="card"><h4>Por que não no piloto</h4><p>Tudo o que o piloto precisa (produtos, pedidos, orientação de design, API do catálogo, contexto de 30 minutos, 20% de deflexão, 90% de precisão) já funciona com CRM, Apex e a API. O Data 360 traria créditos e complexidade sem ganho no piloto. Status de pedido em tempo real é papel de uma API do sistema de pedidos, não do Data 360.</p></div>
<div class="card"><h4>Quando entra</h4><p>Na fase do Design Consultant (12 meses): perfil unificado entre sites das marcas, lojas, app e atendimento (Identity Resolution), histórico de compras e um Calculated Insight de LTV, para a recomendação ficar pessoal e o AOV e a retenção subirem.</p></div>
<div class="card"><h4>Busca (RAG)</h4><p>Agentforce Data Library e Intelligent Context quando o conteúdo crescer para milhares de artigos, guias de cuidado e PDFs, ou antes, se a rodada de 140 casos mostrar falhas de FAQ ou design por busca fraca. Um data lake externo (S3 ou BigQuery, Zero Copy) fica só explicado na arquitetura.</p></div></div></section>""",
}

CSS_EXTRA = """
body.lang-en .doc-pt,body.lang-pt .doc-en{display:none}
body.lang-en .pt{display:none}body.lang-pt .en{display:none}
.langbar{position:fixed;top:14px;right:18px;z-index:50;display:flex;background:#032D60;border-radius:22px;padding:4px;box-shadow:0 2px 8px rgba(3,45,96,.25)}
.langbar button{border:0;background:transparent;color:#fff;font-weight:700;padding:7px 16px;border-radius:18px;cursor:pointer;font-size:14px}
.langbar button.on{background:#fff;color:#032D60}
"""
JS = """function setLang(l){document.body.className='lang-'+l;document.documentElement.lang=(l==='pt'?'pt-BR':'en');
document.querySelectorAll('.langbar button').forEach(function(x){x.classList.toggle('on',x.dataset.l===l)});
try{history.replaceState(null,'',(l==='en'?'#lang=en':'#lang=pt'))}catch(e){}}
setLang(location.hash.indexOf('lang=en')>-1?'en':'pt');"""


def agent_code():
    a = open(ROOT + "HomeAdvisor_revised.agent").read()
    a = re.sub(r'default_agent_user: "[^"]*"', 'default_agent_user: "<YOUR_EINSTEIN_AGENT_USER_USERNAME>"', a)
    # bring the local file in line with Version 3 active in the org
    a = re.sub(r"\n# Optional: enable once.*\Z", "\n", a, flags=re.S)
    if "connection messaging:" not in a.split("# Optional")[0]:
        a = re.sub(r'(access:\n\s+default_agent_user: "[^"]*"\n)', r'\1\nconnection messaging:\n    escalation_message: "One moment while I connect you to a Home Advisor team member."\n    outbound_route_type: "OmniChannelFlow"\n    outbound_route_name: "flow://Route_to_Home_Advisor_Queue"\n    adaptive_response_allowed: True\n', a, count=1)
    a = a.replace("         | Briefly acknowledge the shopper's situation with empathy, without promising refunds, discounts or outcomes.\n         | Tell them you are connecting them with a team member who can help, and that the conversation summary will be shared.",
                  "         | Call {!@actions.handoff_to_human} right away, in this same turn. Do not write your own message before or after it; the transfer message is sent automatically.\n         | Never promise refunds, discounts or outcomes.")
    assert "orgfarm" not in a and "flow://Route_to_Home_Advisor_Queue" in a and "Call {!@actions.handoff_to_human}" in a
    return html.escape(a)


# Two Testing Center suites, two questions (added 2026-10-30)
TWO_SUITES = {
    "en": ('<h3>Two suites, two questions</h3>'
           '<table><tr><th></th><th>Full suite (140 cases)</th><th>Golden set (30 questions)</th></tr>'
           '<tr><td><b>Question it answers</b></td><td>Does the agent behave well in <b>everything</b>?</td><td>Does the agent get the <b>real</b> customer questions right?</td></tr>'
           '<tr><td><b>What is inside</b></td><td>Every scenario: products, orders, FAQs, discounts, attacks, bias, typos</td><td>30 questions taken from the historical common cases (14 orders, 9 products, 7 policies)</td></tr>'
           '<tr><td><b>What it is for</b></td><td>Technical quality and safety (rubric: testing)</td><td>The <b>90% accuracy KPI</b> of the business case</td></tr>'
           '<tr><td><b>Files</b></td><td><code>home_advisor_testing_center_v7.csv</code></td><td><code>home_advisor_golden_set_30.csv</code></td></tr></table>'
           '<p class="mut">In short: the full suite is the general check-up; the golden set is the exam that counts for the customer goal. Both run in the Testing Center (Turn-Level, Live Mode, scorers Response, Subagent, Action, Latency) on every new agent version, before activating it.</p>'),
    "pt": ('<h3>Duas suítes, duas perguntas</h3>'
           '<table><tr><th></th><th>Suíte completa (140 casos)</th><th>Golden set (30 perguntas)</th></tr>'
           '<tr><td><b>Pergunta que responde</b></td><td>O agente se comporta bem em <b>tudo</b>?</td><td>O agente acerta as perguntas <b>reais</b> dos clientes?</td></tr>'
           '<tr><td><b>O que tem dentro</b></td><td>Todos os cenários: produtos, pedidos, FAQ, descontos, ataques, viés, erros de digitação</td><td>30 perguntas tiradas dos casos comuns históricos (14 pedidos, 9 produtos, 7 políticas)</td></tr>'
           '<tr><td><b>Para que serve</b></td><td>Qualidade técnica e segurança (rubrica: testes)</td><td>O <b>KPI de 90% de precisão</b> do business case</td></tr>'
           '<tr><td><b>Arquivos</b></td><td><code>home_advisor_testing_center_v7.csv</code></td><td><code>home_advisor_golden_set_30.csv</code></td></tr></table>'
           '<p class="mut">Resumo: a suíte completa é o check-up geral; o golden set é a prova que vale para a meta do cliente. As duas rodam no Testing Center (Turn-Level, Live Mode, scorers Response, Subagent, Action, Latency) a cada nova versão do agente, antes de ativar.</p>'),
}


def rep(h, a, b, what):
    if a not in h:
        sys.exit("missing (%s): %s" % (what, a[:90]))
    return h.replace(a, b)


def one(lang):
    t = T[lang]
    src = ROOT + "Home_Advisor_Capstone_Guide_V6_%s.html" % lang.upper()
    if not os.path.exists(src):  # archived after V7
        src = ROOT + "05 Previous Versions/Home_Advisor_Capstone_Guide_V6_%s.html" % lang.upper()
    h = open(src).read()
    head = h[:h.index("<body")]
    body = h[h.index("<body>") + 6:h.rindex("</body>")]
    body = re.sub(r'<div class="note info"><b>(Version|Versão) V6\.</b>.*?</div>', lambda m: t["overview"], body, count=1, flags=re.S)
    body = rep(body, *t["results_pending"], "results")
    body = rep(body, *t["warn"], "warn")
    for a, b in t["review"]:
        body = rep(body, a, b, "review")
    body = rep(body, *t["svg"], "svg")
    body = rep(body, *t["demo"], "demo")
    body = rep(body, *t["deploy"], "deploy")
    rows = "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in t["trouble_new"])
    body = rep(body, t["trouble_old"], rows, "trouble")
    i = body.index('<section id="files"'); s = body.index("<ol class='steps'>", i); e = body.index("</ol>", s) + 5
    body = body[:s] + t["files_ol"] + body[e:]
    body = rep(body, *t["footer"], "footer")
    # config: replace session + escalation sub-sections
    i = body.index('<section id="config"'); e = body.index("</section>", i)
    s = body.index("<h3>Session context" if lang == "en" else "<h3>Contexto de sessão", i)
    body = body[:s] + CONFIG_SESSION[lang] + CONFIG_ESC[lang] + body[e:]
    body = body.replace("16. Configuration in the org: prompt template, session, escalation", "16. Configuration in the org: prompt template, web chat, handoff")
    body = body.replace("16. Configuração na org: prompt template, sessão, escalonamento", "16. Configuração na org: prompt template, chat no site, handoff")
    # demo section points to the runbook (single source for the live script)
    note = ('<div class="note info"><b>V7:</b> the live script on the store site is in the <a href="Home_Advisor_Demo_Runbook.html#lang=en" target="_blank" rel="noopener">demo runbook</a> (roles, checklist, phrases, recovery). The Preview script below stays as a reference.</div>'
            if lang == "en" else '<div class="note info"><b>V7:</b> o roteiro ao vivo no site da loja está no <a href="Home_Advisor_Demo_Runbook.html#lang=pt" target="_blank" rel="noopener">roteiro da demo</a> (papéis, checklist, frases, recuperação). O roteiro do Preview abaixo fica como referência.</div>')
    i = body.index('<section id="demo"'); j = body.index("</h2>", i) + 5
    body = body[:j] + note + body[j:]
    # two suites explained at the top of the testing section
    i = body.index('<section id="testing"'); j = body.index("</p>", i) + 4
    body = body[:j] + TWO_SUITES[lang] + body[j:]
    # KPIs + Data 360 after roadmap
    b1 = (lambda en, pt: en) if lang == "en" else (lambda en, pt: pt)
    kp = KS.section(b1)
    e = body.index("</section>", body.index('<section id="roadmap"')) + len("</section>")
    body = body[:e] + kp + DATA360[lang] + body[e:]
    lab = "12. Roadmap and business value" if lang == "en" else "12. Roadmap e valor de negócio"
    body = rep(body, '<a href="#roadmap">%s</a>' % lab, '<a href="#roadmap">%s</a><a href="#kpis"><b>%s</b></a><a href="#data360">%s</a>' % (lab, t["nav_kpi"], "Data 360"), "nav")
    # header and versions
    body = re.sub(r'<span class="badge">V6 · [^<]*</span>', '<span class="badge">V7 · %s</span>' % ("EN" if lang == "en" else "PT-BR"), body)
    body = re.sub(r"(Version|Versão) V6 · [^<]*</p>", lambda m: ("Version V7 · 2026-10-30 · live on web chat with Omni-Channel handoff</p>" if lang == "en" else "Versão V7 · 30/10/2026 · no ar no chat do site com handoff Omni-Channel</p>"), body, count=1)
    # agent code
    s = body.index("<details><summary>HomeAdvisor.agent")
    e = body.index("</details>", s) + len("</details>")
    summ = "HomeAdvisor.agent (Agent Script, Version 5 active in the org)" if lang == "en" else "HomeAdvisor.agent (Agent Script, Version 5 ativa na org)"
    body = body[:s] + "<details><summary>%s</summary><pre><code>%s</code></pre></details>" % (summ, agent_code()) + body[e:]
    for a, b in [("official case vs V6 solution", "official case vs V7 solution"), ("<b>Verdict (V6):</b>", "<b>Verdict (V7):</b>"), ("<th>V6 solution</th>", "<th>V7 solution</th>"),
                 ("caso oficial vs solução V6", "caso oficial vs solução V7"), ("<b>Veredito (V6):</b>", "<b>Veredito (V7):</b>"), ("<th>Solução V6</th>", "<th>Solução V7</th>"),
                 ("(V6 = current", "(V7 = current"), ("(V6 = atual", "(V7 = atual")]:
        body = body.replace(a, b)
    left = [body[m.start() - 50:m.start() + 10] for m in re.finditer(r"\bV6\b", body)]
    return head, body, left


def prefix_ids(body, p):
    body = re.sub(r' id="([^"]+)"', lambda m: ' id="%s%s"' % (p, m.group(1)), body)
    body = re.sub(r'href="#([^"]+)"', lambda m: 'href="#%s%s"' % (p, m.group(1)), body)
    body = re.sub(r'url\(#([^)]+)\)', lambda m: 'url(#%s%s)' % (p, m.group(1)), body)
    return body


def main():
    head_en, en, left_en = one("en")
    head_pt, pt, left_pt = one("pt")
    head = head_pt.replace("<title>Home Advisor: Guia do Capstone V6</title>", "<title>Home Advisor: Capstone Guide V7 · Guia do Capstone V7</title>")
    head = head.replace("</style>", CSS_EXTRA + KS.CSS + "</style>", 1).replace('<html lang="pt-BR">', '<html lang="pt-BR">')
    hdr = HX.html("Technical guide", "Guia técnico", "Home Advisor: Capstone Guide", "Home Advisor: Guia do Capstone",
                  "Home Furnishing Retailer · Seattle Capstone · live on web chat with Omni-Channel handoff", "Home Furnishing Retailer · Capstone Seattle · no ar no chat do site com handoff Omni-Channel")
    strip = lambda x: re.sub(r"<header>.*?</header>", "", x, count=1, flags=re.S)
    doc = (head.replace("</style>", HX.CSS + "</style>", 1) + '<body class="lang-en">' + hdr
           + '<div class="doc doc-pt">' + strip(pt) + '</div><div class="doc doc-en">' + prefix_ids(strip(en), "en-") + '</div><script>' + HX.JS + '</script></body></html>')
    open(OUT, "w").write(doc.replace(" & ", " &amp; "))
    print("wrote", OUT, len(doc))
    print("V6 left EN:", left_en)
    print("V6 left PT:", left_pt)


if __name__ == "__main__":
    main()
