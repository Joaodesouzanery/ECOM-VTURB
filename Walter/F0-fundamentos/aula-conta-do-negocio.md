# F0 | A conta do negócio (unit economics da HellCAT)

> Fonte original: [Aula F0 (Claude Doc)](https://claude.ai/artifact/CE9RYYW3D7r1S6eSyt7Wh1), 10/12/2026. Planilha: [HellCAT_conta_do_negocio.xlsx](HellCAT_conta_do_negocio.xlsx). Cópia em Markdown de 16/12/2026.
>
> **Atenção:** os custos aqui são HIPÓTESES até a Ella e os mentores passarem os reais. Esta conta **não inclui imposto de importação**; com imposto, ver `../F1-concorrentes-e-paises/frete-e-impostos-por-pais.md`.

## Conclusão primeiro

Com custos hipotéticos do cenário Base, a HellCAT pode pagar até cerca de **US$18,70 por venda** no Meta sem perder dinheiro (ROAS de equilíbrio ~2,2). Os R$3.000 precisam virar uns **30 pedidos** no mês só para empatar com o anúncio.

Três coisas que a conta revela:

1. **O pedido de 5 anéis é o que sustenta o negócio.** No Base ele deixa US$32 de margem contra US$11 do pedido de 3 anéis. No cenário pessimista, o pedido de 3 anéis quase não paga anúncio (precisa ROAS ~7). Cada cliente que escolhe 2 pagos vale quase 3 vezes mais.
2. **Frete é o maior custo variável e muda por país.** Com frete grátis mundial, um país de frete caro pode dar prejuízo mesmo vendendo bem.
3. **A verba é pequena para o algoritmo aprender rápido.** O Meta historicamente pede ~50 conversões em 7 dias por conjunto para sair da fase de aprendizado. Com ~30 vendas no mês, a campanha vai rodar em aprendizado. Não é motivo para parar, mas muda como ler os dados.

## Aula 1: quanto sobra de cada pedido

Unit economics é a conta de UM pedido: quanto entra, quanto sai, e o que sobra para pagar o anúncio.

```
Margem de contribuição = Receita − (Produto + Embalagem + Frete + Taxas + Reserva de reembolso)
```

O anúncio fica de fora de propósito: essa margem é o **teto** do que dá para pagar ao Meta por venda. O anúncio é o que se controla todo dia; o resto é estrutura que só muda com fornecedor ou oferta.

**Cenário Base (custos HIPÓTESE, US$):**

| Linha | 1 pago = 3 anéis | 2 pagos = 5 anéis | De onde vem |
|---|---|---|---|
| Receita | 29,90 | 59,80 | Fato: preço da loja |
| Produto | 7,50 | 12,50 | Hipótese: US$2,50 por anel |
| Embalagem | 0,50 | 0,50 | Hipótese |
| Frete | 7,20 | 8,40 | Hipótese: US$6 o 1º anel + US$0,60 cada adicional |
| Taxas de pagamento | 1,77 | 3,23 | 2,9% + 30¢ + 1% cartão internacional + ~1% conversão |
| Reserva reembolso/chargeback | 1,50 | 2,99 | Hipótese: 5% da receita |
| **Margem de contribuição** | **11,44** | **32,18** | Receita menos custos |
| Margem % | 38% | 54% | |

A receita dobra, mas o custo sobe só 50%, porque frete e embalagem quase não crescem com 2 anéis a mais. O custo fixo por pedido se dilui. Por isso o Buy 2 Get 3 não é só promoção: é a alavanca de lucro.

**Três cenários:**

| Cenário | Margem 3 anéis | Margem 5 anéis | Margem média (mix) |
|---|---|---|---|
| Otimista (anel US$1,50, frete US$4, 50% de pedidos de 5) | 17,99 | 42,07 | 30,03 |
| Base (anel US$2,50, frete US$6, 35% de pedidos de 5) | 11,44 | 32,18 | 18,70 |
| Pessimista (anel US$3,50, frete US$8, 20% de pedidos de 5) | 4,29 | 21,19 | 7,67 |

A diferença entre otimista e pessimista é de 4 vezes. Por isso a cotação real com a Ella vale mais do que qualquer otimização de anúncio agora.

## Aula 2: CPA, ROAS e MER de equilíbrio

- **CPA de equilíbrio = margem de contribuição.** Base: US$11,44 (3 anéis), US$32,18 (5 anéis), US$18,70 na média. Venda mais barata que isso = lucro; mais cara = prejuízo.
- **ROAS de equilíbrio = receita do pedido ÷ margem.** Base: 29,90 ÷ 11,44 = 2,61 (3 anéis); 59,80 ÷ 32,18 = 1,86 (5 anéis); 2,16 na média. Para cada US$1 de anúncio, a loja precisa faturar US$2,16 para empatar.
- **Olhar CPA e ROAS juntos.** O ROAS do Gerenciador mistura pedidos de 3 e 5 anéis. Se o mix mudar para mais pedidos de 3, o ROAS de equilíbrio sobe sem ninguém perceber. Acompanhar o mix de pedidos na Shopify toda semana.
- **MER** = receita total da Shopify ÷ gasto total de marketing. O ROAS é o que o Meta diz; o MER é o que o caixa viu. Hoje, com só o Meta, o MER de equilíbrio ≈ 2,16.
- **Erro comum:** decidir pelo ROAS de um dia. Somar 3 a 7 dias antes de decidir.

## Aula 3: o peso do reembolso e do chargeback

Exemplo Base: CPA real US$14 → cada pedido médio deixa ~US$4,70 de lucro. Um reembolso de pedido de 3 anéis devolve US$29,90, mas produto, frete e anúncio já foram pagos (~US$17 + US$14). **Um reembolso apaga o lucro de 3 a 6 vendas.**

No drop da China o cliente quase nunca devolve o produto: reembolso é perda total. Por isso a reserva de 5% da receita.

**Chargeback** = cliente contesta no banco. A loja perde o valor, o produto e paga taxa de disputa. Taxa de disputas alta pode fazer o Shopify Payments reter saldo ou fechar a conta.

O que mais gera reembolso e chargeback, e o que fazer:
- **Prazo maior que o prometido:** prometer o prazo real, com folga, e mandar rastreio rápido.
- **Rastreio que não atualiza:** perguntar à Ella como o rastreio aparece em cada país.
- **Produto diferente da foto:** pedir amostra antes de escalar.
- **Nome na fatura que o cliente não reconhece:** deixar o descritor do cartão igual ao nome da loja.
- **Atendimento lento:** responder em até 24 horas.

## Aula 4: o que os R$3.000 significam em vendas

R$3.000 ≈ US$528 de mídia (câmbio R$5,68 em 07/12/2026). Com IOF hipotético de 3,5%, custo real ≈ US$547. Base: **29 pedidos para empatar com o anúncio**, **34 para cobrir também os fixos** (~1 pedido por dia). Receita necessária ~US$1.140 no mês.

**Lucro do mês conforme o CPA real (Base, depois de US$80 de fixos hipotéticos):**

| CPA real (US$) | Pedidos no mês | ROAS | Lucro após fixos (R$) |
|---|---|---|---|
| 10 | 53 | 4,0 | +2.050 |
| 14 | 38 | 2,9 | +448 |
| 16 | 33 | 2,5 | −53 |
| 18 | 29 | 2,2 | −443 |
| 22 | 24 | 1,8 | −1.010 |

Ponto de virada perto de **CPA US$15,80 (ROAS ~2,6)** com os fixos na conta.

O que isso muda na estratégia:
- **O 1º mês é compra de dados, não de lucro.**
- **Cada variável testada divide a verba.** Com US$17,60/dia, 3 países × 3 criativos = menos de US$2 por combinação. Poucos testes, bem feitos.
- **Subir o ticket médio rende mais que baixar o CPA.** Passar de 35% para 50% de pedidos de 5 anéis leva a margem média de US$18,70 para ~US$21,80 sem gastar mais em anúncio. Teste A/B sugerido: Buy 2 Get 3 pré-selecionado.

## Glossário das métricas do Meta (na ordem do funil)

| Métrica | O que é | Conta | O que diagnostica |
|---|---|---|---|
| CPM | Custo por mil impressões | Gasto ÷ impressões × 1.000 | Preço do leilão (país, público, época). Pouco controle direto |
| CTR (link) | % de quem viu e clicou | Cliques no link ÷ impressões | Força do criativo e do gancho |
| CPC (link) | Custo por clique | Gasto ÷ cliques | Junta CPM e CTR. Sobe quando o criativo cansa |
| ATC | Adição ao carrinho | Pixel | Taxa ATC = ATC ÷ cliques. Baixa = página, preço ou oferta não convencem |
| Taxa de checkout | % de quem adicionou e iniciou checkout | Checkouts ÷ ATC | Atrito: frete, prazo, confiança |
| Taxa de compra | % de quem iniciou checkout e pagou | Compras ÷ checkouts | Pagamento, surpresa no total, falta de método local |
| Taxa de conversão | % dos cliques que viram compra | Compras ÷ cliques | Eficiência da loja |
| CPA | Custo por compra | Gasto ÷ compras | Comparar sempre com o CPA de equilíbrio |
| ROAS | Retorno sobre o anúncio | Receita atribuída ÷ gasto | Depende da janela de atribuição |
| MER | Eficiência total | Receita Shopify ÷ gasto total | O número real do caixa |

**Diagnóstico:** CPA alto → desça o funil até achar a etapa que quebrou. CTR baixo pede criativo novo; CTR bom com ATC baixo pede ajuste na página ou oferta; checkout abandonado pede revisão de frete, prazo e confiança.

## Fontes
- [Shopify: credit card processing fees](https://www.shopify.com/blog/credit-card-processing-fees) — EUA Basic 2,9% + 30¢.
- [Shopify Help: Fees and costs (Markets)](https://help.shopify.com/en/manual/markets/pricing/fees) — conversão 1,5% (loja EUA) / 2% (outras).
- [Taxomate](https://taxomate.com/fees/shopify-international-amex-card-surcharge) — +1% cartão internacional (fonte secundária).
- Câmbio R$5,68 em 07/12/2026 (Brasil 61).
- Hipóteses sem fonte: custo do anel, embalagem, frete, reserva, IOF, mix e fixos.
