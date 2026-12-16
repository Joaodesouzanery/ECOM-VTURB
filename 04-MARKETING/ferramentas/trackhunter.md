# Track Hunter (trackhunter.com.br) · análise (16/12/2026)
Produto do time do Gustavo Rosouza ([[../../05-GUSTAVO/README|05-GUSTAVO]]). Prints: `imagens/trackhunter/` (28–47). Site lido em 16/12/2026.

## O que faz
- **Ads Lab:** cada anúncio com vídeo, transcrição separada em Hook/Body/CTA (70–450 por mês conforme o plano), lucro, ROAS, CPA, CTR, hook rate, body rate, ticket médio, reembolso, chargeback, "dias no lucro", fadiga, **taxa de acerto** (anúncios que lucraram ÷ publicados; exemplo 33,1%) e **vida útil dos vencedores** (exemplo 19,6 dias).
- **Deep Scan:** diagnóstico por campanha (CPA × CPM, marcações de aumento de orçamento), teto de escala (maior gasto diário que ainda fechou no lucro).
- **Meta Ads:** 46 colunas e pausar/ativar/mudar orçamento no próprio painel.
- **Visão Financeira:** DRE mensal (faturamento, reembolso, chargeback, taxas de checkout, mídia, imposto, lucro, margem).
- **Pixel próprio + Conversions API:** envia PageView, Purchase e VideoProgress com e-mail, fbp/fbc, IP e valor real.
- **MCP** (integra com IA) no plano pago.

## Preço (página, 16/12/2026)
Basic R$177/mês com 750 vendas/mês (fundadores R$87/mês por 18 meses); faixas de 7.500 vendas R$697 até 40.000 vendas R$3.847; venda adicional R$0,12; transcrição extra R$0,55; sem fidelidade.

## Integrações
Checkouts e plataformas **de infoproduto brasileiras** (Hotmart, Kiwify, Eduzz/Monetizze, Payt, Ticto, Kirvano, Cakto, Hubla, Guru, PerfectPay, Lastlink, Digistore24, Whop…), Meta Ads, Google Ads, TikTok Ads e TikTok Shop. **Não há Shopify na lista** (verificado no HTML).

## Vale para nós agora?
**Não agora.**
1. A HellCat roda na Shopify, em dólar e para o mundo todo, e a ferramenta não lista integração com Shopify.
2. Com 1 pedido em 30 dias não há o que analisar por anúncio; o problema hoje é o funil ([[../../06-MARCA/referencias/hellcatjewels/diagnostico-funil-2026-12-16]]).
3. A Shopify já manda eventos para a Conversions API pelo app oficial Facebook & Instagram.
**Reavaliar quando:** houver Shopify na lista (perguntar na reunião deles) **e** ~10+ vendas/dia com 10+ criativos ativos. Lembrar: material de venda do próprio dono, números autodeclarados (R$30 milhões).

## O que fazemos nós (e ajuda a entender a operação)
`ferramentas/minerador/lucro_por_anuncio.py`: lucro estimado por anúncio dia a dia (ticket, custo, taxa, reembolso), CPA, hook rate, CTR, dias seguidos no lucro, fadiga, teto de gasto lucrativo e taxa de acerto. Ver [[../../00-MANUAL/29-lucro-por-anuncio]]. Falta: transcrição automática (Whisper local, opcional) e ler pedidos reais da Shopify (API Admin, precisa token).
