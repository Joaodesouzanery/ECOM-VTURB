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
