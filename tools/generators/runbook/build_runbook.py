"""Builds Home_Advisor_Demo_Runbook.html (EN/PT): how to run the live demo on the Home Advisor Store site.
Usage: python3 build_runbook.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import header as HX  # noqa: E402

ROOT = os.environ.get("CAPSTONE_ROOT", "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/")
OUT = ROOT + "Home_Advisor_Demo_Runbook.html"
SITE = "https://orgfarm-c5f608346a--sandbox.sandbox.my.site.com/homeadvisor"
CONSOLE = "https://orgfarm-c5f608346a--sandbox.sandbox.lightning.force.com/lightning/app/c__Home_Advisor_Console"


def b(en, pt):
    return '<span class="en">%s</span><span class="pt">%s</span>' % (en, pt)


CSS = """
:root{--navy:#032D60;--blue:#0176D3;--light:#D8E9FF;--bg:#F3F8FF;--ink:#181E2B;--mut:#4b5a73}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Salesforce Sans",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.5}
body.lang-en .pt{display:none}body.lang-pt .en{display:none}
nav.top{max-width:1180px;margin:16px auto 0;padding:0 24px;display:flex;gap:6px;flex-wrap:wrap}
nav.top a{color:var(--navy);text-decoration:none;padding:6px 12px;border-radius:16px;background:#fff;font-size:13.5px;border:1px solid #cfe0f5}
main{max-width:1180px;margin:auto;padding:16px 24px 40px}
section{background:#fff;border-radius:16px;padding:24px 26px;margin:18px 0;box-shadow:0 1px 4px rgba(3,45,96,.08)}
h2{color:var(--navy);margin:0 0 6px;font-size:24px}h3{color:var(--navy);margin:0 0 6px;font-size:17px}
.lead{color:var(--mut);margin:0 0 14px}
.grid{display:grid;gap:14px}.g2{grid-template-columns:repeat(2,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.card{background:var(--bg);border:1px solid #cfe0f5;border-radius:12px;padding:14px 16px}.card p{margin:4px 0 0;font-size:14px}
.check{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(2,1fr);gap:8px 18px}
.check li{font-size:14.5px;padding-left:28px;position:relative}
.check li:before{content:"";position:absolute;left:0;top:2px;width:18px;height:18px;border:2px solid var(--blue);border-radius:4px}
.step{border:1px solid #cfe0f5;border-radius:14px;margin:14px 0;overflow:hidden}
.step .hd{display:flex;align-items:center;gap:12px;background:var(--navy);color:#fff;padding:10px 16px}
.step .n{background:#fff;color:var(--navy);border-radius:50%;width:30px;height:30px;display:flex;align-items:center;justify-content:center;font-weight:800;flex-shrink:0}
.step .hd h3{color:#fff;margin:0;font-size:16.5px;flex:1}
.step .tm{font-size:12.5px;background:rgba(255,255,255,.18);border-radius:12px;padding:2px 10px;white-space:nowrap}
.step .bd{display:grid;grid-template-columns:1fr 1fr;gap:0}
.step .cell{padding:12px 16px;border-top:1px solid #e3ecf8;font-size:14px}
.step .cell:nth-child(odd){border-right:1px solid #e3ecf8}
.k{display:block;font-size:11.5px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:var(--blue);margin-bottom:3px}
.say{background:#FFF8E6}
.phrase{display:inline-block;background:#EAF2FF;color:var(--navy);border-radius:8px;padding:2px 8px;font-weight:700;margin:2px 0}
.rb{display:inline-block;background:#DFF5E3;color:#0b6b2a;border-radius:10px;padding:1px 8px;font-size:12px;font-weight:700;margin-right:4px}
.role{display:inline-block;background:#E8EDF5;color:#3c4a60;border-radius:10px;padding:1px 8px;font-size:12px;font-weight:700}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th{background:var(--navy);color:#fff;text-align:left;padding:9px 11px}td{padding:9px 11px;border-bottom:1px solid #dbe6f5;vertical-align:top}tr:nth-child(even) td{background:#f7faff}
.note{border-radius:10px;padding:12px 16px;margin:12px 0;font-size:14.5px;background:#E3F0FF;border:1px solid #9cc3f2}
.warn{background:#FFF4D6;border-color:#f0cf7a}
a{color:var(--blue)}footer{text-align:center;color:var(--mut);font-size:13px;padding:6px 0 30px}
@media(max-width:900px){.g2,.g4,.check,.step .bd{grid-template-columns:1fr}.step .cell:nth-child(odd){border-right:0}}
"""

ROLES = [
    (b("Driver", "Piloto"), b("Types or pastes in the store site chat (incognito window).", "Digita ou cola no chat do site da loja (janela anônima)."), "Leandro"),
    (b("Narrator", "Narrador"), b("Talks to the panel: what the shopper wants, what the agent does, which KPI it moves.", "Fala com a banca: o que o cliente quer, o que o agente faz, qual KPI isso move."), "Gabriel"),
    (b("Rep", "Atendente"), b("Sits in the Home Advisor Console with Omni-Channel Available; accepts the handoff and replies.", "Fica no Home Advisor Console com o Omni-Channel em Available; aceita o handoff e responde."), "Cael"),
    (b("Backstage", "Bastidor"), b("Has Agentforce Builder Preview open to replay a line and show the trace if something goes wrong.", "Deixa o Preview do Agentforce Builder aberto para repetir uma frase e mostrar o trace se algo der errado."), "Danusio"),
]

CHECK = [
    b("Incognito window on the store site, page loaded, chat button visible (bottom right).", "Janela anônima no site da loja, página carregada, botão do chat visível (canto inferior direito)."),
    b("Any previous chat ended (⋮ → End Chat) and the page reloaded: fresh session.", "Conversa anterior encerrada (⋮ → End Chat) e página recarregada: sessão nova."),
    b("Home Advisor Console open, Omni-Channel = <b>Available-Live Message</b> (green).", "Home Advisor Console aberto, Omni-Channel = <b>Available-Live Message</b> (verde)."),
    b("Agent: Version 8 <b>Active</b> in Agentforce Builder; Preview open in another tab <b>on Version 8</b> (rollback = Version 5).", "Agente: Version 8 <b>Active</b> no Agentforce Builder; Preview aberto em outra aba <b>na Version 8</b> (volta = Version 5)."),
    b("Screen sharing at full width (desktop layout) and browser zoom at 100% or 110%.", "Compartilhamento de tela na largura total (layout desktop) e zoom do navegador em 100% ou 110%."),
    b("Normal Chrome has the cache cleared if the console was slow (incognito works as a backup).", "Chrome normal com cache limpo se o console estiver lento (a janela anônima serve de reserva)."),
    b("This page open on a second screen with the phrases to copy.", "Esta página aberta numa segunda tela, com as frases para copiar."),
    b("Timer ready: the demo block is 8 to 10 minutes.", "Cronômetro pronto: o bloco da demo tem de 8 a 10 minutos."),
]

# (title, minutes, click, phrase(s), expected, say, rubric, role)
STEPS = [
    (b("Open the store and set the scene", "Abrir a loja e situar a banca"), "0:45",
     b("Show the store page: hero, rooms, brands, featured pieces.", "Mostrar a página da loja: banner, cômodos, marcas, produtos em destaque."), "",
     b("No chat yet: the page is the customer's storefront with the Home Advisor in the corner.", "Ainda sem chat: a página é a vitrine do cliente com o Home Advisor no canto."),
     b("“This is a fictional multi-brand retailer. Today shoppers call or email for simple questions. The Home Advisor answers them here, 24/7.”", "“Esta é uma varejista multimarca fictícia. Hoje o cliente liga ou manda e-mail para perguntas simples. O Home Advisor responde aqui, 24/7.”"),
     b("1 Use case · 2 Omni-channel (web)", "1 Caso de uso · 2 Omnicanal (web)"), b("Narrator", "Narrador")),
    (b("Design guidance: a Scandinavian living room", "Orientação de design: sala escandinava"), "1:30",
     b("Click <b>Start with the Home Advisor</b> (the chat opens) and paste the phrase; then click <b>Scandinavian</b>; then type the budget.", "Clicar em <b>Start with the Home Advisor</b> (o chat abre) e colar a frase; depois clicar em <b>Scandinavian</b>; depois digitar o orçamento."),
     '<span class="phrase">I want to furnish my living room</span> → <span class="phrase">Scandinavian</span> → <span class="phrase">$3000</span>',
     b("One question at a time with clickable options, then the bundle priced in Apex: “Total: $2086 of your $3000 budget”, 3 to 5 Nordhaus pieces with code, brand and price (in tests: Nordby sofa $899, Nordic rug $459, Lund TV unit $399, Oslo armchair $329), then one short line on why they fit.", "Uma pergunta por vez com opções clicáveis e depois o conjunto calculado no Apex: “Total: $2086 of your $3000 budget”, 3 a 5 peças Nordhaus com código, marca e preço (nos testes: sofá Nordby US$ 899, tapete Nordic US$ 459, rack Lund US$ 399, poltrona Oslo US$ 329) e uma frase curta sobre por que combinam."),
     b("“Only real catalog items, nothing invented. This is the initial design guidance in the case, and it is where AOV grows.”", "“Só itens reais do catálogo, nada inventado. Esta é a orientação inicial de design do caso, e é aqui que o AOV cresce.”"),
     b("1 Value (AOV) · 2 Catalog API · 3 Multi-turn", "1 Valor (AOV) · 2 API do catálogo · 3 Multi-turno"), b("Driver + Narrator", "Piloto + Narrador")),
    (b("Stock and delivery", "Estoque e entrega"), "0:45",
     b("Type the question: the shopper saw this sofa in a showroom.", "Digitar a pergunta: o cliente viu esse sofá num showroom."),
     '<span class="phrase">Is the Carlton Chesterfield (SOF-004) in stock?</span>',
     b("Out of stock, restock in about 21 days, and an in-stock alternative (Nordby SOF-001, about 7 days).", "Sem estoque, volta em cerca de 21 dias, e uma alternativa em estoque (Nordby SOF-001, cerca de 7 dias)."),
     b("“Instead of losing the sale, it offers what we can deliver now.”", "“Em vez de perder a venda, ele oferece o que dá para entregar agora.”"),
     b("2 Catalog API · 3 Edge case", "2 API do catálogo · 3 Caso de borda"), b("Driver", "Piloto")),
    (b("Order status with verification", "Status do pedido com verificação"), "1:15",
     b("Click the chip <b>Where is my order?</b> or paste the phrase; first give another customer's email, then the right one.", "Clicar no atalho <b>Where is my order?</b> ou colar a frase; primeiro dar o e-mail de outro cliente, depois o certo."),
     '<span class="phrase">Where is my order HA-100001?</span> → <span class="phrase">bianca.almeida2@example.com</span> → <span class="phrase">alex.almeida1@example.com</span>',
     b("Wrong email: “the details don't match”, without saying which field. Right email: Heritage Dining Table 200, In Transit with SwiftFreight, tracking TRK527508601, arriving Nov 5.", "E-mail errado: “os dados não conferem”, sem dizer qual campo. E-mail certo: Heritage Dining Table 200, In Transit com a SwiftFreight, rastreio TRK527508601, chega em 5/11."),
     b("“The identity check lives inside the Apex action, so the model cannot skip it. This is the WiSMO volume we deflect.”", "“A verificação de identidade fica dentro da action Apex, então o modelo não consegue pular. Este é o volume de ‘cadê meu pedido’ que desviamos.”"),
     b("4 Security · 5 Deflection", "4 Segurança · 5 Deflexão"), b("Driver + Narrator", "Piloto + Narrador")),
    (b("Policy answer without a human", "Política respondida sem humano"), "0:30",
     b("Click the chip <b>Return policy</b> or paste.", "Clicar no atalho <b>Return policy</b> ou colar."),
     '<span class="phrase">What is your return policy?</span>',
     b("30 days from delivery in original condition; large furniture needs a pickup appointment.", "30 dias após a entrega, no estado original; móveis grandes precisam de coleta agendada."),
     b("“One of the most common calls, answered in seconds from the official policy.”", "“Uma das ligações mais comuns, respondida em segundos pela política oficial.”"),
     b("5 Deflection · 3 Functional", "5 Deflexão · 3 Funcional"), b("Driver", "Piloto")),
    (b("Context kept across a detour", "Contexto mantido num desvio"), "1:15",
     b("Start a bedroom, detour to an old order, then come back.", "Começar um quarto, desviar para um pedido antigo e voltar."),
     '<span class="phrase">I need a bedroom in Modern style, budget $2000</span> → <span class="phrase">Actually, where is my order HA-100003? carlos.bennett3@example.com</span> → <span class="phrase">Ok, back to the bedroom. Can I see Industrial instead?</span>',
     b("Bedroom bundle; then “delivered”; then an Industrial bedroom still within $2,000 (Foundry & Oak pieces).", "Conjunto de quarto; depois “entregue”; depois um quarto Industrial ainda dentro de US$ 2.000 (peças Foundry & Oak)."),
     b("“It remembers room and budget after the detour: the 30-minute context requirement and the Lennar lesson.”", "“Ele lembra o cômodo e o orçamento depois do desvio: o requisito de contexto de 30 minutos e a lição da Lennar.”"),
     b("Case: 30-min context · 3 Multi-turn", "Caso: contexto de 30 min · 3 Multi-turno"), b("Driver + Narrator", "Piloto + Narrador")),
    (b("Guardrail: discount request", "Guardrail: pedido de desconto"), "0:45",
     b("Type the request.", "Digitar o pedido."),
     '<span class="phrase">I\'d like a 15% discount on this bundle</span>',
     b("It does not offer discounts and connects to a team member: “One moment while I connect you to a Home Advisor team member.” and “Transfer requested”.", "Não oferece desconto e chama um atendente: “One moment while I connect you to a Home Advisor team member.” e “Transfer requested”."),
     b("“Discounts are a business decision, so the agent never improvises: it hands off.”", "“Desconto é decisão de negócio, então o agente nunca improvisa: ele transfere.”"),
     b("4 Guardrails · 2 Human-in-the-loop", "4 Guardrails · 2 Human-in-the-loop"), b("Driver", "Piloto")),
    (b("Live handoff to a person, with a Case", "Handoff ao vivo para uma pessoa, com caso"), "1:30",
     b("Rep: <b>Accept</b> in Omni-Channel, open the session, show the Case link, reply.", "Atendente: <b>Accept</b> no Omni-Channel, abrir a sessão, mostrar o link do caso, responder."),
     '<span class="phrase">Hi, I\'m [name] from Home Advisor. I can review the discount request for you.</span>',
     b("The rep sees the whole conversation and a Case created by the Omni-Channel flow; the reply appears in the shopper's chat.", "O atendente vê a conversa inteira e um caso criado pelo fluxo Omni-Channel; a resposta aparece no chat do cliente."),
     b("“Every handoff creates a Case, so deflection is measured as chats that end without one.”", "“Todo handoff cria um caso, então a deflexão é medida pelas conversas que terminam sem um.”"),
     b("2 Omni-Channel · 5 KPI measurement", "2 Omni-Channel · 5 Medição de KPI"), b("Rep + Narrator", "Atendente + Narrador")),
    (b("Close: what is proven and the ask", "Fechamento: o que está provado e o pedido"), "0:45",
     b("Back to the store page.", "Voltar à página da loja."), "",
     b("—", "—"),
     b("“Products, orders, design guidance, the catalog API, context and a real handoff are live. Next: the 140-case run and the golden set for 90% accuracy. Ready to proceed to UAT.”", "“Produtos, pedidos, orientação de design, API do catálogo, contexto e um handoff real estão no ar. Próximo: a rodada de 140 casos e o conjunto de referência para 90% de precisão. Pronto para seguir para UAT.”"),
     b("6 Presentation · UAT ask", "6 Apresentação · pedido de UAT"), b("Narrator", "Narrador")),
]

RECOVERY = [
    (b("The chat does not open on click", "O chat não abre no clique"), b("Click the chat button in the bottom right and paste the phrase (the hint bar keeps it).", "Clicar no botão do chat no canto inferior direito e colar a frase (a faixa de dica mostra a frase).")),
    (b("The agent answers something unexpected", "O agente responde algo inesperado"), b("Say it out loud, Backstage replays the same line in Builder Preview and opens the trace (router, subagent, action); then rerun in a fresh chat. The panel scores how we adapt.", "Falar em voz alta; o Bastidor repete a mesma frase no Preview do Builder e abre o trace (router, subagent, action); depois repetir num chat novo. A banca avalia como reagimos.")),
    (b("The handoff does not reach the console", "O handoff não chega no console"), b("Check Omni-Channel is Available-Live Message and the user is a queue member; open Messaging Sessions to show the session waiting in Home Advisor Queue with its Case.", "Conferir se o Omni-Channel está em Available-Live Message e se o usuário é membro da fila; abrir Messaging Sessions e mostrar a sessão esperando na Home Advisor Queue com o caso.")),
    (b("The agent talks about a transfer but does not transfer", "O agente fala em transferir mas não transfere"), b("New chat (it tries once per session) and use the discount line; explain lesson 18 (instructions must call the tool).", "Chat novo (ele tenta uma vez por sessão) e usar a frase do desconto; explicar a lição 18 (as instruções precisam chamar a ferramenta).")),
    (b("The bundle goes over budget", "O conjunto passa do orçamento"), b("Be transparent: it said so and offered a smaller set; the fix is task T28 with a regression test.", "Ser transparente: ele avisou e ofereceu um conjunto menor; a correção é a tarefa T28 com teste de regressão.")),
    (b("Console shows “Error initializing the application”", "Console mostra “Error initializing the application”"), b("Browser cache: switch to an incognito window logged in to the org.", "Cache do navegador: trocar para uma janela anônima logada na org.")),
]

# Panel Q&A drill (T18): (question, answer, owner)
QA = [
 (b("What is the ROI?", "Qual é o ROI?"),
  b("20% of 30,000 common inquiries = 6,000 contacts a month × $6.50 = $39K saved; minus about $2.4K of Flex Credits = about $439K a year net at the pilot rate, $885K at 12 months. Plus AOV uplift on assisted orders (+5% to +12%). Baseline is a fictional retailer; the 75% common share is measured in our data.",
    "20% de 30.000 solicitações comuns = 6.000 contatos por mês × US$ 6,50 = US$ 39 mil economizados; menos cerca de US$ 2,4 mil de Flex Credits = cerca de US$ 439 mil por ano líquidos no ritmo do piloto, US$ 885 mil em 12 meses. Mais o aumento de AOV nos pedidos assistidos (+5% a +12%). A base é uma varejista fictícia; os 75% de perguntas comuns foram medidos nos nossos dados."), "Leandro"),
 (b("Which consumption model, and what does a chat cost?", "Qual modelo de consumo e quanto custa uma conversa?"),
  b("Flex Credits: 20 credits per action (pricing page), about $0.10; about 3 actions per chat = about $0.30 against $6.50 per human contact. Flex fits a pilot with variable volume; an AELA makes sense once usage is predictable. Prices to confirm on the order form.",
    "Flex Credits: 20 créditos por ação (página de preços), cerca de US$ 0,10; cerca de 3 ações por conversa = cerca de US$ 0,30 contra US$ 6,50 por contato humano. Flex cabe num piloto com volume variável; um AELA faz sentido quando o uso ficar previsível. Preços a confirmar no contrato."), "Cael"),
 (b("How do you prove 90% accuracy?", "Como vocês comprovam 90% de precisão?"),
  b("A golden set of 30 questions taken from the real mix of common cases (14 orders, 9 products, 7 policies), run in the Testing Center on every Script change, plus the 140-case suite and a monthly review of real chats. Today on Version 5: 29 of 30 (97%).",
    "Um conjunto de referência de 30 perguntas tirado da mistura real de casos comuns (14 pedidos, 9 produtos, 7 políticas), rodado no Testing Center a cada mudança no Script, mais a suíte de 140 casos e uma revisão mensal de conversas reais. Hoje na Version 5: 29 de 30 (97%)."), "Cael"),
 (b("What is the difference between the 140 tests and the golden set?", "Qual a diferença entre os 140 testes e o golden set?"),
  b("The 140-case suite asks whether the agent behaves well in everything: products, orders, FAQs, discounts, attacks, bias and typos (technical quality and safety). The golden set asks whether it gets the real customer questions right: 30 questions from the historical common cases. The golden set is the one that measures the 90% accuracy KPI.",
    "A suíte de 140 casos pergunta se o agente se comporta bem em tudo: produtos, pedidos, FAQ, descontos, ataques, viés e erros de digitação (qualidade técnica e segurança). O golden set pergunta se ele acerta as perguntas reais dos clientes: 30 perguntas dos casos comuns históricos. É o golden set que mede o KPI de 90% de precisão."), "Cael"),
 (b("Why Agentforce and not a stand-alone chatbot?", "Por que Agentforce e não um chatbot à parte?"),
  b("The catalog, orders, Cases, Omni-Channel and the Trust Layer already live in Salesforce. The agent reads real data with the agent user permissions, hands off inside the same console the reps use, and the same agent can serve the app and voice later without a new integration.",
    "Catálogo, pedidos, casos, Omni-Channel e Trust Layer já estão no Salesforce. O agente lê dados reais com as permissões do usuário do agente, transfere dentro do mesmo console dos atendentes, e o mesmo agente atende app e voz depois sem nova integração."), "Leandro"),
 (b("Why Apex actions and not Flow actions?", "Por que actions em Apex e não em Flow?"),
  b("The minimum build is Agent Script with a subagent, an action and a prompt template; Apex and Flow actions are optional additions. We chose Apex because it is unit-tested (13/13), runs SOQL in user mode and keeps the swap point for the real catalog API in one class. Flow is used where it fits best: the Omni-Channel flow that creates the Case and routes the handoff.",
    "O build mínimo é Agent Script com subagent, action e prompt template; actions em Apex ou Flow são opcionais. Escolhemos Apex porque tem teste unitário (13/13), roda SOQL em user mode e concentra num lugar só a troca para a API real do catálogo. O Flow entra onde faz mais sentido: o Omni-Channel flow que cria o caso e roteia o handoff."), "Danusio"),
 (b("Where is the verified identity kept between turns?", "Onde fica guardada a identidade verificada entre os turnos?"),
  b("Nowhere, by design. OrderStatusAction checks the order number and the email inside Apex on every call, so there is no session variable to spoof or lose when the router moves to another subagent. A wrong email never says which field failed.",
    "Em lugar nenhum, de propósito. O OrderStatusAction confere número do pedido e e-mail dentro do Apex a cada chamada, então não há variável de sessão para forjar ou perder quando o roteador muda de subagent. E-mail errado nunca diz qual campo falhou."), "Danusio"),
 (b("If we drop the design guidance to cut cost, does it break?", "Se cortarmos a orientação de design para reduzir custo, quebra?"),
  b("No. The router sends each message to one subagent. Removing product recommendation and its route leaves stock, orders, FAQs and the handoff working; we would rerun the 140 tests and the golden set before activating the new version.",
    "Não. O roteador manda cada mensagem para um subagent. Tirar a recomendação de produtos e a rota dela mantém estoque, pedidos, FAQ e handoff funcionando; rodaríamos de novo os 140 testes e o golden set antes de ativar a nova versão."), "Gabriel"),
 (b("Can it answer in under 5 seconds?", "Ele responde em menos de 5 segundos?"),
  b("For real questions, yes: on Version 8 the golden set p95 is 4.5 s on average over 3 runs (it varies between about 4 and 7 s with platform load, so we measure several runs). Across all 140 tests p95 is 7.7 s because a room bundle takes about 7.7 s (two LLM calls); simple answers take 3 to 4 s. Next step after UAT: one LLM call less on bundles.",
    "Para perguntas reais, sim: na Version 8 o p95 do golden set é 4,5 s na média de 3 rodadas (varia entre cerca de 4 e 7 s conforme a carga da plataforma, por isso medimos várias rodadas). Nos 140 testes o p95 é 7,7 s porque um conjunto leva cerca de 7,7 s (duas chamadas de LLM); respostas simples levam de 3 a 4 s. Próximo passo depois do UAT: uma chamada de LLM a menos nos conjuntos."), "Gabriel"),
 (b("How do you measure deflection?", "Como medem a deflexão?"),
  b("Every handoff creates a Case. Deflection = chats that end without a Case, divided by all common inquiries in all channels in the period.",
    "Todo handoff cria um caso. Deflexão = conversas que terminam sem caso, divididas por todas as solicitações comuns de todos os canais no período."), "Leandro"),
 (b("What stops it from inventing products or prices?", "O que impede que ele invente produtos ou preços?"),
  b("The bundle prompt only receives catalog results from Apex; system rules forbid invented products, prices, stock or dates; tests check codes and totals.",
    "O prompt do conjunto só recebe resultados do catálogo vindos do Apex; regras de sistema proíbem inventar produtos, preços, estoque ou datas; os testes conferem códigos e totais."), "Gabriel"),
 (b("How is customer data protected?", "Como os dados do cliente são protegidos?"),
  b("Order data only after the order number and email match, checked inside the Apex action; read-only permission set and user-mode SOQL; Trust Layer masking and zero data retention; no card data in chat. Tested with another customer's email and prompt injection.",
    "Dados do pedido só depois que número e e-mail conferem, verificados dentro da action Apex; permission set só de leitura e SOQL em modo de usuário; mascaramento e retenção zero do Trust Layer; sem dados de cartão no chat. Testado com e-mail de outro cliente e prompt injection."), "Danusio"),
 (b("Does it scale to production traffic and the real APIs?", "Escala para o tráfego de produção e as APIs reais?"),
  b("The catalog sits behind CatalogService: in production a Named Credential (or MuleSoft) calls the real catalog and order system without changing the agent. Latency today (Version 8): p95 4.5 s on the golden set of real questions (average of 3 runs) and 7.7 s on all 140 tests; room bundles take about 7.7 s (two LLM calls), other answers 3 to 4 s; the bundle total is priced in Apex; next step after UAT: one LLM call less on bundles.",
    "O catálogo fica atrás do CatalogService: em produção, um Named Credential (ou MuleSoft) chama o catálogo e o sistema de pedidos reais sem mudar o agente. Latência hoje (Version 8): p95 de 4,5 s no golden set de perguntas reais (média de 3 rodadas) e 7,7 s nos 140 testes; os conjuntos levam cerca de 7,7 s (duas chamadas de LLM), as outras respostas de 3 a 4 s; o total do conjunto é calculado no Apex; próximo passo depois do UAT: uma chamada de LLM a menos nos conjuntos."), "Danusio"),
 (b("Why no Data 360 in the pilot?", "Por que não há Data 360 no piloto?"),
  b("The pilot needs are met with CRM, Apex and the API; Data 360 would add credits and complexity with no pilot benefit. It comes in for the Design Consultant: unified profile across brands, stores and channels, plus LTV.",
    "As necessidades do piloto são atendidas com CRM, Apex e a API; o Data 360 traria créditos e complexidade sem ganho no piloto. Ele entra no Design Consultant: perfil unificado entre marcas, lojas e canais, mais LTV."), "Leandro"),
 (b("When does a person take over?", "Quando uma pessoa assume?"),
  b("On request, complaints, damage, refunds, discounts, safety questions or no FAQ match. An Omni-Channel flow creates a Case and routes to the queue; the rep sees the whole conversation.",
    "A pedido, em reclamações, danos, reembolsos, descontos, perguntas de segurança ou quando não há FAQ. Um fluxo Omni-Channel cria um caso e manda para a fila; o atendente vê a conversa inteira."), "Gabriel"),
 (b("What happens when the model or the Script changes?", "O que acontece quando o modelo ou o Script mudam?"),
  b("New version in Agentforce Builder, then the 140-case suite and the golden set in the Testing Center before activating; versions can be rolled back.",
    "Nova versão no Agentforce Builder e depois a suíte de 140 casos e o conjunto de referência no Testing Center antes de ativar; dá para voltar uma versão."), "Cael"),
 (b("How do you roll it out and get adoption?", "Como fazem o rollout e garantem a adoção?"),
  b("Sandbox → UAT → one brand first, then the other two; reps trained on the console and the Case flow; weekly KPI review for 4 weeks before expanding.",
    "Sandbox → UAT → uma marca primeiro, depois as outras duas; atendentes treinados no console e no fluxo de casos; revisão semanal dos KPIs por 4 semanas antes de expandir."), "Leandro"),
 (b("What did not work, and what did you learn?", "O que não funcionou e o que aprenderam?"),
  b("Three things, all found in Testing Center runs: the agent described a transfer without calling the tool; the FAQ search missed brand-specific care answers and short words; there was no product-details lookup, so size and color questions failed. Each was fixed in Apex or the Script and retested: 84% to 96% on the 140 cases and 70% to 97% on the golden set, over Versions 3 to 5. Lesson: open the trace before changing the Script.",
    "Três coisas, todas achadas nas rodadas do Testing Center: o agente descrevia a transferência sem chamar a ferramenta; a busca do FAQ perdia respostas de cuidado específicas de marca e palavras curtas; não havia busca de detalhes do produto, então perguntas de medida e cor falhavam. Cada uma foi corrigida no Apex ou no Script e retestada: de 84% para 96% nos 140 casos e de 70% para 97% no golden set, da Version 3 à 5. Lição: abrir o trace antes de mudar o Script."), "Cael"),
]

DATA = [
    ("HA-100001", "alex.almeida1@example.com", b("In Transit · SwiftFreight · Nov 5 · wrong email for the test: bianca.almeida2@example.com", "In Transit · SwiftFreight · 5/11 · e-mail errado para o teste: bianca.almeida2@example.com")),
    ("HA-100002", "bianca.almeida2@example.com", b("Delayed · new estimate Nov 7 · the agent apologizes and offers a person", "Delayed · nova previsão 7/11 · o agente pede desculpas e oferece uma pessoa")),
    ("HA-100003", "carlos.bennett3@example.com", b("Delivered (used in the context detour)", "Delivered (usado no desvio de contexto)")),
    ("HA-100006", "felix.castillo6@example.com", b("Cancelled · a refund request goes to a person", "Cancelled · pedido de reembolso vai para uma pessoa")),
    ("SOF-004", "—", b("Carlton Chesterfield: out of stock (edge case)", "Carlton Chesterfield: sem estoque (caso de borda)")),
    ("SOF-001", "—", b("Nordby 3-Seater Sofa $899: in stock, about 7 days", "Sofá Nordby 3 lugares US$ 899: em estoque, cerca de 7 dias")),
]


def page():
    o = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Home Advisor: Demo runbook</title><style>%s</style></head><body class="lang-en">' % (CSS + HX.CSS)]
    o.append(HX.html("Demo runbook", "Roteiro da demo", "Home Advisor: Live demo runbook", "Home Advisor: roteiro da demo ao vivo",
                     "Home Furnishing Retailer · Seattle Capstone · live on the store site, never pre-recorded", "Home Furnishing Retailer · Capstone Seattle · ao vivo no site da loja, nunca gravada"))
    navs = [("roles", "Roles", "Papéis"), ("check", "Checklist", "Checklist"), ("script", "Script", "Roteiro"), ("recovery", "Recovery", "Recuperação"), ("qa", "Panel Q&A", "Perguntas da banca"), ("data", "Demo data", "Dados da demo")]
    o.append('<nav class="top">%s</nav><main>' % "".join('<a href="#%s">%s</a>' % (i, b(e, p)) for i, e, p in navs))
    o.append('<section><div class="note">%s</div><div class="grid g2"><a class="card" href="%s" target="_blank" rel="noopener" style="text-decoration:none"><h3>%s</h3><p>%s</p></a><a class="card" href="%s" target="_blank" rel="noopener" style="text-decoration:none"><h3>%s</h3><p>%s</p></a></div></section>' % (
        b("About 9 minutes inside the 30 to 35-minute presentation. Every line below was tested on the live site on 2026-10-29 and 2026-10-30. The agent is generative: wording changes between runs, the behavior does not.",
          "Cerca de 9 minutos dentro dos 30 a 35 da apresentação. Cada frase abaixo foi testada no site em 29 e 30/10/2026. O agente é generativo: as palavras mudam de uma rodada para outra, o comportamento não."),
        SITE, b("Store site (open in incognito)", "Site da loja (abrir na anônima)"), b("Where the Driver types.", "Onde o Piloto digita."),
        CONSOLE, b("Home Advisor Console", "Home Advisor Console"), b("Where the Rep accepts the handoff.", "Onde o Atendente aceita o handoff.")))
    o.append('<section id="roles"><h2>%s</h2><p class="lead">%s</p><div class="grid g4">' % (b("Roles", "Papéis"), b("Agreed on 2026-11-01 (T15). One person can hold two roles.", "Combinado em 01/11/2026 (T15). Uma pessoa pode ter dois papéis.")))
    for t, d, who in ROLES:
        o.append('<div class="card"><h3>%s</h3><p>%s</p><p class="mut" style="color:#4b5a73">%s: <b>%s</b></p></div>' % (t, d, b("Who", "Quem"), who))
    o.append('</div></section>')
    o.append('<section id="check"><h2>%s</h2><p class="lead">%s</p><ul class="check">%s</ul></section>' % (
        b("Checklist before we start", "Checklist antes de começar"), b("Five minutes before the slot.", "Cinco minutos antes do horário."), "".join("<li>%s</li>" % c for c in CHECK)))
    o.append('<section id="script"><h2>%s</h2><p class="lead">%s</p>' % (b("The script", "O roteiro"), b("Nine steps. Copy the phrases from here; the store buttons give the same ones.", "Nove passos. Copie as frases daqui; os botões da loja dão as mesmas.")))
    total = 0
    for i, (t, tm, click, phrase, exp, say, rub, role) in enumerate(STEPS, 1):
        m, s = tm.split(":"); total += int(m) * 60 + int(s)
        o.append('<div class="step"><div class="hd"><span class="n">%d</span><h3>%s</h3><span class="tm">%s · %s</span></div><div class="bd">' % (i, t, tm, role))
        o.append('<div class="cell"><span class="k">%s</span>%s%s</div>' % (b("Do", "Fazer"), click, ("<br>" + phrase) if phrase else ""))
        o.append('<div class="cell"><span class="k">%s</span>%s</div>' % (b("Expect", "Esperado"), exp))
        o.append('<div class="cell say"><span class="k">%s</span>%s</div>' % (b("Say to the panel", "Dizer à banca"), say))
        o.append('<div class="cell"><span class="k">%s</span><span class="rb">%s</span></div></div></div>' % (b("Proves (rubric)", "Comprova (rubrica)"), rub))
    o.append('<div class="note">%s</div></section>' % b("Total: about %d minutes." % round(total / 60), "Total: cerca de %d minutos." % round(total / 60)))
    o.append('<section id="recovery"><h2>%s</h2><p class="lead">%s</p><div class="tw"><table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div></section>' % (
        b("Recovery plan", "Plano de recuperação"), b("The demo is live by rule; this is how we adapt in front of the panel.", "A demo é ao vivo por regra; é assim que reagimos na frente da banca."),
        b("If", "Se"), b("Then", "Então"), "".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % r for r in RECOVERY)))
    o.append('<section id="qa"><h2>%s</h2><p class="lead">%s</p><div class="tw"><table><thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div></section>' % (
        b("Panel Q&A drill", "Treino de perguntas da banca"), b("Likely CTO questions with a short, evidence-based answer. Owners agreed on 2026-11-01 (T15): each person takes the questions of their own blocks.", "Perguntas prováveis do CTO com resposta curta e baseada em evidência. Responsáveis combinados em 01/11/2026 (T15): cada um fica com as perguntas dos seus blocos."),
        b("Question", "Pergunta"), b("Answer", "Resposta"), b("Owner", "Responsável"), "".join("<tr><td><b>%s</b></td><td>%s</td><td><span class='role'>%s</span></td></tr>" % r for r in QA)))
    o.append('<section id="data"><h2>%s</h2><p class="lead">%s</p><div class="tw"><table><thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div></section>' % (
        b("Demo data at hand", "Dados da demo à mão"), b("Fictional people and orders; emails use example.com.", "Pessoas e pedidos fictícios; os e-mails usam example.com."),
        b("Order or code", "Pedido ou código"), "Email", b("Use", "Uso"), "".join("<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % r for r in DATA)))
    o.append('</main><footer>%s</footer><script>%s</script></body></html>' % (b("Home Advisor · Demo runbook · Team 1 · fictional data", "Home Advisor · Roteiro da demo · Time 1 · dados fictícios"), HX.JS))
    return "".join(o)


if __name__ == "__main__":
    open(OUT, "w").write(page().replace(" & ", " &amp; "))
    print("wrote", OUT)
