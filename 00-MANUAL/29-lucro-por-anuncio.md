# 29 · Lucro por anúncio (nossa versão mínima)

O Gerenciador mostra o que o pixel contou; o lucro real desconta custo, taxas e reembolso. Ideia vista na Track Hunter ([[../04-MARKETING/ferramentas/trackhunter]]).

## Métricas (definições)
- **Hook rate** = visualizações de 3 s ÷ impressões (vídeo). **CTR** = cliques no link ÷ impressões.
- **Lucro estimado** = receita × (1 − reembolso) − compras × (custo + taxa fixa) − receita × taxa % − gasto.
- **Dias seguidos no lucro**, **fadiga** (CTR caiu 20%+ em 3 dias com frequência subindo), **teto** (maior gasto diário que ainda deu lucro).
- **Taxa de acerto** = anúncios com lucro ÷ anúncios testados; **vida útil** = dias que um vencedor fica no lucro. Com esses dois números se calcula quantos criativos produzir por semana.

## Como rodar
```bash
python3 ferramentas/minerador/lucro_por_anuncio.py --fixture
```
Com dados reais: baixar insights no nível de anúncio, por dia (`meta_insights.py`, precisa `META_ACCESS_TOKEN`), salvar em JSON e rodar com `--arquivo arquivo.json --ticket 29.90 --custo <custo do pack>`. Premissas padrão: taxa 5,4% + 0,30 (pedido real de 12/12) e reembolso 5%.

## Limites
Compras e receita vêm do pixel (atribuição da Meta), não dos pedidos reais; custo é premissa. Próximo passo: cruzar com pedidos da Shopify por UTM.


## Com pedidos reais da Shopify
O script aceita `--pedidos pedidos.json` e passa a usar compras/receita da Shopify por `utm_content`. Passo a passo e limites em [[31-painel-proprio-shopify-meta]].
