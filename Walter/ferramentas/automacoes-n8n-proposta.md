# Automações (n8n): o que aproveitar na nossa operação (PROPOSTA para aprovação)

**Conclusão primeiro:** das 23 automações (a–w), **só ~8 servem para nós, e nenhuma precisa estar pronta hoje**. Com ~R$100/dia de anúncio e poucos pedidos por semana, a automação que mais paga agora é a **leitura diária de números** (Meta + Shopify → relatório e alertas), que é a ideia do "agente das 6h" (`05-GUSTAVO`/`04-MARKETING/casos`) e que já temos em scripts. As de pedido, suporte e carrinho valem quando o volume subir. As de Odoo, PIM, COD da Índia e raspagem de site **não** se aplicam. Nada foi instalado: depende da sua aprovação (seção 6).

Data: 18/12/2026. Fonte: textos colados pelo usuário (descrições de templates da comunidade n8n; não testei nenhum). Cruzei com a operação em `00-contexto/projeto.md` e `00-contexto/divisao-de-tarefas-time-de-3.md`.

## 1. Nossa operação (o que precisa ser automatizado)
Loja Shopify HellCAT (USD, venda global), fornecedor via Ella (app dela ou DSers), anúncios Meta tocados com os mentores, 3 pessoas, ~41 produtos, poucos pedidos. As dores reais, em ordem:
1. Ler o número todo dia (Meta + Shopify) e separar venda do anúncio de venda orgânica.
2. Saber a hora de **cortar/manter/escalar** (regras do cap. 26 e da skill `analista-metricas-meta`).
3. Processar pedido no fornecedor, achar o rastreio e avisar o cliente (prazo de 9–14 dias gera "cadê meu pedido?").
4. Reembolso, chargeback e suporte sem estourar as metas (reembolso < 5%, chargeback < 2%).
5. Banco de criativos e a taxa de acerto por criativo (`00-MANUAL/29`).

## 2. Triagem das 23 (a–w)
| # | Automação | Serve? | Por quê / o que aproveitar |
|---|---|---|---|
| a | UnoPim → Shopify + Sheets/Slack/Jira | Não | Não usamos PIM. **Ideia útil:** regra de "produto pronto para publicar" (nome, descrição, preço, status) em um lugar só, com aviso do que falta |
| b | Produto novo → blog SEO (Perplexity + Gemini) | Depois | Tráfego pago é a fonte hoje; SEO só com marca estabelecida. Risco de texto genérico |
| c | Fotos de estúdio/modelo com IA (Dreem) | Depois, com cuidado | Já fazemos foto com Claude + Magnific. Imagem tem de representar o produto real (devolução e regra legal) |
| d | Cliente novo Shopify → Odoo + e-mail/SMS/WhatsApp/Telegram | Não | Sem Odoo; mensagem por SMS/WhatsApp exige consentimento. **Ideia:** alerta de cliente VIP/alto valor no canal do time |
| e | Foto → anúncio de produto com GPT-4o (UploadToURL) | Não | Cadastro de produto vem da planilha da Ella; 41 produtos. Título/SEO pode ser feito pelo Claude em lote |
| f | Carrinho abandonado multicanal + Facebook Custom Audience | **Fase 2** | Começar só por e-mail; SMS/WhatsApp só com consentimento; retargeting já existe na Meta. A Shopify tem e-mail de checkout abandonado nativo [verificar antes de montar o nosso] |
| g | Raspar site e importar produtos com variantes (BrowserAct) | Não | Copiar catálogo de terceiro: direitos autorais e nossas regras anti-cópia. Sem necessidade |
| h | Consultar pedidos da Shopify por bot do Telegram | **Fase 1** | Time pequeno: ver pedidos abertos no celular, sem abrir o admin. Alternativa: canal do Slack/Telegram só de alertas |
| i | Carrinho abandonado (e-mail, 1 h) | **Fase 2** | Versão simples da (f) |
| j | Agregador de avaliações Trustpilot/Google/Facebook → Sheets | **Fase 3** | Só quando houver avaliações reais. Útil para responder reviews e provar prova social **real** |
| k | Marcar pedido como "fulfilled" automático | Adaptar | Não despachamos nós. O equivalente é **ler o rastreio do fornecedor e gravar no pedido** (cria o e-mail de envio ao cliente). Depende do que a Ella/DSers entregam [verificar] |
| l, m, n | Shopify ↔ Odoo (contatos, produtos, clientes) | Não | Sem Odoo |
| o | Carrinho abandonado (Gmail + Sheets + Twilio) | **Fase 2** | Versão simples com log em planilha |
| p | Triagem de WISMO e abuso de reembolso (Gmail, Slack, OpenAI) | **Fase 2 (alto valor)** | Melhor ideia para dropship: "cadê meu pedido" é o maior volume; rascunhos de resposta, regra de reembolso automático até X dólares, alerta de atraso (4 e 8 dias), resumo semanal. **Reembolso grande sempre com aprovação humana** |
| q | Tradução de produto com Gemini + aprovação no Slack | Depois | Site em 8 idiomas; a Shopify tem tradução própria. Revisão humana nas línguas dos mercados fortes |
| r | Alerta de estoque baixo com ponto de reposição | Adaptar | Sem estoque próprio. **Ideia:** checar semanalmente se o fornecedor ainda tem os produtos que vendem e o custo/prazo mudou |
| s | Proteger webhooks (HMAC + idempotência) | Quando criarmos webhooks | É segurança básica: todo webhook nosso valida assinatura e ignora duplicado |
| t | Atualizações de pedido por WhatsApp + enquete de feedback | Depois | Bom para reduzir WISMO e pedir avaliação; exige consentimento e API oficial do WhatsApp |
| u | Risco de COD (pagamento na entrega) na Índia | Não | Não vendemos COD |
| v | Carrinho abandonado com OpenAI + SMTP + Data Table | **Fase 2** | Textos por idioma automático: útil num site global; respeitar consentimento |
| w | Relatório de estoque parado + preço | Adaptar | **Ideia:** relatório semanal de **produtos e criativos parados** (gasto sem venda, dias sem vender) com sugestão de ação |

## 3. As automações que de fato propomos (com a nossa cara)
### Fase 1 (assim que aprovar; baixo custo, só leitura)
| ID | Nome | O que faz | Padrão aproveitado | Dono | Entrega |
|---|---|---|---|---|---|
| N1 | **Relatório diário** | Todo dia cedo lê Meta (insights por anúncio) e Shopify (pedidos por UTM), calcula CPA, lucro e funil e grava numa planilha + resumo no canal do time | r, w (agenda + Sheets + Slack), agente das 6h | A | `lucro_por_anuncio.py` + planilha |
| N2 | **Alerta de regra** | Dispara aviso se: criativo gastou ≥ limite sem venda, CPA > máximo, frequência subiu e CTR caiu, anúncio reprovado, conta com limite de cobrança | r, p (alerta de atraso) | A | regras do cap. 26 e do Meta Ads (doc 2) |
| N3 | **Pedido novo no canal** | Aviso de pedido, país, valor, anúncio de origem; botão/comando para ver pedidos abertos | h, d | C | n8n + Shopify |
| N4 | **Livro de pedidos** | Planilha com pedido, nº no fornecedor, rastreio, status, data prometida | p, t | C | Sheets |
| N5 | **Alerta de erro** | Qualquer automação que falha avisa o canal | q, t | todos | n8n |
> **Regra de ouro:** as automações de Meta Ads só **leem**. Nenhuma altera orçamento ou desliga campanha: o combinado com os mentores é não mexer sem alinhar.

### Fase 2 (quando houver ~5+ pedidos por dia)
| ID | Nome | O que faz | Dono |
|---|---|---|---|
| N6 | **WISMO**: "cadê meu pedido?" | Casa e-mail do cliente com o pedido e o rastreio; Claude redige a resposta com fatos; vira rascunho (não envia sozinho no começo); alerta de atraso aos 4 e 8 dias | C |
| N7 | **Reembolso com regra** | Pedido pequeno e cliente sem histórico: rascunho de reembolso/oferta (escada 30%/50%/reenvio do `suporte-cliente`); acima do limite ou com risco: **aprovação humana** | C |
| N8 | **Carrinho abandonado (e-mail)** | 1 h e 24 h, texto no idioma do cliente, sem inventar escassez; só para quem aceitou receber | B (texto) + C (config) |
| N9 | **Pedido de avaliação real** | Após entrega confirmada, e-mail pedindo avaliação (e foto, "Worn by the pack", com autorização) | B |
| N10 | **Prova para chargeback** | Quando abrir disputa, junta pedido, rastreio, entregas e políticas aceitas em um PDF/rascunho | C |

### Fase 3 (depois que validar criativo/país e tiver volume)
Tradução assistida (q), avisos por WhatsApp (t), agregador de avaliações (j), blog/SEO (b), fotos IA (c), relatório de produtos/criativos parados (w).

## 4. Riscos e regras
- **Dados de cliente:** nome, e-mail e endereço vão para n8n, planilha e Slack. Nada disso entra no repositório (`REGRAS.md`). Pedir só o necessário; confirmar com o contador/jurídico as regras de LGPD/GDPR [verificar].
- **Mensagem de marketing por SMS/WhatsApp/e-mail:** só com consentimento e opção de sair (EUA, UE e Brasil têm regras próprias) [verificar].
- **Tokens e chaves:** só nas credenciais do n8n, nunca no repositório, no chat ou em planilha.
- **IA decide, humano aprova** em dinheiro (reembolso acima do limite), em comunicação delicada (disputa) e em tudo que altera a conta de anúncios.
- **Testar em loja/planilha de teste** antes de ligar na real; começar em modo "só avisa".
- **Templates da comunidade** são ponto de partida, não produto pronto: revisar o JSON, não instalar nó da comunidade sem checar a origem.
- Itens de segurança: webhook com assinatura (s); credenciais com o menor acesso possível (somente leitura quando der).

## 5. Infraestrutura (decisão pendente)
- **n8n na nuvem × hospedado por nós:** nós da comunidade só rodam em instalação própria (como diz a descrição de (a)/(g)/(t)). A maioria das Fases 1 e 2 usa nós padrão (Shopify, Sheets, Slack, Gmail, HTTP) e roda em qualquer um. Preço e limites do n8n Cloud: **[verificar no site do n8n]**.
- **Alternativa mais simples para a Fase 1:** rodar os scripts do repositório (`lucro_por_anuncio.py`, `meta_insights.py`) por agendamento e mandar o resumo ao canal; o n8n entra quando precisar de mais integrações.
- Quem cuida da instalação: um dono técnico (sugestão: A, por causa dos dados) com B e C como usuários.

## 6. O que preciso que você aprove
1. Fase 1 inclui só N1 a N5? (sim / ajustar)
2. Canal do time: Slack ou Telegram?
3. n8n na nuvem, hospedado por nós ou só scripts agendados no começo?
4. Quais da Fase 2 você quer desenhar primeiro (sugestão: N6 WISMO e N7 reembolso)?
5. Dono de cada automação (sugestão na tabela).
Depois da aprovação, transformo cada uma em rotina (`Walter/00-contexto/processos-e-papeis-detalhado.md`) e em passo a passo de montagem.

---
# Revisão de 18/12/2026 (a pedido): o que dá para adaptar do que eu tinha descartado + segundo lote

## 7. Revisão do que eu tinha descartado (Odoo, PIM, COD, raspagem, listagem por foto)
Você tem razão: mesmo sem usar a ferramenta, **a lógica** de várias delas serve. O que muda é trocar Odoo/PIM por **planilha-mestre**, a Índia por nossos países e a raspagem por dados públicos permitidos.

| Origem | O que aproveitar, adaptado para nós | Vira | Valor | Quando |
|---|---|---|---|---|
| **l, m, n, U** (Shopify ↔ Odoo: contato, produto, cliente, pedido de venda) | A lógica de **achar por chave única e não duplicar** (e-mail do cliente, SKU do produto) e de gravar o **pedido com custo e referência do fornecedor**. Odoo = "ERP"; o nosso ERP mínimo é uma planilha | **Livro de pedidos** (já N4) com: pedido, SKU, custo real, nº no fornecedor, rastreio, margem do pedido. E **mapa de produtos** (SKU Shopify ↔ SKU Ella ↔ ID no DSers/AliExpress ↔ custo ↔ peso) | Alto: sem isso o CPA máximo por país e o break-even ficam no achismo | Fase 1/2 |
| **a** (PIM → Shopify com regra "produto pronto" + chamado do que falta) | **Fonte única do catálogo** + regra de "pronto para publicar" (nome, descrição, preço, foto, peso, custo) e lista automática do que falta, em vez de Jira (usar Slack/planilha) | **N14: catálogo mestre**: a planilha da Ella vira a fonte; só vai à Shopify o que passa na regra | Alto em F2/F4 (41 produtos agora; cresce) | Fase 2 |
| **d** (cliente novo → boas-vindas e alerta) | Marcar cliente novo × recorrente × alto valor **na Shopify** (tags) para alimentar públicos de remarketing e para o nosso alerta de VIP | Tag automática por pedido (1º pedido, 2+ pedidos, ≥ US$X) + alerta no canal | Médio (prepara recompra/CRM) | Fase 2 |
| **u, J, P** (risco de pedido COD) | Não vendemos COD, mas a ideia de **pontuar o risco de um pedido e segurar antes de comprar do fornecedor** serve: janela curta de espera (ex.: 12–24 h) em que checamos **endereço** (formato por país, apartamento/CEP faltando, IA para validar), **país × IP × e-mail**, cliente com disputa antes. Evita reenvio, devolução e chargeback. **Modo "só avisa" (shadow) primeiro**, depois "segura" | **N15: checagem de pedido antes de pagar o fornecedor** | Alto à medida que o volume sobe; endereço ruim é causa de WISMO | Fase 2 |
| **g** (raspar site e importar com variantes e fotos) | **Não** copiar catálogo alheio. Dois usos legítimos: (1) **importar nosso catálogo da Ella** com variantes (tamanhos de anel) e fotos em lote; a própria Shopify tem importação por planilha; (2) **monitor de ofertas de concorrentes**: semanalmente, com dados públicos (`/products.json`) e a Ad Library oficial, registrar preço, oferta e anúncios novos no nosso catálogo de ofertas (já temos `shopify_loja.py` e `meta_adlib.py`) [verificar termos de uso de cada site] | **N13: monitor de ofertas** (agenda + scripts) | Médio-alto: "sempre olhar as ofertas" é regra do projeto | Fase 1/2 |
| **e** (foto → listagem com GPT-4o) | Gerar em **lote** título, descrição, alt text, SEO e tradução para os produtos, **em rascunho**, com nota de confiança e revisão humana. Também: usar visão para **descrever o criativo vencedor** e alimentar o briefing de variações (cap. 30) | **N17: textos de produto em lote** e **N18: briefing a partir do criativo vencedor** | Médio (poupa horas; cuidado com claims) | Fase 2/3 |

## 8. Segundo lote (24 automações; chamo de L2-a ... L2-x para não confundir)
| # | Automação | Serve? | O que aproveitar / por quê |
|---|---|---|---|
| L2-a | Confirmação de pedido e envio por WhatsApp (SyncMate) | Fase 3 | Reduz "cadê meu pedido?". Mensagem de pedido/envio é transacional, mas precisa de número válido e consentimento/regras da API oficial [verificar]. Começar por e-mail |
| L2-b | Comissão de creators com código de desconto e extrato em PDF | Fase 3 | **Código único por creator** liga venda ao creator (útil para "Worn by the pack"); planilha de comissão simples antes do PDF. Imposto (TDS) é da Índia: ignorar |
| L2-c | Nota fiscal GST/e-way bill da Índia | Não | Só a ideia: **registro fiscal por pedido** (país, valor, imposto cobrado) para o contador (OSS/imposto): **N12** |
| L2-d | Triagem de reembolso/fraude (formulário, verifica pedido, checa foto, Gemini, Jira) | **Fase 2** | **Formulário de reembolso** com número do pedido + e-mail (só abre se baterem) + foto; IA classifica e sugere; humano decide. Sem Jira/Klaviyo: **N11** |
| L2-e | Pedido Shopify → fatura no Xero | Depois | Só quando a LLC/contador definirem o sistema contábil. Por ora, planilha + DRE |
| L2-f | Postar produtos no Pinterest e Instagram (SocialRobot) | Fase 3 | Pinterest pode ser canal grátis para joia (visual escuro) [hipótese]. Usar ferramenta oficial de agendamento; evitar automação que fira regra do Instagram |
| L2-g | Lista de espera "avise quando voltar" | Fase 3 | Não temos estoque, mas serve para peça que o fornecedor esgotou e volta |
| L2-h | Auditoria de dados do produto (JSON-LD, preço/disponibilidade) + reescrita com checagem de claims | Fase 3 | Evita divergência de preço/estoque entre página e Shopify (reprovação no Merchant Center). **Padrão ótimo:** reescrita da IA **rejeitada por código** se inventar número ou afirmação; usar na revisão de claims (B9) |
| L2-i | Triagem de devolução (RMA) com classificação do motivo | Fase 2 | **Classificar o motivo** (defeito, tamanho, atraso, mudou de ideia) em planilha: dá base para negociar com a Ella e reduzir reembolso. Junta com N7/N11 |
| L2-J | Risco COD com Shiprocket | Não | Já coberto em **N15** |
| L2-K | Vídeo de anúncio animando a foto do produto (Sisif) | Fase 3 | Teste de criativo curto; produto real e sem enganar; vídeos feitos de uma foto só tendem a ser genéricos |
| L2-L | Alerta de pedido B2B/atacado | Não | Já temos alerta de valor alto (N3) |
| L2-M | Vídeo vertical de produto com Veo → TikTok/Reels/Shorts | Fase 3 | Conteúdo orgânico de volume (B). Custo/billing do Veo [verificar]; rotular IA quando exigido |
| L2-N | **Regra de preço riscado da UE (menor preço dos últimos 30 dias)** | **Fase 2, se usarmos preço riscado** | Se a loja mostrar "de US$X por US$Y" para clientes da UE, o preço de referência é o menor dos últimos 30 dias (diretiva Omnibus) [verificar texto oficial e se vale para nós]. A Shopify não guarda histórico: a automação guarda e avisa. **N16**. Hoje a HellCAT usa preço único (US$29,90): então é só regra de "não riscar preço sem checar" |
| L2-O | Detectar produto recolhido (CPSC/FDA) | Fase 3 | Anel de metal pode ter recall por chumbo/cádmio; checagem trimestral manual no começo; automação depois. Junta com conformidade de joalheria do fornecedor |
| L2-P | Confirmar COD por WhatsApp + Shiprocket | Não | Índia |
| L2-Q | Postar produtos no Pinterest (PinBridge) | Fase 3 | Igual a L2-f; chave de idempotência (1 pin por produto) é boa prática |
| L2-R | Alerta de estoque baixo por e-mail | Não | Sem estoque; adaptação: checar disponibilidade do fornecedor |
| L2-S | Blog SEO com WordPress | Não agora | Igual a (b) |
| L2-T | Auditoria de imagens (peso, formato, dimensão) | Fase 2 simples | Imagem pesada deixa o site lento (conversão e custo do clique). Primeiro checar à mão com PageSpeed; automação só se o catálogo crescer |
| L2-U | Pedido pago → Odoo | Não | Lógica já aproveitada em §7 |
| L2-V | Confirmação de pedido com Claude + **uma** sugestão de upsell, sem escassez falsa | Fase 2/3 | **Upsell pós-compra** (do pack de 3 para o de 5; "Buy 2 Get 3") é alavanca de ticket (F0). Regras boas: **nunca inventar data de entrega nem rastreio**, sem desconto agressivo. A Shopify já manda confirmação própria; começar com texto fixo e testar |
| L2-W | Variações de anúncio a partir da URL do produto (Canvora) | Fase 2 teste | Gera formatos (quadrado, story) para testar mais criativos: testar numa semana contra os nossos; sempre revisar fidelidade do produto |
| L2-X | Foto personalizada de upsell com Dreem | Não | Feito para roupa (modelo vestindo peças) |

## 9. Lista atualizada (para você aprovar)
**Fase 1:** N1 relatório diário · N2 alertas de regra · N3 pedido novo no canal (+ alerta de valor alto) · N4 **livro de pedidos + mapa de produtos** · N5 alerta de erro · **N13 monitor de ofertas de concorrentes**.
**Fase 2:** N6 WISMO · N7 reembolso com regra · **N11 formulário de reembolso + classificação do motivo** · N8 carrinho abandonado por e-mail · N9 pedido de avaliação real · N10 prova para chargeback · **N12 registro fiscal por pedido** · **N14 catálogo mestre e "produto pronto"** · **N15 checagem de pedido antes de pagar o fornecedor** · **N16 regra de preço riscado (se usarmos)** · N17 textos de produto em lote.
**Fase 3:** WhatsApp (L2-a), comissão de creators (L2-b), Pinterest (L2-f/Q), vídeos IA (L2-K/M), N18 briefing a partir do criativo vencedor, auditoria de dados do produto (L2-h), recalls (L2-O), lista de espera (L2-g), tradução (q).
**Ainda descartadas:** UnoPim, Odoo (como ferramenta), GST/COD/Índia, raspagem de concorrente, Dreem para upsell, estoque baixo.

## 10. Padrões bons que valem em qualquer automação nossa
1. **Modo "só avisa" antes de agir** (shadow), depois agir.
2. **Regra de decisão em um único lugar** (limites, valores, prazos) para mudar sem mexer no fluxo.
3. **Idempotência**: o mesmo evento duas vezes não gera duas ações.
4. **Rascunho + aprovação humana** para tudo que gasta dinheiro ou fala com cliente em situação delicada.
5. **Checagem de claims por código** na saída da IA (rejeitar número ou afirmação que não está nos dados).
6. **Sempre registrar** (planilha/livro) e **sempre avisar quando falha**.

## 11. Sobre aprovação e repositório
Como o projeto é seu, **o que você aprovar eu já coloco direto**, sem passar por PR; a regra de PR do `REGRAS.md` vale para os outros sócios. (Atualizado em 18/12: `REGRAS.md` e `CLAUDE.md` agora dizem que o Nery aprova e que o Aure e os demais sócios abrem PR.) Versão organizada por cartão e por etapa: pasta `automacao/` na raiz.
