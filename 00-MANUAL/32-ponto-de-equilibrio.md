# 32 · Ponto de equilíbrio (quanto precisamos vender para sair do zero)

Pedido do usuário (17/12): registrar o **break-even**: quanto vender para pagar o investimento e começar a lucrar. Script: `python3 ferramentas/ponto_equilibrio.py` (padrões = os 3 primeiros pedidos da HellCat). Dados dos pedidos: [[../06-MARCA/referencias/hellcatjewels/resultado-2026-12-17]].

## Fórmulas
- **Contribuição por pedido** = ticket × (1 − reembolso) − custo dos itens − frete do fornecedor − taxa (% + fixa).
- **CPA máximo (empate)** = contribuição. Acima disso, cada venda do anúncio dá prejuízo.
- **CPA ideal** = 25–30% do ticket (regra da casa, ver [[05-formulas-e-metricas]]).
- **Vendas para pagar um custo fixo** = custo fixo ÷ (contribuição − CPA). Custo fixo = o serviço contratado, ferramentas, amostras, domínio, o que for investimento a recuperar.

## Os 3 primeiros pedidos (números do usuário, conferidos)
| Item | US$ |
|---|---|
| Faturamento | 190,00 |
| Taxa Shopify | −12,30 (6,5% do total; sem os US$0,30 fixos × 3 = 6,0%, igual ao relato do Grisi) |
| Anéis: 13 × 3,50 | −45,50 |
| Frete do fornecedor: 3 × 5 | −15,00 |
| **Sobra** | **117,20** (≈ R$674, câmbio ~5,75) → **US$39,07 por pedido ≈ R$225** |

- Anúncio: R$541,59. Lucro total ≈ R$132 (≈ US$23) **porque 1 dos 3 pedidos não veio do anúncio** (orgânico).
- Só as 2 vendas do anúncio: sobra US$93,52 ≈ R$538 − R$541,59 ≈ **−R$4 (empate)**. CPA real ≈ **R$271** por venda do anúncio.

## CPA por tipo de pack (conta do usuário)
| Pack | CPA ideal (25–30%) | CPA máximo (empate) |
|---|---|---|
| 3 anéis | R$57–69 | R$125 |
| 5 anéis | R$100–121 | R$247 |

CPA atual (R$271) está um pouco acima do máximo do pack de 5 e ~2,5× o ideal. Leitura: o negócio **fecha** se o CPA cair para a faixa de R$70–80 (meta do usuário depois de otimizar) e o ticket ficar em R$350–400.

## Quantas vendas para pagar o investimento
Meta do usuário: CPA R$70–80, ticket R$350–400, ~8 a 10 vendas para pagar o serviço contratado. Conferência com o script (contribuição R$223, CPA R$80):

```bash
python3 ferramentas/ponto_equilibrio.py --ticket 63 --cpa-reais 80 --fixo-reais 1200
# → lucro por pedido R$143; 8,4 vendas para pagar R$1.200
```

Isto bate com "8 a 10 vendas" se o custo fixo for ~R$1.200–1.500. **O valor real do serviço ainda não está no repositório**: assim que o usuário mandar a planilha, atualizar os números aqui.

## Dois alertas
1. **Não misturar venda orgânica com venda do anúncio** ao calcular CPA: 3 vendas → 2 do anúncio mudam o CPA de R$180 para R$271.
2. **Amostra minúscula**: 2–3 vendas não definem CPA. Usar o intervalo (ver regra de corte do [[26-quando-as-vendas-param]]) e só tirar conclusão com mais pedidos.

## Pendências
- Planilha do serviço (custo fixo e CPA ideal que eles usam): pedir e atualizar.
- Margem líquida de 20–25% que o usuário citou: conferir se inclui taxa de 6% e frete (nossa conta dá 62% antes do anúncio e ~25–35% depois do CPA ideal).
