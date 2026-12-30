# Primeira leitura do Meta Ads da HellCAT (17/12/2026)

Fonte: API da Meta, só leitura (`ads_read`), conta **Hellcat** act_1056633547374279. Moeda da conta: **R$**. Números da Meta (atribuição padrão: clique de 7 dias). **Dado**, salvo onde marcado como hipótese.

## Conclusão primeiro
- **Correção de 30/12:** o Meta conta mais carrinhos do que a Shopify. Ver [funil Shopify x Meta](funil-shopify-x-meta-2026-12-30.md).
- **Gargalo: carrinho → checkout.** De 308 adições ao carrinho, só 17 iniciaram o checkout (5,5%). O anúncio e a página de produto estão funcionando; a venda morre no carrinho.
- **Orçamento quase triplicou hoje.** Nova campanha "[CBO] [Teste de Países] [Ads 02]" (R$180/dia, começou 18/12 às 02h) + a WW (R$100/dia) = **R$280/dia**, contra os R$100/dia combinados (R$3.000/mês). Pergunta para os mentores.

## Últimos 7 dias (11 a 16/12)
| Dia | Gasto | Impressões | CTR | CPM | Cliques no link | Visitas à página | Carrinho | Checkout | Compras | Valor |
|---|---|---|---|---|---|---|---|---|---|---|
| 11/12 | R$61,51 | 11.216 | 2,28% | R$5,48 | 190 | 140 | 39 | 3 | 0 | — |
| 12/12 | R$139,48 | 19.070 | 2,49% | R$7,31 | 361 | 295 | 130 | 6 | 1 | R$433,89 |
| 13/12 | R$111,20 | 15.701 | 2,25% | R$7,08 | 252 | 202 | 65 | 3 | 0 | — |
| 14/12 | R$55,08 | 3.152 | 1,24% | R$17,47 | 25 | 21 | 3 | 0 | 0 | — |
| 15/12 | R$122,50 | 14.030 | 2,43% | R$8,73 | 199 | 124 | 28 | 1 | 0 | — |
| 16/12 | R$124,42 | 9.334 | 3,13% | R$13,33 | 172 | 119 | 43 | 4 | 1 | R$413,10 |
| **Total** | **R$614,19** | 72.503 | ~2,4% | ~R$8,50 | 1.199 | 901 | **308** | **17** | **2** | **R$846,99** |

- CPA (custo por compra): **~R$307**. ROAS: **~1,38**.
- Funil: visita → carrinho **34%** (muito alto), carrinho → checkout **5,5%** (muito baixo), checkout → compra 12%.
- A Shopify registrou 4 pedidos de 11 a 17/12 e a Meta atribuiu 2. Normal haver diferença (atribuição, pedidos orgânicos).

## Hipóteses para o carrinho → checkout (a testar, não confirmadas)
1. Choque no carrinho: preço total, moeda ou frete diferente do esperado.
2. A oferta "leve 2 grátis" adiciona itens automaticamente e infla o "carrinho", que não é intenção real de compra.
3. Algum problema técnico no botão de checkout ou no carrinho lateral (testar no celular).

## Estrutura de campanhas (17/12)
- **[CBO Teste] [Ads 01] [Estáticos] [WW]** — R$100/dia, desde 11/12, conjunto "[WW] [Aberto]".
- **[CBO] [Teste de Países] [Ads 02]** — R$180/dia, desde 18/12, 5 conjuntos: América do Norte; França e Sul da Europa; Inglês, Japão e Israel; Alemão e Benelux; Nórdicos e Leste (todos "Aberto", otimizando para compra).
- Anúncios AD1 a AD10. Nos 7 dias, AD2 gastou mais (R$189,58) e trouxe mais carrinhos (104) e 1 compra. AD8 trouxe 1 compra com R$7,46.

## Observação
A conta tem gasto desde 28/09/2026 (R$10.554, 54 compras no total). Parte disso é **anterior à HellCAT** (hipótese: conta usada antes pelos mentores). Não usar esse total como número da HellCAT.

## De onde veio cada pedido (cruzando Shopify × Meta, 18/12)
Pergunta do Aure: a Shopify mostrou 4 pedidos e a Meta 2. A diferença era a **data**: a leitura acima vai até 16/12 e o pedido de 17/12 ficou de fora. Incluindo 17/12 (gasto R$110,90), a Meta conta **3 compras**.

| Pedido | Data | País | Anéis | Valor | Origem (UTM da Shopify) | Meta contou? |
|---|---|---|---|---|---|---|
| #1001 | 12/12 | Letônia | 5 | US$75,31 | Anúncio **AD8**, Instagram Reels, entrou direto no Monolith Ring | Sim |
| #1002 | 13/12 | Eslováquia | 3 | US$43,10 | **Sem rastro** (sem visita registrada): orgânico, direto ou rastreio bloqueado | Não |
| #1003 | 16/12 | Israel | 5 | US$71,85 | Anúncio **AD2**, Instagram Feed | Sim |
| #1004 | 17/12 | Japão | 3 | US$41,98 | Anúncio **AD2**, Instagram Stories | Sim |

Leitura:
- **3 de 4 pedidos vieram dos anúncios.** Só o #1002 não tem origem; não dá para afirmar que foi orgânico (**hipótese**: o cliente pode ter visto o anúncio e voltado depois digitando o site, ou bloqueado cookies).
- Até 17/12: R$725 gastos, 3 compras pela Meta → **CPA ~R$242**. Contando os 4 pedidos da loja: ~R$181 por pedido.
- **AD2 vendeu 2 vezes** (Feed e Stories). AD8 vendeu 1 (Reels).
- **Ninguém comprou 1 anel só**: todos os pedidos foram de 3 ou 5 (as ofertas "leve grátis" funcionando).
- Todos de países diferentes (Letônia, Eslováquia, Israel, Japão), nenhum dos EUA.
- Como ver isso na Shopify: pedido > "Resumo da jornada do cliente" (origem e UTM).

## O que cada campanha quer (lido da API em 18/12)
**As duas têm objetivo de Vendas** (`OUTCOME_SALES`), otimizando para **Compra** no pixel. Não são campanhas de visualização, seguidores ou aquecimento: a Meta procura quem tem mais chance de **comprar**.

Termos:
- **CBO** (orçamento na campanha): o orçamento fica na campanha e a Meta divide sozinha entre os conjuntos, mandando mais dinheiro para o que converte mais barato.
- **[Aberto]**: sem interesses, 18 a 65 anos, homens e mulheres. O público quem escolhe é o algoritmo, guiado pelas compras.
- **Menor custo sem limite**: sem teto de lance (sem bid cap).

| Campanha | Orçamento | Para que serve | Conjuntos |
|---|---|---|---|
| [CBO Teste] [Ads 01] [Estáticos] [WW] | R$100/dia, desde 11/12 | **Testar criativos**: 10 anúncios estáticos (AD1–AD10) no mundo todo, para achar os que vendem | 1 conjunto "[WW] [Aberto]": mundo todo, menos 16 países (ex.: Índia, Brasil, Taiwan, Singapura, Romênia) |
| [CBO] [Teste de Países] [Ads 02] | R$180/dia, desde 18/12 | **Testar regiões**: criativos novos (CTV-21 a CTV-30, em pares) em 5 blocos de países, e a CBO mostra onde a venda sai mais barata. É o "afunilar" | América do Norte (EUA, Canadá); França e Sul da Europa (FR, IT, ES, PT, GR, MT); Inglês, Japão e Israel (GB, IE, AU, NZ, JP, IL); Alemão e Benelux (DE, AT, CH, NL, BE, LU); Nórdicos e Leste (15 países) |

Leitura: a 1ª campanha acha o **anúncio** vencedor; a 2ª acha a **região** vencedora. Depois o natural é escalar o par anúncio + região que vender mais barato. Isso responde em parte a pergunta nº 2 aos mentores ("como vão afunilar"). **Hipótese** sobre o próximo passo; confirmar com eles.

## Quem mexeu na conta em 17/12 à noite (registro de atividades, só leitura)
- 23h39 (SP): campanha "[CBO] [Teste de Países] [Ads 02]" criada.
- 23h46: a Meta aprovou os anúncios (é a notificação "Seus anúncios foram aprovados" que chegou ao Aure).
- 23h49–23h50: **Ian Lemos** (mentor) ativou os 5 conjuntos e os anúncios CTV-21+22 a CTV-29+30.
- Nenhuma ação do Aure nem do Claude na conta. Criar o app "HellCAT leitura" e a chave `ads_read` não gera anúncio nem notificação de aprovação.
- Dá para ver isso sempre: Gerenciador > menu ☰ > "Histórico de atividades" (ou pela API, campo `activities`).
