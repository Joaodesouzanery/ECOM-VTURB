# Registro de erros

Uma linha por erro. Revisar semanalmente (cap. [[27-80-20-da-operacao]]).

| Data | Fase | O que aconteceu | Causa | Custo | Correção | Prevenção | Status |
|---|---|---|---|---|---|---|---|
| 2026-12-12 | Checkout/pagamento | HellCat: 493 sessões, 1 pedido | em análise (preço efetivo? gateway? idioma?) | — | checklist de 10 itens (diagnostico-funil-2026-12-16) | checklist de checkout antes de anunciar | aberto |
| 2026-12-17 | Medição/atribuição | 3 vendas, 1 orgânica: CPA parecia R$180, real do anúncio R$271 | anúncios sem UTM; venda orgânica misturada | CPA mal lido | UTM dinâmico por anúncio (cap. 31) | marcar todo anúncio com `utm_content={{ad.name}}` | aberto |
| 2026-12-17 | Orçamento Meta | verba concentrada em criativos sem venda; o que vendeu quase não recebeu gasto | Meta distribui sem dados suficientes | gasto desperdiçado | cortar perdedores, subir variações do vencedor | teste de criativos em conjuntos separados; cap. 26 | em andamento |
