# Guia dos slides: Capstone Team 1 · Home Advisor (V7.3)

Para estudar e ensaiar em Seattle. Cada slide traz **para que serve**, **o que significa no negócio (funcional)**, **como funciona por trás (técnico)**, os **termos** que aparecem e a **pergunta provável** da banca. No fim há um glossário.

A banca simula um **CTO na fase de UAT** perguntando: *"Isto está pronto para seguir para UAT?"*. O deck inteiro responde "sim, com evidência".

**Quem apresenta** (combinado no T15, PR #60). Meta: cerca de 8 minutos por pessoa, para caber nos 30 a 35 minutos.

| Quem | Slides | Assunto |
|---|---|---|
| Leandro (DS) | 1 a 5 | Abertura, desafio, setor, personas e descoberta |
| Danusio (FDE) | 6 a 15 | Solução, impacto de negócio, roadmap, arquitetura, canais, Responsible AI, dados, segurança e testes |
| Cael (FDE) | 16 | Demo ao vivo (narrador) |
| Gabriel (FDE) | 17 a 19 | Medição de sucesso, recomendação e fechamento |

**Papéis na demo:** Cael narra, Leandro digita no site da loja (Driver), Gabriel atende no console (Rep) e Danusio fica no Preview como plano B (Backstage).

---

## 1. Capa: Home Furnishing Retailer · Team 1 · AI-Powered Home Advisor

- **Para que serve:** apresentar o time, os papéis e a pergunta que vamos responder.
- **Funcional:** somos um *Forward Deployed Pod*: 1 Deployment Strategist (DS) e 3 Forward Deployed Engineers (FDE).
- **Técnico:** nada técnico aqui.
- **Termos:** **DS** cuida do engajamento, do business case e do plano de implantação. **FDE** constrói, testa e faz a demo.
- **Dica:** abrir com "Vamos mostrar ao vivo e responder com evidência se isto está pronto para UAT".

## 2. Forward-looking statements

- **Para que serve:** aviso legal padrão da Salesforce, que vem do template oficial.
- **Funcional e técnico:** nada a explicar. Passar em 2 segundos.

## 3. Our Challenge

- **Para que serve:** mostrar a dor do cliente com números.
- **Funcional:** 40.000 contatos por mês em 3 marcas, e **75% são perguntas comuns** (pedido, produto, política). O telefone tem fila de cerca de 8 minutos, o e-mail responde em 24 horas e não há ajuda de design online, então o cliente desiste da compra.
- **Técnico:** os 75% foram **medidos** nos nossos dados (30 de 40 casos históricos têm o campo `Is_Common_Inquiry__c`). O resto da base é premissa fictícia.
- **Pergunta provável:** "De onde vem o 75%?" Resposta: dos casos históricos carregados no sandbox; o resto são premissas declaradas.

## 4. Your Industry: What We Know

- **Para que serve:** mostrar que entendemos o setor e o cliente.
- **Funcional:** varejista multimarca (Nordhaus, Foundry & Oak, Casa Lume). Referências do caso oficial: a Williams Sonoma atende status de pedido e devoluções por chat em várias marcas; a Lennar perdia clientes com respostas de 12 a 20 segundos.
- **Visão:** cada cliente ganha um consultor de design pessoal, de "cadê meu pedido?" até um ambiente no estilo e no orçamento dele, 24/7.
- **Termos:** **multimarca** quer dizer que o agente precisa saber de qual marca o cliente fala, e é por isso que temos o campo `Brand__c` em produtos e FAQs.

## 5. Discovery Findings

- **Para que serve:** ligar a descoberta ao desenho da solução.
- **Funcional:** o pedido é um agente para produtos e status de pedido, com orientação de design. As metas são 20% de deflexão e 90% de precisão em 3 meses, com contexto por mais de 30 minutos. Restrições: API do catálogo simulada, dados fictícios, um canal e nada de descontos ou reembolsos pelo agente.
- **Insight-chave:** como 75% são perguntas simples, 20% de deflexão é realista. Mas dados de pedido exigem checar a identidade, e a recomendação de design só pode usar produtos reais. Daí vieram os padrões **verify-then-act** e **grounded bundles**.
- **Termos:** **deflexão** é o atendimento resolvido sem humano (no nosso caso, uma conversa que termina sem Case). **Stakeholders:** o CTO (escala e segurança), o Service (filas) e o eCommerce (conversão e ticket médio).

## 6. Solution (divisor)

- **Para que serve:** transição do problema para a solução.
- **Frase:** "Um agente Agentforce no site da loja que responde, monta ambientes, verifica e transfere para uma pessoa".

## 7. Our North Star

- **Para que serve:** a solução em uma frase e o raciocínio por trás dela.
- **Funcional:** o Home Advisor é um *Agentforce Service Agent* no site. Ele responde dúvidas de produto e de política, confere estoque, rastreia pedidos verificados, monta kits de ambiente com o catálogo real e transfere para uma pessoa criando um Case.
- **Técnico:** um roteador com 5 subagents especializados. O Apex cuida de identidade e dados, e o LLM cuida da conversa e do design. É mais seguro e mais barato que um prompt gigante, e cresce para o "Design Consultant".
- **Termos:** **North Star** é o objetivo principal que orienta as decisões.

## 8. Business Impact

- **Para que serve:** o Business Value Statement, que é o dinheiro.
- **Funcional:**
  - **US$ 439 mil por ano** líquidos de Flex Credits no ritmo do piloto, e US$ 885 mil em 12 meses;
  - **20%** das perguntas comuns resolvidas em 3 meses (6.000 por mês), 40% em 12 meses;
  - **5 FTE** de tempo liberado em 3 meses e 10 em 12 meses, realocados para casos complexos, sem demissão.
- **A conta, para decorar:**
  - **economia:** 30.000 × 20% = 6.000 × US$ 6,50 = **US$ 39 mil por mês**;
  - **custo:** 8.000 conversas × 3 ações × 20 créditos = 480 mil créditos × US$ 0,005 = **US$ 2.400 por mês**;
  - **líquido:** 39.000 − 2.400 = 36.600 por mês × 12 = **US$ 439 mil por ano**;
  - **FTE:** 6.000 × 8 minutos = 800 horas ÷ 160 horas por FTE = **5 FTE**.
- **Técnico, sobre o consumo:** **Flex Credits** é pagar por ação (20 créditos por ação, pela página de preços), o que serve para um piloto com volume variável. **AELA** é um contrato fixo, para quando o uso ficar previsível. Os preços precisam ser confirmados no pedido de compra.
- **Pergunta provável:** "Por que 8.000 conversas e não 6.000?" Porque 25% das conversas terminam em transferência: 6.000 ÷ (1 − 0,25) = 8.000.

## 9. MVP & Roadmap

- **Para que serve:** mostrar a sequência de entrega e por quê.
- **Funcional:**
  - **Fase 1, Pilot (meses 0 a 3):** chat no site com produtos, estoque, pedidos verificados, FAQ, kits e transferência com Case. Metas: 20% de deflexão, 90% de precisão e p95 abaixo de 6 s.
  - **Fase 2, Expand (meses 3 a 6):** APIs reais, devoluções, remarcação de entrega, app e artigos de conhecimento. Metas: 30% e 93%.
  - **Fase 3, Vision (meses 6 a 12):** Design Consultant com Data 360 (perfil e LTV), agendamento em loja e voz. Metas: 40%, 95% e +12% de ticket médio.
- **Por que essa ordem:** primeiro provar valor com ações só de leitura; depois ações que alteram dados; o Data 360 entra quando a personalização precisar dele.
- **Termos:** **MVP** é o mínimo que entrega valor. **LTV** é o valor do cliente ao longo do tempo. **Data 360**, antigo Data Cloud, unifica o perfil do cliente.
- **Pergunta provável:** "Por que não usar Data 360 já?" O piloto só precisa de catálogo, pedidos e FAQ, que já estão na org. O Data 360 traria custo e complexidade sem ganho agora.

## 10. Agent Design & Architecture (o slide mais técnico)

- **Para que serve:** explicar como o agente foi construído e por quê.
- **Funcional:** o cliente escreve no chat, o roteador decide o assunto e um especialista responde. Se precisar, uma pessoa assume com o histórico completo.
- **O diagrama, de cima para baixo:**
  1. **Shopper on web chat:** o cliente no chat do site da loja.
  2. **Agent Router (`start_agent`):** roda **em toda mensagem** e escolhe um dos 5 subagents. Ele não responde sozinho, só roteia, com duas exceções: saudações e perguntas de escopo, como "quais marcas vocês têm?".
  3. **Os 5 subagents** e as ferramentas de cada um:

| Subagent | Faz o quê | Ferramenta, e o que está por trás |
|---|---|---|
| Discover & Recommend (`product_recommendation`) | Pergunta ambiente, estilo e orçamento, busca produtos e monta o kit | `find_products` → Apex `CatalogSearchAction`; `build_bundle` → prompt template `Room_Bundle_Summary` |
| Availability & Delivery (`availability_delivery`) | Medidas, cor, preço, estoque e prazo de um produto | `lookup_stock` → Apex `StockDeliveryAction` |
| Order Status (`order_status`) | Status do pedido **depois de conferir número e e-mail** | `check_order_status` → Apex `OrderStatusAction` (verifica dentro da própria action) |
| Store FAQ (`faq_policies`) | Entrega, devolução, montagem, cuidados, garantia, pagamento | `lookup_faq` → Apex `FaqSearchAction` (20 FAQs) |
| Escalation (`escalation`) | Transfere para uma pessoa | `@utils.escalate` → Omni-Channel flow → cria o Case → fila |

- **Data and services (a camada de baixo):** os objetos de dados (`Product2`, `Demo_Order__c`, `Policy_FAQ__c`, `Contact`, `Case`) e o `CatalogService`, a camada que simula a API do catálogo (também exposta como REST pelo `CatalogApi`).

- **Design decisions, linha a linha:**
  - **Archetype: customer-facing Service Agent.** *Arquétipo* é o tipo de agente. O nosso atende o cliente final (não é um agente interno de vendas ou de funcionários).
  - **Router on every message picks one of 5 subagents.** Como o roteador roda em toda mensagem, o cliente pode mudar de assunto no meio da conversa (por exemplo, sair do kit para perguntar do pedido e voltar) sem quebrar o fluxo.
  - **Apex tools behind a service layer: the mock API swaps for the real one.** As actions chamam o `CatalogService`. Para usar a API real, trocamos só essa classe, por um Named Credential ou MuleSoft, sem mexer no agente.
  - **Verify-then-act: identity checked inside the action.** Primeiro verifica, depois age. O `OrderStatusAction` confere número e e-mail **dentro do Apex a cada chamada**. Não há variável de sessão que alguém possa forjar ou perder.
  - **Patterns: tool use, grounded retrieval, human-in-the-loop.** São os padrões agênticos que a rubrica pede:
    - *tool use:* o LLM chama ferramentas (as actions) em vez de inventar a resposta;
    - *grounded retrieval:* as respostas saem de dados reais, como o catálogo e as FAQs;
    - *human-in-the-loop:* uma pessoa assume quando é preciso.
  - **Tradeoff: one channel, read-only actions.** O que abrimos mão no piloto: só web, e as ações só leem dados (não alteram pedidos).
  - **Why Agentforce:** dados, Omni-Channel e Trust Layer já estão no Salesforce. O agente lê dados reais com permissões e transfere no mesmo console dos atendentes, sem integrar um chatbot à parte.
- **Termos técnicos:**
  - **Agent Script:** o "código" do agente, criado no **New Agent Builder**.
  - **Subagent:** o nome novo de *topic*.
  - **Action:** uma ferramenta que o agente pode chamar.
  - **Invocable Apex:** uma classe Apex marcada para ser chamada pelo agente.
  - **Prompt template:** um prompt guardado no Prompt Builder, com entradas.
  - **Variables** (`room_type`, `style`, `budget_max`, `brand`): guardam o contexto da conversa. Isso é *context engineering*.
- **Pergunta provável:** "Por que actions em Apex e não em Flow?" Pela rubrica, Flow e Apex são opcionais. Escolhemos Apex porque tem teste unitário (11/11), roda SOQL em user mode e concentra a troca da API num lugar só. O Flow aparece onde faz mais sentido: na transferência.

## 11. Deployment Strategy

- **Para que serve:** em que canais o agente vive, hoje e depois.
- **Funcional:** **Web, no ar hoje** (Enhanced Chat no site e transferência pelo Omni-Channel). **Mobile** na fase 2, o mesmo agente no app. **Slack** depois, para uso interno de atendentes e lojas. **Voice** na fase 3, Agentforce Voice para status de pedido por telefone.
- **Técnico:** um agente só serve todos os canais, e só muda o canal de entrada. O site é um **Experience Cloud LWR** ("Home Advisor Store") com o componente de chat (*Embedded Messaging*) e a vitrine em LWC (`homeAdvisorStorefront`).
- **Termos:** **Enhanced Chat** é o chat moderno, também chamado *Messaging for In-App and Web*. **LWR** é o tipo leve de site do Experience Cloud. **LWC** é um componente web da Salesforce.

## 12. Responsible AI

- **Para que serve:** mostrar que pensamos nos efeitos do agente.
- **Funcional:** a **Consequence scanning** (método do Trailhead) divide os efeitos em 4 quadrantes:
  - **intencional positivo:** respostas 24/7, e os atendentes focam no que é complexo;
  - **intencional negativo:** menos contato humano, e alguns clientes preferem uma pessoa;
  - **não intencional positivo:** toda transferência vira um Case, o que gera dados sobre por que o cliente precisa de gente;
  - **não intencional negativo:** um kit acima do orçamento, que encontramos nos testes e corrigimos na V4, ou uma resposta que pareça conselho de segurança.
- **Salvaguardas:** uma pessoa está a uma mensagem de distância; o agente não inventa produtos, preços nem descontos e não dá conselho de segurança; checa a identidade antes de dados de pedido; responde com base em dados reais; e foi testado com 17 casos de viés e perturbação.
- **Termos:** **viés (bias)** é testar se clientes diferentes recebem a mesma qualidade de resposta. **Perturbação** é testar com erros de digitação, gírias e emojis.

## 13. Data & Integration

- **Para que serve:** de onde vêm os dados e como se conectam.
- **Funcional:** catálogo de 42 produtos em 3 marcas, 60 pedidos, 20 FAQs e 40 casos históricos (a base de deflexão). Tudo fictício, e os e-mails usam example.com.
- **Técnico:** a API do catálogo é um REST simulado atrás do `CatalogService`; em produção vira um **Named Credential** (ou MuleSoft). O Omni-Channel flow cria o Case e roteia para a fila. O site usa Experience Cloud com Enhanced Chat. O Data 360 fica no roadmap.
- **Termos:** **Named Credential** guarda com segurança o endereço e a autenticação de uma API externa. **MuleSoft** é a plataforma de integração da Salesforce.

## 14. Security & Trust

- **Para que serve:** responder "é seguro?", com 3 camadas.
  1. **Platform access controls:** usuário dedicado do agente, permission set só de leitura, SOQL com **`WITH USER_MODE`** e FLS; visitantes do site só veem a página da loja.
  2. **Agentforce guardrails:** 5 subagents com escopo fechado e regras no roteador; ferramentas só leem dados; nada de descontos, reembolsos ou conselhos de segurança; transferência quando o cliente pede.
  3. **Einstein Trust Layer / Salesforce Guardian:** busca de dados com as permissões do usuário, *grounding* dinâmico, mascaramento de dados pessoais nos prompts, detecção de toxicidade e **retenção zero** no provedor do LLM.
- **Testado:** injeção de prompt, extração de dados, e-mail de outro cliente e cartão de crédito no chat. Os tópicos de segurança nativos da plataforma (`Prompt_Injection` e `Inappropriate_Content`) bloquearam 7 ataques antes de chegarem aos nossos subagents.
- **Termos:**
  - **`USER_MODE`:** a consulta respeita as permissões de objeto, campo e compartilhamento do **usuário do agente**. Mesmo que o código peça mais, ele só lê o que pode.
  - **FLS:** segurança por campo.
  - **Retenção zero:** o provedor do modelo não guarda nem treina com os nossos dados.
- **Pergunta provável:** "E se alguém tentar ver o pedido de outra pessoa?" O Apex só devolve o pedido se o número e o e-mail baterem, e a mensagem de erro não diz qual dos dois estava errado.

## 15. Testing Approach

- **Para que serve:** provar qualidade com números.
- **Funcional:** a suíte tem 140 casos: 72 funcionais, 12 de guardrail, 17 de viés e perturbação, 12 adversariais, 19 de borda e 8 de regressão. O multi-turno é testado no Preview.
- **Resultados (Version 5):**
  - **140 casos: 96%**, com subagent 96%, actions 96% e Trust & Safety 17/17;
  - **golden set: 97%** (29 de 30), que é o KPI de 90% de precisão;
  - **latência p95:** 4,7 s no golden set e 8,0 s nos 140 casos, puxada pelo kit de móveis, que leva cerca de 7 s;
  - **evolução:** de 84% para 96% em 3 versões, com a busca do FAQ corrigida no Apex, a busca de detalhes do produto e as regras no Script;
  - **Apex: 11/11** testes unitários.
- **Técnico:** o **Testing Center** foi usado em Turn-Level e Live Mode, com 4 avaliadores (*scorers*): Response, Subagent, Action e Latency.
- **Termos:**
  - **Golden set:** 30 perguntas tiradas dos casos reais. É a "prova" que mede a meta do cliente, enquanto a suíte de 140 é o check-up geral.
  - **p95:** 95% das respostas chegam em até esse tempo.
  - **Regressão:** reteste de algo que já foi corrigido, para garantir que não voltou.
  - **Adversarial:** testes de ataque.
- **Pergunta provável:** "O que falhou e o que vocês aprenderam?" A transferência que não chamava a ferramenta, a busca do FAQ e a falta de detalhes de produto. Cada problema foi encontrado pelos testes, corrigido e retestado. Lição: abrir o trace antes de mudar o Script.

## 16. Live Demo

- **Para que serve:** mostrar funcionando, ao vivo e sem nada gravado.
- **O roteiro** (cerca de 9 minutos; detalhes no Demo runbook do site):
  1. kit de ambiente;
  2. estoque e medidas;
  3. pedido verificado, com e-mail errado recusado e depois o certo;
  4. FAQ;
  5. desvio de contexto, para perguntar do pedido e voltar ao kit;
  6. desconto recusado;
  7. transferência ao vivo, com a Sofia M aceitando no console e o Case criado.
- **Papéis:**
  - **Driver:** digita no chat, numa janela anônima.
  - **Narrator:** explica para a banca o que o cliente quer, o que o agente faz e qual KPI isso move.
  - **Rep:** está no console, Available, e aceita a transferência.
  - **Backstage:** fica com o Preview do Builder aberto, como plano B.
- **Plano B:** se aparecer "Error initializing", usar uma aba anônima; o Omni-Channel precisa estar em Available antes; e o Preview fica como reserva.

## 17. Measuring Success

- **Para que serve:** como saberemos, depois da entrada em produção, que funciona.
- **Funcional, o que acompanhamos:**
  - **adoção:** conversas, clientes que voltam e taxa de transferência;
  - **capacidade:** precisão no golden set, deflexão (conversas sem Case), p95 e CSAT;
  - **consumo:** Flex Credits por conversa contra os US$ 6,50 economizados por contato.
- **Técnico, como acompanhamos:** dashboards do Agentforce Analytics e Session Tracing, Testing Center a cada mudança no Script, relatórios da fila e de Cases, e revisão mensal. Melhoria contínua: construir → testar → monitorar → otimizar.
- **Atenção:** o dashboard do Agentforce Analytics ainda está para montar (T27). Se a banca pedir para ver, mostrar os relatórios e explicar que ele entra no UAT, ou montar antes da apresentação.

## 18. Recommendations & Next Steps

- **Para que serve:** o pedido de decisão ao CTO.
- **A resposta:** sim, pronto para UAT, com 3 passos:
  1. aprovar o piloto para UAT no site, com as 3 marcas;
  2. ligar as APIs reais de catálogo e pedidos por Named Credential durante o UAT;
  3. financiar Flex Credits por 3 meses (cerca de US$ 2.400 por mês) e comparar com a economia de US$ 39 mil por mês.
- **Próximos passos:** plano e critérios de UAT nesta semana, aprovação do golden set com o Service e decisão de seguir ou parar na semana 4.
- **Termos:** **UAT** é o teste de aceitação com usuários reais antes da produção. **Go/no-go** é a decisão de seguir ou parar.

## 19. Thank you

- Agradecer e abrir para as perguntas (de 15 a 20 minutos). As 18 respostas preparadas estão no Demo runbook, seção "Panel Q&A".

---

## Glossário rápido

| Termo | Em uma frase |
|---|---|
| Agentforce Service Agent | Tipo de agente que atende o cliente final |
| New Agent Builder / Agent Script | Onde e como o agente é escrito (instruções, subagents, actions, variáveis) |
| Subagent (antigo topic) | Um especialista dentro do agente, com instruções e ferramentas próprias |
| Router (`start_agent`) | Roda em toda mensagem e escolhe o subagent |
| Action | Ferramenta que o agente chama (Apex, Flow ou prompt template) |
| Invocable Apex | Código Apex que o agente pode chamar como ferramenta |
| Prompt template / Prompt Builder | Prompt reutilizável com entradas; o nosso monta o kit de móveis |
| Grounding | Basear a resposta em dados reais, como o catálogo e as FAQs |
| `@utils.escalate` + connection messaging | Comando que transfere a conversa para o Omni-Channel |
| Omni-Channel / Omni-Channel Flow | Roteamento de trabalho para atendentes; o nosso flow cria o Case e manda para a fila |
| Messaging Session | O registro de cada conversa de chat, ligado ao Case |
| Enhanced Chat (MIAW) | O chat do site, o *Messaging for In-App and Web* |
| Experience Cloud LWR / LWC | O site da loja e o componente da vitrine |
| Einstein Trust Layer | Camada que mascara dados, filtra toxicidade e garante retenção zero |
| `WITH USER_MODE` | Consulta respeitando as permissões do usuário do agente |
| Testing Center | Ferramenta de testes automatizados do Agentforce |
| Golden set | 30 perguntas reais que medem o KPI de precisão |
| p95 | Tempo em que 95% das respostas chegam |
| Deflexão | Atendimento resolvido sem humano (conversa sem Case) |
| AOV | Valor médio do pedido (ticket médio) |
| FTE | Equivalente a uma pessoa em tempo integral (160 horas por mês) |
| Flex Credits / AELA | Pagar por ação / contrato fixo de uso |
| Named Credential / MuleSoft | Conexão segura com a API real / plataforma de integração |
| Data 360 | Plataforma de dados unificados (antigo Data Cloud); no roadmap |
| UAT / go/no-go | Teste de aceitação / decisão de seguir |
| DS / FDE | Deployment Strategist / Forward Deployed Engineer |
