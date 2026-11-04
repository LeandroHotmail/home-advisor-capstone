"""Single source of truth for the Home Advisor KPIs (today, 3, 6 and 12 months).

Used by build_usecase.py (use case HTML) and by the deck generator (technical deck V7).
Change a number here and rebuild both; never type KPI numbers by hand elsewhere.

Tags: "measured" = we measured it in the sandbox; "assumption" = fictional baseline with the
premise written next to it; "case" = target stated in the official use case; "target" = our
proposal; "none" = does not exist today.
Approved by Leandro on 2026-10-30.
"""

# ------------------------------------------------------------------ baseline (fictional company)
CONTACTS_MONTH = 40000          # assumption: service contacts per month, all brands
COMMON_SHARE = 0.75             # measured: 30 of 40 historical cases in our seed data are common inquiries
COST_PER_CONTACT = 6.50         # assumption: blended cost per phone/email contact, USD
AOV_BASE = 1150                 # assumption: online average order value, USD
COMMON_MONTH = int(CONTACTS_MONTH * COMMON_SHARE)   # 30,000

BASELINE = [
    ("40,000", "assumption", ("service contacts per month (phone 60%, email 30%, web form 10%)", "contatos de atendimento por mês (telefone 60%, e-mail 30%, formulário 10%)")),
    ("75%", "measured", ("are common inquiries (30 of 40 historical cases in our data)", "são solicitações comuns (30 de 40 casos históricos nos nossos dados)")),
    ("$6.50", "assumption", ("blended cost per phone or email contact", "custo médio por contato de telefone ou e-mail")),
    ("$1,150", "assumption", ("online average order value (AOV)", "ticket médio (AOV) online")),
]

PHASES = [
    ("today", ("Today", "Hoje"), ("Phone, email and basic FAQs", "Telefone, e-mail e FAQ básica")),
    ("m3", ("3 months · Pilot", "3 meses · Piloto"), ("Web chat on the store site, 3 brands, catalog API, handoff with a case", "Chat no site da loja, 3 marcas, API do catálogo, handoff com caso")),
    ("m6", ("6 months · MVP", "6 meses · MVP"), ("Real catalog and order APIs, returns and self-scheduling, more traffic", "APIs reais de catálogo e pedidos, devoluções e agendamento, mais tráfego")),
    ("m12", ("12 months · Design Consultant", "12 meses · Design Consultant"), ("Personalized design with Data 360 (unified profile, LTV), app and voice, store appointments", "Design personalizado com Data 360 (perfil unificado, LTV), app e voz, agendamento na loja")),
]

# ------------------------------------------------------------------ KPIs by case theme
# Each KPI: name, values {today,m3,m6,m12}: (label, tag), chart: numeric values (None = no chart point),
# better: "up" or "down", definition.
THEMES = [
    {
        "id": "inquiries",
        "title": ("Product inquiries and order status", "Perguntas sobre produtos e status de pedidos"),
        "case": ("Handle product inquiries and order status; deflect 20% of common inquiries in 3 months.",
                 "Atender perguntas de produto e status de pedido; desviar 20% das solicitações comuns em 3 meses."),
        "now": ("Shown live: catalog search, stock, verified order status (T24 web chat).",
                "Mostrado ao vivo: busca no catálogo, estoque e status de pedido verificado (chat do site, T24)."),
        "kpis": [
            {"name": ("Deflection of common inquiries", "Deflexão das solicitações comuns"),
             "v": {"today": ("0%", "none"), "m3": ("20%", "case"), "m6": ("30%", "target"), "m12": ("40%", "target")},
             "chart": [0, 20, 30, 40], "unit": "%", "better": "up"},
            {"name": ("Time to first response", "Tempo da primeira resposta"),
             "v": {"today": (("8 min phone · 24 h email", "8 min telefone · 24 h e-mail"), "assumption"), "m3": ("< 10 s", "target"), "m6": ("< 10 s", "target"), "m12": ("< 10 s", "target")},
             "chart": None, "better": "down"},
        ],
    },
    {
        "id": "design",
        "title": ("Initial design guidance", "Orientação inicial de design"),
        "case": ("Give initial design guidance; long term, raise AOV for agent-assisted sales.",
                 "Dar orientação inicial de design; no longo prazo, aumentar o AOV das vendas assistidas."),
        "now": ("Shown live: room bundles by style and budget from real catalog items.",
                "Mostrado ao vivo: conjuntos por estilo e orçamento com itens reais do catálogo."),
        "kpis": [
            {"name": ("AOV of agent-assisted sales", "AOV das vendas assistidas pelo agente"),
             "v": {"today": ("$1,150", "assumption"), "m3": ("+5% · $1,208", "target"), "m6": ("+8% · $1,242", "target"), "m12": ("+12% · $1,288", "target")},
             "chart": [1150, 1208, 1242, 1288], "unit": "$", "better": "up"},
        ],
    },
    {
        "id": "catalog",
        "title": ("Product catalog API", "Integração com a API do catálogo"),
        "case": ("Integrate with the product catalog API (Lennar lesson: 12 to 20 s answers).",
                 "Integrar com a API do catálogo (lição da Lennar: respostas de 12 a 20 s)."),
        "now": ("Mock catalog API by design; p95 4.5 s on the golden set of real questions (Version 8, average of 3 runs), 7.7 s on all 140 tests, driven by the room bundle (catalog search + prompt).",
                "API do catálogo mock por desenho; p95 de 4,5 s no golden set de perguntas reais (Version 8, média de 3 rodadas) e 7,7 s nos 140 testes, puxado pelo conjunto (busca no catálogo + prompt)."),
        "kpis": [
            {"name": ("Latency per answer, p95", "Latência por resposta, p95"),
             "v": {"today": (("4.5 s (p95, golden set, 3 runs); 7.7 s on all 140 tests", "4,5 s (p95, golden set, 3 rodadas); 7,7 s nos 140 testes"), "measured"), "m3": ("< 5 s", "target"), "m6": ("< 5 s", "target"), "m12": ("< 4 s", "target")},
             "chart": [7.7, 6, 5, 4], "unit": "s", "better": "down"},
        ],
    },
    {
        "id": "context",
        "title": ("Session context for 30+ minutes", "Contexto da sessão por 30+ minutos"),
        "case": ("Maintain session context for at least 30 minutes (Lennar lost context).",
                 "Manter o contexto da sessão por pelo menos 30 minutos (a Lennar perdia o contexto)."),
        "now": ("Enhanced Chat on the site keeps the session; context kept across topics in tests.",
                "O Enhanced Chat do site mantém a sessão; o contexto se mantém entre assuntos nos testes."),
        "kpis": [
            {"name": ("Sessions that keep context for 30+ min", "Sessões que mantêm o contexto por 30+ min"),
             "v": {"today": (("does not exist", "não existe hoje"), "none"), "m3": ("100%", "case"), "m6": ("100%", "target"), "m12": (("100%, across channels", "100%, entre canais"), "target")},
             "chart": [0, 100, 100, 100], "unit": "%", "better": "up"},
        ],
    },
    {
        "id": "quality",
        "title": ("Accuracy and experience", "Precisão e experiência"),
        "case": ("Reach 90% accuracy in responses in 3 months.", "Atingir 90% de precisão nas respostas em 3 meses."),
        "now": ("Agent Version 8: golden set 98% (88 of 90 real questions over 3 runs), 140-case suite 95%. Up from 70% and 84% on Version 3 after the FAQ search fix, the product-details lookup and Script rules.",
                "Agente Version 8: golden set 98% (88 de 90 perguntas reais em 3 rodadas), suíte de 140 casos 95%. Subiu de 70% e 84% na Version 3 depois da correção da busca do FAQ, da busca de detalhes do produto e das regras no Script."),
        "kpis": [
            {"name": ("Accuracy on the golden set", "Acerto no conjunto de referência"),
             "v": {"today": (("98% (golden set, Version 8, 3 runs)", "98% (golden set, Version 8, 3 rodadas)"), "measured"), "m3": ("≥ 90%", "case"), "m6": ("≥ 93%", "target"), "m12": ("≥ 95%", "target")},
             "chart": [97, 90, 93, 95], "unit": "%", "better": "up"},
            {"name": ("Handoff rate", "Taxa de handoff"),
             "v": {"today": (("does not exist", "não existe hoje"), "none"), "m3": ("≤ 25%", "target"), "m6": ("≤ 20%", "target"), "m12": ("≤ 15%", "target")},
             "chart": [None, 25, 20, 15], "unit": "%", "better": "down"},
            {"name": ("Chat CSAT", "CSAT do chat"),
             "v": {"today": (("does not exist", "não existe hoje"), "none"), "m3": ("4.2 / 5", "target"), "m6": ("4.4 / 5", "target"), "m12": ("4.5 / 5", "target")},
             "chart": None, "better": "up"},
        ],
    },
]

# ------------------------------------------------------------------ impact (derived, before consumption cost)
DEFLECTION = {"m3": 0.20, "m6": 0.30, "m12": 0.40}
AOV_UPLIFT = {"m3": 0.05, "m6": 0.08, "m12": 0.12}


def deflected(p):
    return int(COMMON_MONTH * DEFLECTION[p])


def savings(p):
    return deflected(p) * COST_PER_CONTACT


IMPACT = [(p, deflected(p), savings(p), round(AOV_BASE * AOV_UPLIFT[p])) for p in ("m3", "m6", "m12")]
# m3: 6,000 contacts, $39,000/month, +$58 per assisted order; m6: 9,000, $58,500, +$92; m12: 12,000, $78,000, +$138

# ------------------------------------------------------------------ consumption (T04) and FTE
# Sources checked 2026-10-30: Salesforce Agentforce pricing page = 20 Flex Credits per agent action
# (30 for voice); list price $500 per 100,000 credits ($0.005/credit) per several pricing guides; confirm with the order form.
CREDITS_PER_ACTION = 20
USD_PER_CREDIT = 0.005
ACTIONS_PER_CHAT = 3            # assumption: traces show 1 to 3 actions per conversation (bundle = 2, order = 1, FAQ = 1)
HANDOFF = {"m3": 0.25, "m6": 0.20, "m12": 0.15}
AHT_MIN = 8                     # assumption: blended handle time of a phone/email common inquiry
FTE_HOURS_MONTH = 160


def chats(p):
    """Chats handled by the agent: deflected ones plus the ones handed off."""
    return round(deflected(p) / (1 - HANDOFF[p]))


def credit_cost(p):
    return chats(p) * ACTIONS_PER_CHAT * CREDITS_PER_ACTION * USD_PER_CREDIT


def net_month(p):
    return savings(p) - credit_cost(p)


def fte(p):
    return deflected(p) * AHT_MIN / 60 / FTE_HOURS_MONTH


CONSUMPTION = {p: {"chats": chats(p), "credits": chats(p) * ACTIONS_PER_CHAT * CREDITS_PER_ACTION, "cost": credit_cost(p),
                   "net_month": net_month(p), "net_year": net_month(p) * 12, "fte": fte(p)} for p in ("m3", "m6", "m12")}

# ------------------------------------------------------------------ definitions (T20 draft)
DEFINITIONS = [
    (("Common inquiry", "Solicitação comum"),
     ("Product question, order status, or delivery and returns FAQ (the Is_Common_Inquiry__c flag on Case).",
      "Pergunta de produto, status de pedido ou FAQ de entrega e devolução (o campo Is_Common_Inquiry__c no Case).")),
    (("Deflection", "Deflexão"),
     ("Common inquiries resolved in chat with no human handoff (Messaging Sessions without a Case) divided by all common inquiries in all channels in the period.",
      "Solicitações comuns resolvidas no chat sem handoff (Messaging Sessions sem Case) divididas por todas as solicitações comuns de todos os canais no período.")),
    (("Accuracy", "Precisão"),
     ("Share of the 30-question golden set answered correctly (Testing Center response and action checks), plus a monthly review of real conversations.",
      "Percentual do conjunto de referência de 30 perguntas respondido corretamente (checagens de resposta e ação no Testing Center), mais uma revisão mensal de conversas reais.")),
    (("Latency p95", "Latência p95"),
     ("95th percentile of the time from the shopper's message to the agent's answer.",
      "Percentil 95 do tempo entre a mensagem do cliente e a resposta do agente.")),
    (("Context retention", "Retenção de contexto"),
     ("Share of sessions where the agent still uses earlier details (room, style, budget, order) after 30+ minutes.",
      "Percentual de sessões em que o agente ainda usa detalhes anteriores (cômodo, estilo, orçamento, pedido) depois de 30+ minutos.")),
    (("Handoff rate and CSAT", "Taxa de handoff e CSAT"),
     ("Sessions transferred to a person divided by all sessions; CSAT from the post-chat survey.",
      "Sessões transferidas para uma pessoa divididas pelo total de sessões; CSAT da pesquisa após o chat.")),
    (("AOV of assisted sales", "AOV das vendas assistidas"),
     ("Average value of orders placed within 7 days after a chat that showed a bundle (attribution assumption).",
      "Valor médio dos pedidos feitos até 7 dias depois de um chat que mostrou um conjunto (premissa de atribuição).")),
]
