# 26 · Vendas que sobem, travam ou param (Meta Ads)

## A lógica (sim, em geral é assim)
A Meta otimiza para o evento escolhido (compra). Cada venda é um sinal que ensina o algoritmo quem compra; com mais sinais ele acha mais compradores e o CPA tende a cair e estabilizar. O período em que ele ainda está aprendendo é a **fase de aprendizado**; mudanças grandes (orçamento, público, criativos, evento) reiniciam esse aprendizado. Por isso o BaseX insiste: "evite mudanças drásticas… o que pode impactar negativamente a fase de aprendizado" (`02-BASEX/.../Facebook ads/Estrátegias/Manutenção/Manutenção.md`) e, mesmo no prejuízo, "evite cortes drásticos para não prejudicar a fase de aprendizado" (`.../Manutenção/Corretiva.md`).
O número oficial da Meta para sair do aprendizado (por volta de 50 eventos de otimização por semana por conjunto) é conhecimento geral, **não está nos cursos do repositório** [verificar em developers.facebook.com/docs ou na Central de Ajuda].

**Mas:** venda não garante mais venda. O algoritmo só amplia o que já funciona. Se o funil não converte, mais dados só confirmam que não converte.

## Se as vendas não vêm ou param: onde olhar (árvore)
| Sintoma | Provável causa | O que fazer | Fonte |
|---|---|---|---|
| Impressões caras, pouco clique (CTR baixo, CPM alto) | criativo/gancho fraco, público saturado | novos criativos; ver CPM | BaseX "08. CPM", [[05-formulas-e-metricas]] |
| Muito clique, poucas sessões | página lenta, link errado, pixel/tema quebrado | testar carregamento no celular, comparar cliques × sessões | — |
| Sessões, pouco carrinho (<10%) | oferta/preço/página de produto, idioma/moeda errados para o país | revisar preço efetivo, prova, foto | Grisi (ATC 10–30%), [[25-secoes-essenciais]] |
| Carrinho, pouco checkout (<30% do carrinho) | frete/preço final surpresa, desconto não aplica, falta confiança | compra de teste, mostrar preço final cedo | Grisi (IC 30–60%) |
| Checkout, sem compra | gateway, meio de pagamento do país, erro, 3-D Secure | testar pagamento por país, checar gateway | [[27-80-20-da-operacao]] |
| Vendia e caiu | fadiga do criativo (frequência alta), saturação, mudança brusca de orçamento, problema de conta ou pagamento | manutenção: girar criativos, controlar frequência, ajustes pequenos | BaseX Manutenção |
| Prejuízo forte em 1 dia/semana | variáveis ruins acumuladas | corretiva: cortar piores, reduzir orçamento sem extremos, limpar conta | BaseX Corretiva |

## Regras de decisão do curso (resumo)
- Orçamento inicial pelo **CPA ideal** (módulo Orçamento do BaseX; caixa de teste ≈ CPA × 12, cap. 05).
- Não julgar antes de gastar o suficiente; mudanças pequenas e uma variável por vez.
- Manter quem está dentro da meta; girar criativos antes de saturar; escalar só com funil 100% e CPA abaixo do máximo (gate, cap. 10).
- VTURB (Pedro Dairo e Saraiva, 2025-09): cuidado com limites de cobrança da conta (o limite diário dobra a cada 7 dias com suporte); conta e pagamento também travam entrega.

## Aplicado à HellCat (12/12)
493 sessões e 1 pedido: o problema **não** é o algoritmo ainda; é o funil (sessão → compra 0,2%). Primeiro: compra de teste em 2–3 países, conferir se o "grátis" aparece no carrinho, preço/moeda/idioma por país, gateway (Shopify Payments pendente), velocidade no celular. Depois julgar criativo.
Skill: `analista-metricas-meta`.
