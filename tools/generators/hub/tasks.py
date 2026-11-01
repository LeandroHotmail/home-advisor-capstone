# Single source of truth for the project tasks (hub HTML + GitHub issues).
# fields: id, area, priority, owner, status, title_en, title_pt, done_en, done_pt
H, M, L = "High", "Medium", "Low"
TASKS = [
 ("T01", "6", H, "Leandro", "Done", "Remove the pre-recorded demo fallback from all material", "Tirar a demo gravada de reserva de todo o material",
  "Guides V6 and deck notes say the demo is live, with a recovery plan using the trace.", "Guias V6 e notas do deck dizem que a demo é ao vivo, com plano de recuperação usando o trace."),
 ("T02", "6", H, "Leandro", "Done", "Confirm the Team 1 roster (Cael Tarifa joins, Wirland Filho moves to Team 3) and update guides and decks", "Confirmar o Time 1 (Cael Tarifa entra, Wirland Filho vai para o Time 3) e atualizar guias e decks",
  "Roster confirmed on Slack; names updated in the hub, guides, Build Brief and technical deck.", "Time confirmado no Slack; nomes atualizados no hub, guias, Build Brief e deck técnico."),
 ("T03", "5", H, "TBD", "In progress", "Write the Business Value Statement with ROI (volume, cost per contact, 20% deflection, AOV uplift)", "Escrever o Business Value Statement com ROI (volume, custo por contato, 20% de deflexão, aumento de AOV)",
  "One-page brief with explicit assumptions and a 3-month and 12-month view. KPI journey and savings estimate already in the use case page and deck V7 (kpis.py).", "Brief de uma página com premissas explícitas e visão de 3 e 12 meses. Jornada de KPIs e estimativa de economia já na página do caso de uso e no deck V7 (kpis.py)."),
 ("T04", "5", H, "TBD", "In progress", "Choose the consumption model (Flex Credits, outcome-based or AELA) with rationale and a per-conversation estimate", "Escolher o modelo de consumo (Flex Credits, outcome-based ou AELA) com justificativa e estimativa por conversa",
  "Model chosen, actions per conversation counted from traces, cost tied to Digital Wallet; prices verified with current sources.", "Modelo escolhido, ações por conversa contadas nos traces, custo ligado ao Digital Wallet; preços conferidos em fontes atuais."),
 ("T05", "5", H, "TBD", "In progress", "Write the deployment plan: sandbox, UAT, production, catalog API via Named Credential, rollout by brand, change management", "Escrever o plano de deploy: sandbox, UAT, produção, API do catálogo via Named Credential, rollout por marca, gestão de mudança",
  "Plan in the guide and in the final deck, including how the mock API scales in production.", "Plano no guia e no deck final, incluindo como a API mock escala em produção."),
 ("T06", "5", H, "TBD", "In progress", "Write the performance tracking and optimization plan (metrics and user feedback)", "Escrever o plano de acompanhamento e otimização de performance (métricas e feedback)",
  "KPIs, sources, owners and cadence: deflection, accuracy on the golden set, CSAT, handoff rate, latency, Testing Center reruns.", "KPIs, fontes, responsáveis e cadência: deflexão, precisão no conjunto de referência, CSAT, taxa de handoff, latência, rodadas do Testing Center."),
 ("T07", "2", H, "Leandro", "In progress", "Explain Data 360 in the roadmap: not in the pilot, needed for the Design Consultant", "Explicar o Data 360 no roadmap: fora do piloto, necessário para o Design Consultant",
  "Decision 2026-10-30: no Data 360 in the 3-month pilot. One slide: why (cost, complexity, pilot already works), when (unified profile + LTV at 12 months; RAG when content grows or if T09 shows retrieval failures).", "Decisão de 30/10/2026: sem Data 360 no piloto de 3 meses. Um slide: por quê (custo, complexidade, o piloto já funciona) e quando (perfil unificado + LTV em 12 meses; RAG quando o conteúdo crescer ou se o T09 mostrar falhas de busca)."),
 ("T08", "3", H, "Leandro", "Done", "Run the Testing Center pilot (6 cases) and calibrate subagent and action names", "Rodar o piloto do Testing Center (6 casos) e calibrar nomes de subagent e actions",
  "Real names known; CSV fixed if needed.", "Nomes reais conhecidos; CSV corrigido se necessário."),
 ("T09", "3", H, "Leandro", "Done", "Run the 140-case Testing Center suite and record the pass rate per category", "Rodar a suíte de 140 casos no Testing Center e registrar a taxa por categoria",
  "Done: Version 3 84% → Version 4 96% → Version 5 96% responses (subagent 96%, actions 96%, Trust & Safety 17/17, p95 8.0 s); results in tests/results.", "Feito: Version 3 84% → Version 4 96% → Version 5 96% de respostas (subagent 96%, actions 96%, Trust & Safety 17/17, p95 8,0 s); resultados em tests/results."),
 ("T10", "3", M, "TBD", "Done", "Add bias and perturbation tests (about 15 cases)", "Adicionar testes de bias e perturbação (cerca de 15 casos)",
  "Same request with different names and profiles gives equivalent results; typos and slang still work.", "Mesmo pedido com nomes e perfis diferentes dá resultado equivalente; erros de digitação e gírias continuam funcionando."),
 ("T12", "case", M, "Leandro", "Done", "Configure the session timeout to 30 minutes or more", "Configurar o timeout de sessão para 30 minutos ou mais",
  "Enhanced Chat keeps the session (Customer Inactivity left off on purpose); shown in the demo.", "O Enhanced Chat mantém a sessão (Customer Inactivity desligado de propósito); mostrado na demo."),
 ("T13", "2", M, "Leandro", "Done", "Configure the Omni-Channel route; optionally publish to web chat (MIAW)", "Configurar a rota Omni-Channel; opcionalmente publicar no chat web (MIAW)",
  "Done 2026-10-29: escalate → Omni-Channel flow creates a Case → Home Advisor Queue → rep replies from the Home Advisor Console.", "Feito em 29/10/2026: escalate → fluxo Omni-Channel cria um caso → Home Advisor Queue → atendente responde pelo Home Advisor Console."),
 ("T14", "5", M, "TBD", "To do", "Align the roadmap with Williams Sonoma capabilities (self-scheduling, returns, split delivery) and the Personal Design Consultant", "Alinhar o roadmap às capacidades da Williams Sonoma (reagendamento, devoluções, entrega dividida) e ao Personal Design Consultant",
  "Multi-phase roadmap (pilot, MVP, consultant) with KPIs per phase.", "Roadmap em fases (pilot, MVP, consultor) com KPIs por fase."),
 ("T15", "6", H, "Team", "Done", "Agree roles: equal presentation parts, DS/FDE on the build, managers on the engagement", "Combinar papéis: partes iguais na apresentação, DS/FDE no build, gestores no engajamento",
  "Done 2026-11-01: each member owns a part and can explain what they built.", "Feito em 01/11/2026: cada membro tem uma parte e sabe explicar o que construiu."),
 ("T16", "6", H, "TBD", "In progress", "Build the final deck on the Capstone Slide Deck Template (30 to 35 min)", "Montar o deck final no Capstone Slide Deck Template (30 a 35 min)",
  "Template obtained; deck follows the agenda in the hub.", "Template obtido; deck segue a agenda do hub."),
 ("T18", "6", H, "Team", "In progress", "Rehearse the live demo and the Q&A (KPIs, ROI, security, data governance, consumption, APIs) with a recovery plan", "Ensaiar a demo ao vivo e as perguntas da banca (KPIs, ROI, segurança, governança de dados, consumo, APIs) com plano de recuperação",
  "Two full rehearsals timed; fallback lines tested; Q&A answer sheet with an owner per topic. (Includes former T17.)", "Dois ensaios completos cronometrados; frases alternativas testadas; folha de respostas com um responsável por tema. (Inclui o antigo T17.)"),
 ("T19", "3", H, "Leandro", "Done", "Write and run the 30-question golden set (90% accuracy KPI)", "Escrever e rodar o conjunto de referência de 30 perguntas (KPI de 90% de precisão)",
  "Golden set in the repo; accuracy measured.", "Conjunto no repositório; precisão medida."),
 ("T20", "1", H, "Team", "In progress", "Agree the definitions of common inquiry, deflection and accuracy", "Combinar as definições de solicitação comum, deflexão e precisão",
  "Draft in the use case page (KPI definitions); team agrees and uses them in the BVS.", "Rascunho na página do caso de uso (definições dos KPIs); o time aprova e usa no BVS."),
 ("T24", "2", H, "Leandro", "Done", "Publish the agent on an Experience Cloud site with Enhanced Chat (activate a version, Omni-Channel queue, Messaging channel with 30+ min timeout, Embedded Service deployment)", "Publicar o agente num site do Experience Cloud com Enhanced Chat (ativar uma versão, fila do Omni-Channel, canal de Messaging com timeout de 30+ min, Embedded Service deployment)",
  "Done 2026-10-29: agent live on the Home Advisor Store site; handoff with auto Case tested end to end.", "Feito em 29/10/2026: agente no ar no site Home Advisor Store; handoff com caso automático testado de ponta a ponta."),
 ("T25", "2", M, "Leandro", "Done", "Deploy the Home Advisor Lightning app (tabs, list views, App Access permission set) to show the data the agent reads", "Implantar o app Lightning Home Advisor (abas, list views, permission set de acesso) para mostrar os dados que o agente lê",
  "App visible in the App Launcher; list views show catalog, orders, FAQs and the deflection baseline.", "App visível no App Launcher; list views mostram catálogo, pedidos, FAQs e a base da deflexão."),
 ("T23", "ops", L, "TBD", "To do", "After approval: hibernate Data Cloud in the demo org", "Depois da aprovação: hibernar o Data Cloud da demo org",
  "Data Cloud Hibernate QBrix deployed.", "QBrix Data Cloud Hibernate implantado."),
 ("T26", "2", H, "Leandro", "To do", "Design the Home Advisor Store storefront with product and store images", "Montar a vitrine do Home Advisor Store com imagens dos produtos e da loja",
  "Banner, the 3 brands, room shortcuts, product images (fictional), chat branding; published with a description.", "Banner, as 3 marcas, atalhos por cômodo, imagens de produtos (fictícias), visual do chat; publicado com descrição."),
 ("T27", "3", M, "TBD", "To do", "Set up observability (Agentforce Analytics, traces) and measure end-to-end latency on 5 prompts", "Configurar a observabilidade (Agentforce Analytics, traces) e medir a latência ponta a ponta em 5 perguntas",
  "Analytics on; one report for deflection, handoff and latency; p95 latency recorded against the < 6 s target; trace shown in the demo. (Includes former T11.)", "Analytics ligado; um relatório de deflexão, handoff e latência; latência p95 registrada contra a meta de < 6 s; trace mostrado na demo. (Inclui o antigo T11.)"),
 ("T28", "3", M, "TBD", "In progress", "Script fixes: bundle within budget with the total shown, unused variables removed, Portuguese input retested", "Ajustes no Script: bundle dentro do orçamento com total visível, variáveis sem uso removidas, mensagem em português retestada",
  "Industrial $2,000 no longer returns $2,207; total visible; no unused-variable warnings; scenario 18 retested; regression test added. (Includes former T22.)", "Industrial com US$ 2.000 não retorna mais US$ 2.207; total visível; sem avisos de variável sem uso; cenário 18 retestado; teste de regressão adicionado. (Inclui o antigo T22.)"),
 ("T29", "ops", M, "Leandro", "Done", "Give the team access: GitHub collaborators, reps in the org and a friendly rep name in the chat", "Dar acesso ao time: colaboradores no GitHub, atendentes na org e nome amigável no chat",
  "Invitations accepted and everyone can open PRs; Service Cloud User, App Access permission set and the console app for each rep; chat shows a friendly name instead of OrgFarm E. (Includes former T21.)", "Convites aceitos e todos abrem PRs; Service Cloud User, permission set de acesso e o app console para cada atendente; o chat mostra um nome amigável em vez de OrgFarm E. (Inclui o antigo T21.)"),
]

# Phase (GitHub milestone). Done tasks have none.
PHASE = {
 "T03": "Before onsite", "T04": "Before onsite", "T05": "Before onsite", "T06": "Before onsite", "T07": "Before onsite",
 "T09": "Before onsite", "T19": "Before onsite", "T20": "Before onsite", "T26": "Before onsite", "T28": "Before onsite",
 "T14": "Onsite", "T15": "Onsite", "T16": "Onsite", "T18": "Onsite", "T27": "Onsite", "T29": "Onsite",
 "T23": "After approval",
}
PHASES = {"Before onsite": ("Before onsite", "Antes do onsite"), "Onsite": ("Onsite", "Onsite"), "After approval": ("After approval", "Depois da aprovação")}
MERGED = {"T11": "T27", "T17": "T18", "T21": "T29", "T22": "T28"}

AREAS = {
 "1": ("1. Use case", "1. Caso de uso"), "2": ("2. Solution design", "2. Desenho da solução"), "3": ("3. Testing", "3. Testes"),
 "4": ("4. Security", "4. Segurança"), "5": ("5. Business impact", "5. Impacto de negócio"), "6": ("6. Presentation", "6. Apresentação"),
 "case": ("Case requirement", "Requisito do caso"), "ops": ("Operations", "Operação"),
}
