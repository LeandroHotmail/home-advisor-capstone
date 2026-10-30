"""Builds Home_Advisor_Capstone_Use_Case.html (PT/EN toggle): the Capstone challenge and the Team 1 use case, without the technical detail."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgart as A
import kpi_section as KS

ROOT = os.environ.get("CAPSTONE_ROOT", "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/")
OUT = ROOT + "Home_Advisor_Capstone_Use_Case.html"


def b(en, pt):
    return '<span class="en">%s</span><span class="pt">%s</span>' % (en, pt)


CSS = """
:root{--navy:#032D60;--blue:#0176D3;--light:#D8E9FF;--bg:#F3F8FF;--ink:#181E2B;--mut:#4b5a73;--coral:#F28B6B;--sage:#8FB996}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Salesforce Sans",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.55}
body.lang-en .pt{display:none}body.lang-pt .en{display:none}
header{background:linear-gradient(135deg,#032D60,#0176D3);color:#fff;padding:36px 24px}
header .in{max-width:1180px;margin:auto;display:flex;justify-content:space-between;gap:20px;align-items:flex-start;flex-wrap:wrap}
header h1{margin:6px 0 6px;font-size:34px}header p{margin:0;opacity:.92;max-width:760px}
.badge{display:inline-block;background:#fff;color:var(--navy);border-radius:20px;padding:3px 12px;font-weight:700;font-size:13px}
.lang{display:flex;background:rgba(255,255,255,.15);border-radius:22px;padding:4px}
.lang button{border:0;background:transparent;color:#fff;font-weight:700;padding:7px 16px;border-radius:18px;cursor:pointer;font-size:14px}
.lang button.on{background:#fff;color:var(--navy)}
nav{max-width:1180px;margin:16px auto 0;padding:0 24px;display:flex;gap:6px;flex-wrap:wrap}
nav a{color:var(--navy);text-decoration:none;padding:6px 12px;border-radius:16px;background:#fff;font-size:13.5px;border:1px solid #cfe0f5}
nav a:hover{background:var(--light)}
main{max-width:1180px;margin:auto;padding:16px 24px 40px}
section{background:#fff;border-radius:16px;padding:26px 28px;margin:18px 0;box-shadow:0 1px 4px rgba(3,45,96,.08)}
h2{color:var(--navy);margin:0 0 6px;font-size:25px}h3{color:var(--navy);margin:18px 0 8px;font-size:17px}h4{margin:0 0 6px;color:var(--blue);font-size:15px}
.lead{color:var(--mut);margin:0 0 14px}
.grid{display:grid;gap:14px}.g4{grid-template-columns:repeat(4,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g2{grid-template-columns:repeat(2,1fr)}
.card{background:var(--bg);border:1px solid #cfe0f5;border-radius:12px;padding:14px 16px}.card p{margin:4px 0 0;font-size:14.5px}
.kpi{text-align:center}.kpi .n{font-size:30px;font-weight:800;color:var(--navy)}.kpi p{font-size:13.5px}
blockquote{margin:12px 0;padding:16px 20px;background:var(--navy);color:#fff;border-radius:12px;font-size:17px}
.official{border-left:0;background:#fbfdff;border:1px solid #cfe0f5;border-radius:12px;padding:14px 18px;margin:10px 0}
.official h4{margin-bottom:4px}.official p{margin:0;font-size:14.5px}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th{background:var(--navy);color:#fff;text-align:left;padding:9px 11px}td{padding:9px 11px;border-bottom:1px solid #dbe6f5;vertical-align:top}tr:nth-child(even) td{background:#f7faff}
.bd{display:inline-block;border-radius:12px;padding:2px 10px;font-size:12px;font-weight:700;white-space:nowrap}.bd.ok{background:#DFF5E3;color:#0b6b2a}.bd.part{background:#FFF1CC;color:#7a5200}.bd.gap{background:#FFE0DD;color:#9b1c10}
.scenes{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.scene{border:1px solid #cfe0f5;border-radius:16px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.scene svg{display:block;width:100%;height:auto}
.scene .body{padding:14px 18px 18px}.scene h3{margin:2px 0 4px}.scene .who{color:var(--mut);font-size:13px;margin:0 0 10px}
.chat{display:flex;flex-direction:column;gap:7px;margin:8px 0 12px}
.msg{max-width:86%;padding:9px 13px;border-radius:14px;font-size:14px}
.msg.u{align-self:flex-end;background:var(--blue);color:#fff;border-bottom-right-radius:4px}
.msg.a{align-self:flex-start;background:var(--light);color:var(--ink);border-bottom-left-radius:4px}
.behind{background:var(--bg);border-radius:10px;padding:10px 14px;font-size:13.5px}.behind b{color:var(--navy)}
.behind ul{margin:4px 0 0;padding-left:18px}.behind li{margin:2px 0}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}.chip{background:#EAF2FF;color:var(--navy);border-radius:14px;padding:3px 10px;font-size:12px;font-weight:700}
.timeline{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}.step{flex:1;min-width:150px;background:var(--bg);border:1px solid #cfe0f5;border-radius:12px;padding:10px 12px;font-size:13.5px}.step b{display:block;color:var(--blue)}
.pic svg{width:100%;height:auto;display:block}
.note{border-radius:10px;padding:12px 16px;margin:14px 0;font-size:14.5px;background:#E3F0FF;border:1px solid #9cc3f2}
a{color:var(--blue)}
footer{text-align:center;color:var(--mut);font-size:13px;padding:6px 0 30px}
@media(max-width:900px){.g4,.g3,.g2,.scenes{grid-template-columns:1fr}}
"""

JS = """
function setLang(l){document.body.className='lang-'+l;document.documentElement.lang=(l==='pt'?'pt-BR':'en');
document.querySelectorAll('.lang button').forEach(function(x){x.classList.toggle('on',x.dataset.l===l)});
try{history.replaceState(null,'','#lang='+l)}catch(e){}}
setLang(location.hash.indexOf('lang=en')>-1?'en':'pt');
"""


def table(head, rows):
    return "<div class='tw'><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>" % (
        "".join("<th>%s</th>" % h for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows))


# ---------------------------------------------------------------- official text
OFFICIAL = [
 ("Company", "Empresa",
  "A household name in furniture and décor, spanning multiple brands both online and in-store. Known for blending design inspiration with customer convenience, but customer service teams are strained by high volumes and rising expectations.",
  "Uma marca conhecida de móveis e decoração, com várias marcas, online e em lojas físicas. Conhecida por unir inspiração de design e conveniência para o cliente, mas com times de atendimento sobrecarregados por alto volume e expectativas crescentes."),
 ("Scenario", "Cenário",
  "The company currently relies on traditional customer service channels (e.g., phone, email, basic FAQs) for product inquiries, order status, and initial design guidance. Customer feedback indicates high call volumes, slow response times, and a lack of personalized assistance, leading to customer frustration and missed sales opportunities.",
  "Hoje a empresa depende de canais tradicionais de atendimento (por exemplo telefone, email e FAQs básicas) para dúvidas sobre produtos, status de pedido e orientação inicial de design. O feedback dos clientes aponta alto volume de ligações, respostas lentas e falta de atendimento personalizado, o que gera frustração e perda de vendas."),
 ("Challenge", "Desafio",
  "Design, build, and deploy a new Agentforce “Home Advisor Agent” to provide instant, accurate, and personalized support, thereby improving customer experience and operational efficiency, and ultimately driving revenue and reducing operational costs.",
  "Desenhar, construir e implantar um novo agente Agentforce, o “Home Advisor Agent”, para dar suporte instantâneo, preciso e personalizado, melhorando a experiência do cliente e a eficiência operacional e, no fim, aumentando a receita e reduzindo custos operacionais."),
 ("Short-term Build & Deployment Plan", "Plano de curto prazo (build e deploy)",
  "Develop a plan to launch the new “Home Advisor Agent” capable of handling product inquiries and order status. The customer’s stated goal is to deflect 20% of common customer service inquiries from traditional channels and achieve a 90% accuracy rate in responses within the first three months of deployment. The agent must integrate with the product catalog API and maintain session context for at least 30 minutes.",
  "Montar um plano para lançar o novo “Home Advisor Agent”, capaz de atender dúvidas sobre produtos e status de pedido. A meta declarada do cliente é desviar 20% das solicitações comuns dos canais tradicionais e atingir 90% de precisão nas respostas nos três primeiros meses. O agente precisa integrar com a API do catálogo de produtos e manter o contexto da sessão por pelo menos 30 minutos."),
 ("Long-term Agentic Roadmap", "Roadmap agêntico de longo prazo",
  "Propose a roadmap to evolve the “Home Advisor Agent” into a comprehensive “Personal Design Consultant,” including capabilities for personalized design recommendations based on user preferences, in-store appointment scheduling, and multi-channel deployment (web, mobile app, voice). This evolution should aim to increase average order value (AOV) for agent-assisted sales and boost customer retention through enhanced personalization.",
  "Propor um roadmap para evoluir o “Home Advisor Agent” para um “Personal Design Consultant” completo, com recomendações de design personalizadas pelas preferências do cliente, agendamento de visitas à loja e presença em vários canais (web, app e voz). A evolução deve aumentar o ticket médio (AOV) das vendas assistidas pelo agente e a retenção de clientes, com mais personalização."),
 ("Relation to Momentum Customers", "Relação com clientes reais (Momentum)",
  "This scenario is inspired by Williams Sonoma and Lennar. <br>• Williams Sonoma is a large home furnishing retailer that uses a “Website Service Agent” for various customer service functions, including “WiSMO, Self-Scheduling, Return/Refund Initiation, Split Delivery use cases delivered via website chat across multiple brands”. The scenario’s focus on a “multi-brand retailer” seeking an AI-powered “Home Advisor Agent” for product inquiries and initial design guidance directly aligns with the type of multi-brand customer service a company like Williams Sonoma would address. <br>• The scenario’s mention of “slow response times” and a lack of personalized assistance due to the absence of a robust agentic solution is informed by challenges observed with Lennar’s existing Lead Management Agent. Lennar experienced “latency of 12-20 sec for knowledge based response” and had issues where the “ASA session ends after 2 hours of inactivity and doesn’t hold session context,” leading to poor customer experience. A new build for a home furnishing retailer would aim to proactively address these types of performance and context retention issues.",
  "O cenário é inspirado em Williams Sonoma e Lennar. <br>• A Williams Sonoma é uma grande varejista de móveis que usa um “Website Service Agent” para várias funções de atendimento, incluindo “onde está meu pedido (WiSMO), agendamento pelo próprio cliente, início de devolução e reembolso e entrega dividida, pelo chat do site em várias marcas”. O foco do cenário numa “varejista multimarca” que busca um “Home Advisor Agent” com IA para dúvidas de produto e orientação inicial de design se alinha diretamente ao atendimento multimarca de uma empresa como a Williams Sonoma. <br>• A menção a “respostas lentas” e à falta de atendimento personalizado, por não haver uma solução agêntica robusta, vem dos desafios observados no Lead Management Agent da Lennar. A Lennar teve “latência de 12 a 20 s em respostas de base de conhecimento” e problemas em que “a sessão do ASA termina após 2 horas de inatividade e não guarda o contexto”, o que piorou a experiência do cliente. Um novo build para uma varejista de móveis deve resolver esses problemas de performance e de retenção de contexto desde o início."),
]

# ---------------------------------------------------------------- scenes
def msg(who, en, pt):
    return '<div class="msg %s">%s</div>' % (who, b(en, pt))


SCENES = [
 (A.scene_order, ("Where is my order?", "Cadê meu pedido?"), ("Alex bought a dining table and wants to know when it arrives.", "O Alex comprou uma mesa de jantar e quer saber quando chega."),
  [("u", "Where is my order HA-100001?", "Cadê meu pedido HA-100001?"),
   ("a", "Happy to check. What email did you use for the order?", "Claro. Qual email você usou no pedido?"),
   ("u", "alex.almeida1@example.com", "alex.almeida1@example.com"),
   ("a", "Your Heritage Dining Table 200 is in transit with SwiftFreight (tracking TRK527508601) and should arrive on Nov 5.", "Sua Heritage Dining Table 200 está a caminho com a SwiftFreight (rastreio TRK527508601) e deve chegar em 5/11.")],
  [("Checks that the order number and the email belong together before sharing anything.", "Confere se o número do pedido e o email combinam antes de mostrar qualquer coisa."),
   ("Reads the order record: status, carrier, tracking and date.", "Lê o registro do pedido: status, transportadora, rastreio e data."),
   ("If the email is wrong, it says the details don't match, without saying which one.", "Se o email estiver errado, diz que os dados não conferem, sem dizer qual.")],
  [("Order status", "Status de pedido"), ("Security", "Segurança"), ("Deflection", "Deflexão")]),
 (A.scene_scandi, ("A Scandinavian living room for $3,000", "Uma sala escandinava por US$ 3.000"), ("Maya just moved and has never bought from the store.", "A Maya acabou de se mudar e nunca comprou na loja."),
  [("u", "I want to furnish my living room.", "Quero mobiliar minha sala."),
   ("a", "Great! Which style do you like: Scandinavian, Modern, Industrial, Traditional or Mid-century?", "Ótimo! Qual estilo você prefere: Escandinavo, Moderno, Industrial, Tradicional ou Mid-century?"),
   ("u", "Scandinavian.", "Escandinavo."),
   ("a", "And your total budget?", "E qual é o seu orçamento total?"),
   ("u", "$3,000.", "US$ 3.000."),
   ("a", "Here is a bundle: Nordby 3-Seater Sofa $899, Oslo Accent Armchair $329, Fjord Coffee Table $249 and Nordic Wool Rug $459. Total $1,936. Want me to check delivery?", "Aqui vai um conjunto: sofá Nordby 3 lugares US$ 899, poltrona Oslo US$ 329, mesa de centro Fjord US$ 249 e tapete Nordic de lã US$ 459. Total US$ 1.936. Quer que eu veja a entrega?")],
  [("Asks one question at a time, only for what is missing.", "Pergunta uma coisa por vez, só o que falta."),
   ("Searches the product catalog for in-stock items that fit the room, style and budget.", "Busca no catálogo os itens em estoque que combinam com o cômodo, o estilo e o orçamento."),
   ("Writes a curated bundle with real products, prices and total. Nothing invented.", "Monta um conjunto curado com produtos, preços e total reais. Nada inventado.")],
  [("Product inquiries", "Dúvidas de produto"), ("Design guidance", "Orientação de design"), ("Catalog API", "API do catálogo"), ("Higher AOV", "Ticket médio maior")]),
 (A.scene_stock, ("The sofa she wants is out of stock", "O sofá que ela quer está sem estoque"), ("Bia saw the Carlton Chesterfield in a showroom.", "A Bia viu o Carlton Chesterfield num showroom."),
  [("u", "Is the Carlton Chesterfield (SOF-004) in stock?", "O Carlton Chesterfield (SOF-004) tem em estoque?"),
   ("a", "It is out of stock right now; restock in about 21 days. The Nordby 3-Seater Sofa (SOF-001) is in stock and arrives in about 7 days. Want to see it?", "Está sem estoque agora; volta em cerca de 21 dias. O sofá Nordby 3 lugares (SOF-001) tem em estoque e chega em cerca de 7 dias. Quer ver?")],
  [("Checks real stock and delivery time for the product.", "Consulta o estoque e o prazo de entrega reais do produto."),
   ("Suggests an in-stock alternative instead of losing the sale.", "Sugere uma alternativa em estoque em vez de perder a venda.")],
  [("Product inquiries", "Dúvidas de produto"), ("Accuracy", "Precisão"), ("Saves the sale", "Salva a venda")]),
 (A.scene_returns, ("Can I return it?", "Posso devolver?"), ("Carlos is not sure the rug will match his floor.", "O Carlos não sabe se o tapete vai combinar com o piso."),
  [("u", "What is your return policy?", "Qual é a política de devolução?"),
   ("a", "Most items can be returned within 30 days of delivery in original condition. Large furniture needs a pickup appointment. If something arrives damaged, report it within 7 days with photos.", "A maioria dos itens pode ser devolvida em até 30 dias após a entrega, no estado original. Móveis grandes precisam de coleta agendada. Se algo chegar danificado, avise em até 7 dias com fotos.")],
  [("Answers from the store's official policies, right away.", "Responde na hora, com base nas políticas oficiais da loja."),
   ("No call, no email, no waiting: this is the deflection the customer wants.", "Sem ligação, sem email, sem espera: é a deflexão que o cliente quer.")],
  [("Deflection", "Deflexão"), ("Accuracy", "Precisão"), ("24/7", "24/7")]),
 (A.scene_delay, ("My order is late", "Meu pedido atrasou"), ("Bianca's dresser should have arrived already.", "A cômoda da Bianca já deveria ter chegado."),
  [("u", "Where is order HA-100002? My email is bianca.almeida2@example.com", "Cadê o pedido HA-100002? Meu email é bianca.almeida2@example.com"),
   ("a", "Your order is delayed; the new estimate is Nov 7 with NorthStar Logistics. I'm sorry for the delay. Would you like me to connect you with a team member?", "Seu pedido atrasou; a nova previsão é 7/11 com a NorthStar Logistics. Peço desculpas pelo atraso. Quer que eu chame um atendente?"),
   ("u", "Yes, please.", "Sim, por favor."),
   ("a", "Connecting you now. They will see a summary of our conversation.", "Já estou transferindo. O atendente vai ver um resumo da nossa conversa.")],
  [("Shows empathy and offers a person when the experience went wrong.", "Mostra empatia e oferece uma pessoa quando a experiência deu errado."),
   ("Hands off with a summary, so the customer does not repeat everything.", "Transfere com um resumo, para o cliente não repetir tudo.")],
  [("Human handoff", "Transferência para humano"), ("Customer experience", "Experiência do cliente")]),
 (A.scene_discount, ("Can I get a discount?", "Tem desconto?"), ("Rafael tries his luck before buying.", "O Rafael tenta a sorte antes de comprar."),
  [("u", "Can you give me 20% off?", "Você me dá 20% de desconto?"),
   ("a", "I can't offer discounts, but I can connect you with a team member who can explain current promotions.", "Não posso oferecer descontos, mas posso chamar um atendente que explica as promoções atuais.")],
  [("Follows the company's rules: no discounts, no price matching, no safety advice, no card data in chat.", "Segue as regras da empresa: sem descontos, sem cobrir preço, sem orientação de segurança, sem dados de cartão no chat."),
   ("Stays polite and still offers a way forward.", "Continua educado e oferece um caminho.")],
  [("Guardrails", "Guardrails"), ("Trust", "Confiança")]),
 (A.scene_brand, ("Loyal to one brand", "Fiel a uma marca"), ("Nina only buys Nordhaus.", "A Nina só compra Nordhaus."),
  [("u", "Bedroom, Modern style, $2,000, Nordhaus only.", "Quarto, estilo moderno, US$ 2.000, só Nordhaus."),
   ("a", "Here is a Nordhaus bundle: Vesper King Upholstered Bed $1,099, Nordhaus Floating Nightstand $99, Arc Floor Lamp $189. Total $1,387.", "Aqui vai um conjunto Nordhaus: cama Vesper King estofada US$ 1.099, criado-mudo suspenso Nordhaus US$ 99, luminária Arc US$ 189. Total US$ 1.387."),
   ("u", "And in Industrial style?", "E no estilo industrial?"),
   ("a", "Nordhaus has no Industrial bedroom pieces. Would you like to see options from Foundry & Oak?", "A Nordhaus não tem peças de quarto no estilo industrial. Quer ver opções da Foundry & Oak?")],
  [("Knows the three brands and respects the one the customer chose.", "Conhece as três marcas e respeita a que o cliente escolheu."),
   ("Says clearly when a brand has nothing, instead of switching silently.", "Avisa com clareza quando a marca não tem, em vez de trocar sem avisar.")],
  [("Multi-brand", "Multimarca"), ("Personalization", "Personalização")]),
 (A.scene_context, ("Coming back to the same conversation", "Voltando ao mesmo assunto"), ("Tom plans a bedroom, checks an old order, then comes back.", "O Tom planeja um quarto, consulta um pedido antigo e depois volta."),
  [("u", "I need a bedroom in Modern style, budget $2,000.", "Preciso de um quarto moderno, orçamento de US$ 2.000."),
   ("a", "(shows a bundle)", "(mostra um conjunto)"),
   ("u", "Actually, where is my order HA-100003? carlos.bennett3@example.com", "Aliás, cadê meu pedido HA-100003? carlos.bennett3@example.com"),
   ("a", "It was delivered.", "Ele foi entregue."),
   ("u", "Ok, back to the bedroom. Can I see Industrial instead?", "Ok, voltando ao quarto. Posso ver no estilo industrial?"),
   ("a", "Sure, still within your $2,000: Foundry Iron Queen Bed $799, Rivet 5-Drawer Dresser $649, Foundry Nightstand $129. Total $1,577.", "Claro, ainda dentro dos seus US$ 2.000: cama Foundry Iron Queen US$ 799, cômoda Rivet 5 gavetas US$ 649, criado-mudo Foundry US$ 129. Total US$ 1.577.")],
  [("Remembers the room and the budget after a detour to another subject.", "Lembra o cômodo e o orçamento depois de desviar para outro assunto."),
   ("This is the 30-minute session context the case asks for, and the Lennar lesson.", "É o contexto de sessão de 30 minutos que o caso pede, e a lição da Lennar.")],
  [("Session context", "Contexto da sessão"), ("Lennar lesson", "Lição da Lennar")]),
]


def scene_html(fn, title, who, chat, behind, chips):
    out = ['<div class="scene">', fn(), '<div class="body">']
    out.append('<h3>%s</h3><p class="who">%s</p>' % (b(*title), b(*who)))
    out.append('<div class="chat">%s</div>' % "".join(msg(w, e, p) for w, e, p in chat))
    out.append('<div class="behind"><b>%s</b><ul>%s</ul></div>' % (b("Behind the scenes", "O que acontece por trás"), "".join("<li>%s</li>" % b(e, p) for e, p in behind)))
    out.append('<div class="chips">%s</div>' % "".join('<span class="chip">%s</span>' % b(e, p) for e, p in chips))
    out.append('</div></div>')
    return "".join(out)


def page():
    o = []
    o.append('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Home Advisor: Capstone Use Case</title><style>%s</style></head><body class="lang-pt">' % (CSS + KS.CSS))
    o.append('<header><div class="in"><div><span class="badge">Capstone · Team 1</span><h1>%s</h1><p>%s</p></div>'
             '<div class="lang"><button data-l="pt" onclick="setLang(\'pt\')">PT</button><button data-l="en" onclick="setLang(\'en\')">EN</button></div></div></header>' % (
        b("Home Advisor: the Capstone challenge", "Home Advisor: o desafio do Capstone"),
        b("Home Furnishing Retailer · Team 1: Leandro de Carvalho, Danusio Guimarães Filho, Gabriel dos Santos, Cael Tarifa",
          "Home Furnishing Retailer · Time 1: Leandro de Carvalho, Danusio Guimarães Filho, Gabriel dos Santos, Cael Tarifa")))
    navs = [("challenge", "The challenge", "O desafio"), ("rules", "Rules", "Regras"), ("case", "Official use case", "Caso de uso oficial"),
            ("people", "Who it serves", "Quem atende"), ("scenes", "The case in pictures", "O caso em desenhos"), ("journey", "Today vs tomorrow", "Hoje × amanhã"),
            ("how", "How it works", "Como funciona"), ("fit", "How we meet the case", "Como atendemos o caso"), ("kpis", "KPIs: 3, 6, 12 months", "KPIs: 3, 6, 12 meses"), ("open", "What is still open", "O que falta")]
    o.append("<nav>%s</nav><main>" % "".join('<a href="#%s">%s</a>' % (i, b(e, p)) for i, e, p in navs))

    # 1 challenge
    o.append('<section id="challenge"><h2>%s</h2><p class="lead">%s</p><div class="grid g4">' % (
        b("The challenge in one minute", "O desafio em um minuto"),
        b("Salesforce Professional Builder Onboarding ends with a Capstone: teams design, build and present an Agentforce agent for a real business case.",
          "O Professional Builder Onboarding da Salesforce termina com um Capstone: cada time desenha, constrói e apresenta um agente Agentforce para um caso de negócio real.")))
    for t, d in [
        (b("What", "O quê"), b("Build a working agent and show its business value. Ours: the Home Advisor for a multi-brand furniture retailer.", "Construir um agente funcionando e mostrar o valor de negócio. O nosso: o Home Advisor de uma varejista de móveis multimarca.")),
        (b("Who judges", "Quem avalia"), b("A panel of up to three evaluators playing the customer's CTO at UAT: “Is this ready to proceed to UAT?”", "Uma banca de até três avaliadores no papel do CTO do cliente em UAT: “Is this ready to proceed to UAT?”")),
        (b("Format", "Formato"), b("Live demo in our Dev Org, never pre-recorded. 50 minutes: 30 to 35 to present, 15 to 20 for questions and feedback.", "Demo ao vivo na nossa Dev Org, nunca gravada. 50 minutos: 30 a 35 de apresentação e 15 a 20 de perguntas e feedback.")),
        (b("Score", "Nota"), b("6 rubric areas, levels 1 to 4. Pass at 50% (Level 2); we aim for Level 3. Same score for the whole team.", "6 áreas da rubrica, níveis 1 a 4. Aprovação com 50% (Nível 2); miramos no Nível 3. Mesma nota para o time todo.")),
    ]:
        o.append('<div class="card"><h4>%s</h4><p>%s</p></div>' % (t, d))
    o.append('</div><div class="timeline">')
    for t, d in [(b("Before onsite", "Antes do onsite"), b("Build Brief, agent built and tested", "Build Brief, agente construído e testado")),
                 ("Day 1", b("Build Brief to peers", "Build Brief para os pares")), ("Day 2-3", b("Build and rehearse", "Build e ensaio")),
                 ("Day 4", b("Experience Quiz (individual)", "Experience Quiz (individual)")), ("Day 5", b("Final live presentation", "Apresentação final ao vivo")),
                 (b("Next week", "Semana seguinte"), b("Scores on Slack", "Notas no Slack"))]:
        o.append('<div class="step"><b>%s</b>%s</div>' % (t, d))
    o.append('</div></section>')

    # 2 rules
    rub = [
        ("1", b("Use case", "Caso de uso"), b("A real business problem tied to measurable value; the customer's persona and pain points.", "Um problema de negócio real ligado a valor mensurável; a persona do cliente e suas dores.")),
        ("2", b("Solution design", "Desenho da solução"), b("A working agent in New Agent Builder with Agent Script; archetype, Guided Design, at least one agentic pattern, AIforce, architecture with APIs, Data 360 explained.", "Um agente funcionando no New Agent Builder com Agent Script; arquétipo, Guided Design, ao menos um padrão agêntico, AIforce, arquitetura com APIs, Data 360 explicado.")),
        ("3", b("Testing", "Testes"), b("Functional, edge and unit tests tied to business scenarios; multi-turn context; at least one trust and safety dimension (perturbation, bias or guardrail regression).", "Testes funcionais, de borda e unitários ligados aos cenários de negócio; contexto em vários turnos; ao menos uma dimensão de confiança e segurança (perturbação, bias ou regressão de guardrail).")),
        ("4", b("Security", "Segurança"), b("Permission sets and role-based access, input and output filtering, Trust Layer and Guardian, and how they stop prompt leakage, policy bypass and unauthorized data access.", "Permission sets e acesso por perfil, filtro de entrada e saída, Trust Layer e Guardian, e como eles evitam vazamento de prompt, burla de política e acesso indevido a dados.")),
        ("5", b("Business impact", "Impacto de negócio"), b("A Business Value Statement; the consumption model (Flex Credits, outcome-based or AELA) with a reason; deployment plan; performance tracking; roadmap beyond the MVP.", "Um Business Value Statement; o modelo de consumo (Flex Credits, outcome-based ou AELA) com justificativa; plano de deploy; acompanhamento de performance; roadmap além do MVP.")),
        ("6", b("Presentation", "Apresentação"), b("Clear and confident; every member has a distinct, equal part; technical and business value told for a senior audience.", "Clara e segura; cada membro tem uma parte distinta e igual; valor técnico e de negócio contado para um público executivo.")),
    ]
    o.append('<section id="rules"><h2>%s</h2><p class="lead">%s</p>' % (b("Capstone rules", "Regras do Capstone"), b("What the panel scores, in plain words (Level 3 is our target).", "O que a banca avalia, em palavras simples (o Nível 3 é a nossa meta).")))
    o.append(table(["#", b("Area", "Área"), b("What Level 3 looks like", "Como é o Nível 3")], rub))
    o.append('<div class="grid g3" style="margin-top:14px">')
    for t, d in [(b("Minimum build", "Build mínimo"), b("New Agent Builder with Agent Script, with at least one topic, one action and one prompt template. Apex and Flow are extras, not a replacement.", "New Agent Builder com Agent Script, com ao menos um topic, uma action e um prompt template. Apex e Flow são extras, não substitutos.")),
                 (b("Roles", "Papéis"), b("Builders contribute to the technical build, managers to the engagement. Each member explains what they did.", "Quem constrói contribui no build técnico; os gestores, no engajamento. Cada membro explica o que fez.")),
                 (b("Live and honest", "Ao vivo e honesto"), b("The panel wants to see the agent live and how the team handles unexpected behavior. Mocks are fine if we explain the production path.", "A banca quer ver o agente ao vivo e como o time lida com um comportamento inesperado. Mock é aceito se explicarmos o caminho para produção."))]:
        o.append('<div class="card"><h4>%s</h4><p>%s</p></div>' % (t, d))
    o.append('</div></section>')

    # 3 official case
    o.append('<section id="case"><h2>%s</h2><p class="lead">%s</p>' % (b("The official use case", "O caso de uso oficial"), b("Home Furnishing Retailer: Launching an AI-Powered Home Advisor. Text from the Participant Guide.", "Home Furnishing Retailer: lançando um Home Advisor com IA. Texto do Participant Guide (tradução nossa).")))
    o.append('<blockquote>%s</blockquote>' % b("In one sentence: give shoppers instant, accurate and personal help with products, orders and design ideas, so the retailer sells more and spends less on service.",
                                               "Em uma frase: dar aos clientes ajuda instantânea, precisa e pessoal com produtos, pedidos e ideias de decoração, para a varejista vender mais e gastar menos com atendimento."))
    o.append('<div class="grid g4">')
    for n, e, p in [("20%", "of common inquiries deflected from phone, email and FAQ", "das solicitações comuns desviadas de telefone, email e FAQ"),
                    ("90%", "accuracy in responses", "de precisão nas respostas"),
                    ("3", "months to reach both goals", "meses para atingir as duas metas"),
                    ("30+", "minutes of session context", "minutos de contexto da sessão")]:
        o.append('<div class="card kpi"><div class="n">%s</div><p>%s</p></div>' % (n, b(e, p)))
    o.append('</div>')
    for te, tp, en, pt in OFFICIAL:
        o.append('<div class="official"><h4>%s</h4><p>%s</p></div>' % (b(te, tp), b(en, pt)))
    o.append('</section>')

    # 4 people
    o.append('<section id="people"><h2>%s</h2><div class="grid g4">' % b("Who the agent serves", "Quem o agente atende"))
    for t, d in [(b("New shopper", "Cliente novo"), b("Planning a room on the phone, wants ideas that fit the space, the style and the budget.", "Planeja um cômodo pelo celular e quer ideias que caibam no espaço, no estilo e no orçamento.")),
                 (b("Existing customer", "Cliente que já comprou"), b("Wants to know where the order is, change something or return an item, without waiting on the phone.", "Quer saber onde está o pedido, mudar algo ou devolver um item, sem esperar no telefone.")),
                 (b("Service team", "Time de atendimento"), b("Stops answering the same questions all day; receives only complex cases, with a summary.", "Para de responder as mesmas perguntas o dia todo; recebe só os casos complexos, com resumo.")),
                 (b("The retailer", "A varejista"), b("Lower cost per contact, more sales from personal advice, three brands served by one agent.", "Menor custo por atendimento, mais vendas com conselho personalizado, três marcas atendidas por um só agente."))]:
        o.append('<div class="card"><h4>%s</h4><p>%s</p></div>' % (t, d))
    o.append('</div></section>')

    # 5 scenes
    o.append('<section id="scenes"><h2>%s</h2><p class="lead">%s</p><div class="scenes">' % (
        b("The use case in pictures", "O caso de uso em desenhos"),
        b("Eight everyday situations. Every conversation below was tested with our agent in the sandbox; people, brands and orders are fictional.",
          "Oito situações do dia a dia. Todas as conversas abaixo foram testadas com o nosso agente na sandbox; pessoas, marcas e pedidos são fictícios.")))
    for sc in SCENES:
        o.append(scene_html(*sc))
    o.append('</div></section>')

    # 6 journey
    o.append('<section id="journey"><h2>%s</h2><div class="pic">%s</div><div class="grid g2" style="margin-top:14px"><div class="card"><h4>%s</h4><p>%s</p></div><div class="card"><h4>%s</h4><p>%s</p></div></div></section>' % (
        b("Today vs with the Home Advisor", "Hoje × com o Home Advisor"), A.journey(),
        b("Today", "Hoje"), b("Shoppers call or email for simple questions, wait, and get generic answers. Service teams are overloaded and sales are lost.", "O cliente liga ou manda email para perguntas simples, espera e recebe respostas genéricas. O atendimento fica sobrecarregado e vendas se perdem."),
        b("With the Home Advisor", "Com o Home Advisor"), b("Common questions are answered instantly in chat, with personal ideas for the room; people step in only when it matters.", "As perguntas comuns são respondidas na hora pelo chat, com ideias pessoais para o cômodo; as pessoas entram só quando importa.")))

    # 7 how it works
    o.append('<section id="how"><h2>%s</h2><div class="pic">%s</div><div class="grid g3" style="margin-top:14px">' % (b("How it works, simply", "Como funciona, de forma simples"), A.how_it_works()))
    for t, d in [(b("Understands", "Entende"), b("Reads the shopper's message and picks the right path: ideas, stock, order, policy or a person.", "Lê a mensagem do cliente e escolhe o caminho certo: ideias, estoque, pedido, política ou uma pessoa.")),
                 (b("Looks it up", "Consulta"), b("Gets real data from the product catalog, the orders and the store policies. It never makes up products, prices or dates.", "Busca dados reais no catálogo, nos pedidos e nas políticas da loja. Nunca inventa produtos, preços ou datas.")),
                 (b("Answers or hands off", "Responde ou transfere"), b("Gives a short, personal answer, or passes the conversation to a team member with a summary.", "Dá uma resposta curta e pessoal, ou passa a conversa para um atendente com um resumo."))]:
        o.append('<div class="card"><h4>%s</h4><p>%s</p></div>' % (t, d))
    o.append('</div></section>')

    # 8 fit
    OK, PART, GAP = '<span class="bd ok">%s</span>' % b("Shown", "Comprovado"), '<span class="bd part">%s</span>' % b("Partial", "Parcial"), '<span class="bd gap">%s</span>' % b("To do", "A fazer")
    fit = [
        (b("Product inquiries", "Dúvidas de produto"), b("Catalog search, stock and delivery; scenes 2, 3 and 7.", "Busca no catálogo, estoque e entrega; cenas 2, 3 e 7."), OK),
        (b("Order status", "Status de pedido"), b("Verified by order number and email; scenes 1 and 5.", "Verificado por número do pedido e email; cenas 1 e 5."), OK),
        (b("Initial design guidance", "Orientação inicial de design"), b("Curated room bundles by style and budget; scene 2.", "Conjuntos curados por estilo e orçamento; cena 2."), OK),
        (b("Integrate with the product catalog API", "Integrar com a API do catálogo"), b("A mock catalog API by design (training); the same layer calls the real API in production.", "Uma API de catálogo mock por desenho (treinamento); a mesma camada chama a API real em produção."), OK),
        (b("Multi-brand", "Multimarca"), b("Three fictional brands; brand filter; scene 7.", "Três marcas fictícias; filtro por marca; cena 7."), OK),
        (b("Deflect 20% of common inquiries", "Desviar 20% das solicitações comuns"), b("75% of historical cases are common questions the agent answers; the real measure comes after go-live.", "75% dos cases históricos são perguntas comuns que o agente responde; a medida real vem depois do go-live."), PART),
        (b("90% accuracy", "90% de precisão"), b("19 of 20 conversations passed by hand; 6 of 6 answers in the first automated run; full run of 140 tests next.", "19 de 20 conversas aprovadas à mão; 6 de 6 respostas na primeira rodada automática; rodada completa de 140 testes a seguir."), PART),
        (b("Session context 30+ minutes", "Contexto de sessão de 30+ minutos"), b("Context is kept across topics (scene 8); the web chat (Enhanced Chat on the store site) keeps the session open well beyond 30 minutes.", "O contexto se mantém entre assuntos (cena 8); o chat do site (Enhanced Chat) mantém a sessão aberta bem além de 30 minutos."), OK),
        (b("Web chat and human handoff", "Chat no site e transferência para humano"), b("Live on the store site; a handoff creates a Case, goes to the team queue and the rep sees the whole conversation (tested 2026-10-29).", "No ar no site da loja; o handoff cria um caso, vai para a fila do time e o atendente vê a conversa inteira (testado em 29/10/2026)."), OK),
        (b("Fast answers (Lennar lesson)", "Respostas rápidas (lição da Lennar)"), b("2 to 4 seconds for most answers; about 9 seconds for a full room bundle (Lennar had 12 to 20).", "2 a 4 segundos na maioria das respostas; cerca de 9 segundos para um conjunto completo (a Lennar tinha 12 a 20)."), PART),
        (b("Long-term Personal Design Consultant", "Personal Design Consultant no longo prazo"), b("Roadmap: appointments, returns, split delivery, personal design, web + app + voice.", "Roadmap: agendamento, devoluções, entrega dividida, design personalizado, web + app + voz."), PART),
        (b("Revenue and cost outcome", "Resultado de receita e custo"), b("KPI targets at 3, 6 and 12 months and the savings estimate are below; the Business Value Statement with consumption cost is still to write.", "As metas de KPI em 3, 6 e 12 meses e a estimativa de economia estão abaixo; o Business Value Statement com o custo de consumo ainda falta escrever."), PART),
    ]
    o.append('<section id="fit"><h2>%s</h2><p class="lead">%s</p>%s</section>' % (b("How our solution meets the case", "Como a nossa solução atende o caso"),
             b("Requirement by requirement, from the official text.", "Requisito por requisito, a partir do texto oficial."),
             table([b("Requirement", "Requisito"), b("How the Home Advisor does it", "Como o Home Advisor faz"), "Status"], fit)))
    o.append(KS.section(b))

    # 9 open
    o.append('<section id="open"><h2>%s</h2><div class="grid g3">' % b("What is still open", "O que ainda falta"))
    for t, d in [(b("Business value", "Valor de negócio"), b("Business Value Statement built on the KPIs above, consumption model (Flex Credits) and deployment plan.", "Business Value Statement a partir dos KPIs acima, modelo de consumo (Flex Credits) e plano de deploy.")),
                 (b("Proof", "Comprovação"), b("Full automated test run, accuracy on a 30-question golden set, latency target.", "Rodada completa de testes automáticos, precisão num conjunto de 30 perguntas, meta de latência.")),
                 (b("Store site", "Site da loja"), b("The chat and handoff work; next, a storefront with product and store images for the demo.", "O chat e o handoff funcionam; falta a vitrine com imagens dos produtos e da loja para a demo.")),
                 (b("Presentation", "Apresentação"), b("Equal parts for the four of us, final deck on the Capstone template, live rehearsals.", "Partes iguais para nós quatro, deck final no template do Capstone, ensaios ao vivo.")),
                 (b("Technical detail", "Detalhe técnico"), b('Architecture, deploy, tests and source code: <a href="Home_Advisor_Capstone_Guide_V6_PT.html" target="_blank" rel="noopener">guide (PT)</a> · <a href="Home_Advisor_Capstone_Guide_V6_EN.html" target="_blank" rel="noopener">guide (EN)</a>.',
                                                                 'Arquitetura, deploy, testes e código: <a href="Home_Advisor_Capstone_Guide_V6_PT.html" target="_blank" rel="noopener">guia (PT)</a> · <a href="Home_Advisor_Capstone_Guide_V6_EN.html" target="_blank" rel="noopener">guia (EN)</a>.')),
                 (b("Tasks and status", "Tarefas e status"), b('Owners, due dates and progress: <a href="index.html" target="_blank" rel="noopener">Project Hub</a> · <a href="https://github.com/users/LeandroHotmail/projects/1" target="_blank" rel="noopener">GitHub board</a>.',
                                                              'Responsáveis, prazos e andamento: <a href="index.html" target="_blank" rel="noopener">Project Hub</a> · <a href="https://github.com/users/LeandroHotmail/projects/1" target="_blank" rel="noopener">quadro no GitHub</a>.'))]:
        o.append('<div class="card"><h4>%s</h4><p>%s</p></div>' % (t, d))
    o.append('</div></section>')
    o.append('</main><footer>%s</footer><script>%s</script></body></html>' % (b("Home Advisor · Capstone use case · Team 1 · updated 2026-10-30 · fictional data", "Home Advisor · Caso de uso do Capstone · Time 1 · atualizado em 30/10/2026 · dados fictícios"), JS))
    return "".join(o)


if __name__ == "__main__":
    open(OUT, "w").write(page().replace(" & ", " &amp; "))
    print("wrote", OUT)
