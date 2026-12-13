# Análise da mentoria Grisi: ideia → como executar

Fonte: [[notas-mentoria]] (relato) e [[lojas-mapeadas]]. Nada foi verificado por nós; onde há divergência com o repositório, está marcada.

## 1. Ideias e execução
| # | Ideia | Como executar (nós) | Ferramenta | Divergência/risco |
|---|---|---|---|---|
| 1 | Minerar **ofertas**, não produtos | Gerar lista multilíngue de termos de oferta (buy 1 get 2, 2+1, BOGO, 3 für 2, pack of 3...); buscar na Ad Library; agrupar por loja | `meta_adlib.py --termos-oferta` (novo), [[../00-MANUAL/21-contexto-para-mineracao-com-ia]] | A busca por texto só acha anúncios com o termo no texto; precisa token Meta |
| 2 | Filtro 50–100 anúncios | Manter lojas nessa faixa; guardar contagem e data | `--min-ads/--max-ads` (novo) | **Coincide com o BaseX:** a skill 136 filtra lojas com 50–200 anúncios ativos, preço mediano 49–79, coleção ≥20 produtos e oferta com contexto. >500 anúncios vale para sinal de nicho/loja consolidada, não para o filtro de loja. |
| 3 | Claude entra na loja e analisa | Rodar `shopify_loja.py` e passar ao Claude o pacote de contexto; saída em relatório padrão | `shopify_loja.py`, contexto/ | Prompts do Grisi **não recebidos** |
| 4 | Oferta saturada não diferencia | Antes de entrar: ver quantas lojas têm a mesma mecânica; mudar mecânica (pack único, tamanho ajustável, caixa) | [[../00-MANUAL/19-oferta-validada]] | Exemplo "blox": relato |
| 5 | Skill de criativos (analisa concorrente/site/branding, gera criativos; Claude + Magnific) | Replicar com skills BaseX 137/82/108 + gerador de imagem; revisar claims | skills BaseX | Magnific: custo **[verificar]** |
| 6 | CPA ideal 25–30% | Usar 25–30% do ticket | [[../00-MANUAL/05-formulas-e-metricas]] | Nosso manual usa 30%; consistente |
| 7 | Frete embutido no preço | Colocar o frete no custo; vender "frete grátis" | [[../00-MANUAL/guias/precificacao]] | Já era nossa prática |
| 8 | Taxa Shopify: gateway 6% + US$0,30 | **Verificar em fonte oficial** antes de usar | Shopify/Stripe | Nosso manual usa 10% de taxas. A % varia por país e plano. Não adotar 6% sem checar |
| 9 | Funil: ATC 10–30%; IC 30–60% | Medir ATC/sessões e IC/ATC; cortar se abaixo | `meta_insights.py` | Nosso manual: ATC 10–20%. IC é métrica nova |
| 10 | LLC por R$ 2.500 | Decidir mercado e onde constituir com contador | [[../00-MANUAL/lacunas/iva-oss-ddp]] | Valor não verificado; depende do estado |

## 2. O que a lista de lojas ensina
Padrão repetido: lojas pequenas, nicho estreito (joias, óculos, cosméticos, casa), oferta pack, domínios locais (.nl, .de, .se, .fr, .pl), marca com nome próprio. 58 lojas, 10 no "Top 10", 29 descartadas "só referência". Use as descartadas para entender o que não funcionou, mas não sabemos o motivo (pedir ao Grisi).

## 3. Perguntas abertas para o Grisi
1. Quais prompts/contextos ele dá ao Claude? (copiar o texto)
2. Quando a oferta "está saturada"? Qual número?
3. O que descartou as 29 lojas?
4. Gateway 6%: de qual país/plano?
5. Qual mercado a mentoria recomenda para começar?

**12/12/2026:** primeiro pedido da HellCat: taxa observada de 5,4% + US$0,30 (US$4,36 sobre US$75,31), perto do "6% + 0,30" da mentoria. Ver `06-MARCA/referencias/hellcatjewels/metricas-2026-12-12.md`.
