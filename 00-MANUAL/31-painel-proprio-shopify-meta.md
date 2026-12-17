# 31 · Painel próprio Shopify + Meta (o que a Track Hunter faz, feito para a nossa operação)

Pergunta (17/12): se a Track Hunter não integra com Shopify, não seria melhor construir essas coisas **voltadas para Shopify**, pelo menos para análise e Meta Ads? **Sim.** É o que já começamos no [[29-lucro-por-anuncio]]; este capítulo fecha o que falta. Contexto da ferramenta: [[../04-MARKETING/ferramentas/trackhunter]].

## O que já temos × o que falta

| Peça | Estado |
|---|---|
| Lucro, hook, CTR, fadiga, teto e taxa de acerto por anúncio, **a partir da Meta** | pronto (`ferramentas/minerador/lucro_por_anuncio.py`), testado só com dados de exemplo |
| Lucro **a partir de pedidos reais da Shopify** (compras, receita, itens, reembolso por anúncio) | pronto no script (`--pedidos`), testado só com exemplo; falta o JSON real |
| Baixar os insights da Meta | `meta_insights.py` (falta o token da Meta) |
| Baixar os pedidos da Shopify | **falta**: app personalizado com permissão de leitura de pedidos (ver abaixo) ou exportar o CSV/JSON pelo painel |
| Ligar pedido ao anúncio | **falta na loja**: UTM dinâmico no anúncio |
| Transcrição de vídeo (hook/body/CTA) | opcional; Whisper local, ver [[30-criativos-com-ia]] |
| Relatório financeiro mensal (DRE) | feito à mão por enquanto: [[32-ponto-de-equilibrio]] |

## Passo 1: ligar o pedido ao anúncio (o mais importante)
Sem isto o painel só enxerga o que a Meta diz. No anúncio, em **Parâmetros de URL**, usar:

```
utm_source=fb&utm_medium=paid&utm_campaign={{campaign.name}}&utm_content={{ad.name}}&utm_term={{adset.name}}
```

Assim cada pedido da Shopify chega com o **nome do anúncio** (por isso o padrão `ADS###-OFERTA-ANGULO-FORMATO` do [[30-criativos-com-ia]]). Conferir com uma compra de teste: o pedido deve mostrar o `utm_content` na página de origem do pedido. Os nomes das macros `{{ad.name}}` etc. são da Meta; confirmar no Gerenciador na hora de criar [verificar].

## Passo 2: pedidos da Shopify
- **Sem código:** Pedidos → Exportar (CSV). Serve para o começo (poucos pedidos por dia).
- **Com código (depois):** criar um **app personalizado** no admin da Shopify (Configurações → Apps → Desenvolver apps) com acesso de **leitura de pedidos**, copiar o token para o `.env` (nunca no chat nem no repositório) e baixar `orders`. Atenção: a API REST de pedidos é considerada legada e o campo da página de origem muda de nome na GraphQL (`customerJourneySummary`); confirmar na documentação da Shopify antes de codar [verificar].
- Formato que o script lê hoje: `{"orders":[{"created_at","landing_site","total_price","line_items":[{"quantity"}],"refunds":[{"transactions":[{"amount"}]}]}]}` (exemplo em `ferramentas/minerador/fixtures/pedidos_shopify.json`).

## Passo 3: rodar

```bash
python3 ferramentas/minerador/lucro_por_anuncio.py --arquivo insights.json \
  --pedidos pedidos.json --custo-item 3.50 --frete 5.00 --taxa-pct 0.06 --taxa-fixa 0.30
```

Com `--pedidos`, **compras e receita vêm da Shopify** (o que realmente entrou), não da Meta, e o lucro desconta: custo por item, frete do fornecedor, reembolsos reais, taxa do gateway e o gasto do anúncio. Pedido sem `utm_content` não entra (venda orgânica ou direta fica de fora, de propósito).

Teste com os dados de exemplo (conta conferida à mão): o anúncio ADS001 teve 3 pedidos (receita 156,56; um reembolso de 63,33; custo 57,00; taxa 9,35) e gasto 135,00 → lucro **−108,12**.

## Limites (honestos)
- Pedidos sem UTM, vendas orgânicas e trocas de dispositivo não casam com anúncio: o painel subconta.
- O nome do anúncio é a chave: se o nome mudar no meio do teste, o histórico se parte.
- A taxa do gateway é estimada (6% + US$0,30 nos primeiros pedidos da HellCat, ver [[../06-MARCA/referencias/hellcatjewels/resultado-2026-12-17]]); trocar pela taxa real quando a Shopify Payments estiver ativa.
- Hook rate e fadiga dependem do token da Meta e de volume: com 1 pedido por semana não há o que ler.

## Quando vale a pena trocar pelo produto pronto
Quando houver integração oficial com Shopify na Track Hunter (perguntar a eles) **e** volume de vendas que justifique pagar a assinatura. Até lá, este painel + a planilha do [[32-ponto-de-equilibrio]] bastam e nos fazem entender a operação.
