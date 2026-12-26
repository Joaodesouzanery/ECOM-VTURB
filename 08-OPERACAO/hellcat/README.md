# Hellcat · acompanhamento de CPA e resultado

Loja: hellcatjewels.com (anéis góticos, operada com a Maximeta). Este diretório guarda os números da operação por data, para acompanhar a evolução.

| Arquivo | O que é | Quem edita |
|---|---|---|
| `premissas.json` | câmbio, custo do anel, frete, taxas, ofertas e as réguas | à mão, quando um número mudar |
| `vendas.csv` | 1 linha por pedido (data, origem anúncio/orgânico, nº de anéis, valor em US$) | à mão ou export da Shopify |
| `anuncios.csv` | 1 linha por dia ou período do Meta Ads (gasto, cliques, ATC, IC, compras) | à mão hoje; pela API depois |
| `painel.md` | resultado calculado | **gerado**, não editar |

## Como atualizar (2 minutos)
1. Some uma linha em `vendas.csv` para cada pedido novo e uma em `anuncios.csv` para o dia (ou período) novo.
2. Rode `python ferramentas/hellcat_painel.py` na raiz do repositório. Ele refaz o `painel.md`.
3. Quando tiver o custo real dos anéis e do frete (DSers/Sanyu), troque em `premissas.json` e tire o item de `estimativas_pendentes`.

Quando o acesso ao Meta Ads sair: `ferramentas/minerador/meta_insights.py act_<conta> --nivel campaign` já lê gasto, cliques, ATC e compras pela API. O próximo passo é ele gravar direto uma linha em `anuncios.csv` (token só no `.env`, nunca no repositório).

## Regras usadas (o que a Maximeta passou em dez/2026, alinhado ao Grisi e ao BaseX)
- **CPA ideal = 25–30% do ticket.** CPA máximo = empate: ticket − anéis − frete − taxas.
- Frete sempre embutido no preço (a loja oferece frete grátis DHL; conferido no carrinho em 16/12).
- Shopify: só a taxa do gateway, **6% + US$0,30** por pedido. Sem taxa de checkout.
- Custo por **add to cart: 10–30%** do CPA ideal. Custo por **checkout iniciado: 30–60%** do CPA ideal.
- Conversão do checkout: mínimo de 25% (Grisi, Aula 1 de Precificação).
- Detalhes: `Comunidade Grisi - Aulas/01-precificacao/`, `02-BASEX/sistema/SistemaBaseX/03. Skills/57. Precificação Europa.md`, `00-MANUAL/07-produtos.md` §7.8.

## Análise de 16/12/2026 (primeira leitura)
**Medido:** ofertas no site (1 anel US$29,90; 3 por US$39,90; 5 por US$69,90; desconto aplicado certo no carrinho, frete grátis EUA e Alemanha). Anúncios desde 11/12 (vídeo do gerenciador): R$541,59 gastos, 13 checkouts iniciados (R$41,66 cada), 1 compra atribuída pela Meta (R$433,89), ROAS 0,80, CTR 1,4–4,3%, CPM médio R$8,13. 3 pedidos na loja: US$42 orgânico (3 anéis), ~US$76 e US$72 (5 anéis cada), os dois últimos vindos do anúncio.

**Estimado (pendente):** custo de US$3,50 por anel, US$5 de frete por pedido e US$1 = R$5,75. Cerca de 1.090 cliques (soma lida por anúncio). O custo por ATC (~R$2,04) estava com título cortado e ficou fora do painel até ter a contagem.

**Leitura:**
- CPA ideal: R$57–69 no pacote de 3 e R$100–121 no pacote de 5. CPA máximo: R$125 e R$247.
- CPA atual de ~R$271 (2 vendas do anúncio). Fica acima do ideal e um pouco acima do empate do pacote de 5. Só o anúncio deu −R$4. Somando a venda orgânica, o lucro foi de ~R$132.
- O topo do funil está saudável: clique a ~R$0,50 e checkout iniciado a R$41,66, dentro da régua. O gargalo é **do checkout em diante**. Pela Meta, 1 de 13 comprou (7,7%). Pela loja, 2 de 13 (15%). O mínimo é 25%. Próximo passo: compra de teste e olhar os checkouts abandonados no admin.
- O painel usa as vendas da loja marcadas como "anuncio". Por isso a conversão do checkout aparece como 2/13, e não como o 1/13 da Meta.
