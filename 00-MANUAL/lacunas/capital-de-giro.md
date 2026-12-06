# Lacuna: capital de giro, repasse e chargebacks

> **Aviso.** Não é aconselhamento jurídico, fiscal nem financeiro. Pesquisa em **05/12/2026**; **[externo, não do curso]** = web; **[verificar com contador]** = precisa de profissional. **Revisão 06/12/2026:** páginas do Shopify Help (payout-timing, reserves, chargeback-process, chargebacks) lidas na íntegra; Stripe Docs/Support e página de taxas Shopify **não acessíveis** (seguem **[não verificado]**); números sem fonte abaixo são **[suposição]** minha e rotulados.
> **O que o curso diz:** caixa de teste = **CPA × 12 + custos fixos do mês** (ticket €40 → €144; €60 → €216; €90 → €324); CPA ideal = 30% do ticket; "recebe em ~5–7 dias e paga o fornecedor na hora" (Bid Cap); meta chargeback < 2% (alerta > 1%) e reembolso < 5%. **O curso não traz regra de repasse nem de capital de giro** ([08](../08-fornecedores-e-operacao.md), [04](../04-custos-e-prazos.md)).

## 1. O fluxo de caixa do modelo

1. Anúncio gasta (cartão da conta de anúncios), **dia 0 em diante**.
2. Cliente paga no checkout (Shopify Payments/Stripe): o dinheiro fica "pendente".
3. Você **paga o fornecedor/agente** (em geral logo após o pedido, curso: "na hora").
4. O gateway **repassa** (payout) X dias depois; chargebacks e reembolsos **descontam** do repasse.
5. Cliente recebe semanas depois (prazo China); reclamações/chargebacks podem chegar **semanas ou meses** depois da venda.

Ou seja, o caixa fica **negativo**: anúncio e fornecedor saem antes de o repasse entrar.

## 2. Repasse (X dias)

- **Stripe:** o primeiro repasse costuma vir **~7 dias** após o primeiro pagamento ao vivo, podendo chegar a 14 dias em certos setores; depois, o padrão é diário/rolante (EUA: 2 dias úteis). Fonte: https://support.stripe.com/questions/waiting-on-your-first-stripe-payout-what-you-need-to-know e https://docs.stripe.com/payouts (acesso 05/12/2026; trechos). **[externo, não do curso]**
- **Shopify Payments:** pode-se escolher repasse **diário, semanal ou mensal**; não há repasse em fins de semana/feriados; negócios de maior risco podem ter **cronograma customizado** com espera maior. Fonte: https://help.shopify.com/en/manual/payments/shopify-payments/getting-paid-with-shopify-payments/view-payouts/schedule-payouts (acesso 05/12/2026; trecho). **[externo, não do curso]** **Confirmado, lido 06/12/2026** (https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payout-timing): tempo mínimo de liquidação em **dias úteis**, contado do dia da captura (fim de semana conta como dia 0): **3 dias úteis** em Alemanha, França, Itália, Espanha, Portugal, Países Baixos, Polônia, Irlanda, Áustria, Bélgica etc., e também **Reino Unido e EUA**; 2 dias úteis na Austrália; 4 em Hong Kong e Singapura; 5 no Japão e nos Emirados; 7 no México. Depois de pago, o banco pode levar **mais 1–3 dias** para exibir. Repasse mínimo: €1 na maioria da UE, €10 na França, €3 na Letônia, £1 no UK. ACH (EUA) pode levar até 4 dias úteis. O "atraso do **primeiro** repasse" **não consta** nessa página: **[não verificado]**.
- Disponibilidade do Shopify Payments conforme país da empresa/LLC: **não pesquisado**; **[verificar com contador]**.

## 3. Reservas (reserve)

- **Shopify:** reserva é retenção temporária de parte (às vezes a totalidade) das transações por um período, para cobrir chargebacks e reembolsos; pode ser de **valor fixo** ou **percentual**; os termos chegam por e-mail e, antes de vencer, a Shopify reavalia (manter, reduzir ou aumentar). A reserva em geral **não impede** aceitar pagamentos. Fonte: https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves (**lido 06/12/2026**). **[externo, não do curso]** Exemplos oficiais: reserva fixa de US$ 1.000 por 120 dias; reserva percentual de 10% por 120 dias (os 90% restantes são pagos normalmente); ao vencer, o saldo é devolvido integralmente em payouts seguintes (pode levar alguns dias úteis). Fatores de risco citados: chargebacks elevados, taxa de reembolso alta, entrega longa, picos de volume. Os valores são exemplos, **não** a política aplicada a uma loja nova.
- **Stripe:** reserva com percentual e período informados antes; período normalmente **30–90 dias**; tipos fixa e rolante. Fonte: https://support.stripe.com/topics/reserves (acesso 05/12/2026). **[externo, não do curso]**
- **Percentuais exatos** que cada plataforma aplica a dropshipping novo: **não encontrei**; a retenção depende de avaliação de risco (https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/acceptable-business-practices). Planeje o pior caso, **[suposição]**.
- Atenção: o modelo do curso (envio da China, entrega lenta, loja nova) é **perfil de risco alto** para reserva/atraso; isso é inferência minha, não afirmação de fonte.

## 4. Chargebacks

- **Shopify:** chargebacks são de responsabilidade do lojista; chargebacks e reembolsos podem liquidar mais rápido que as cobranças e **reduzem o repasse**. Fonte: https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payout-timing (**lido 06/12/2026**: reembolsos e chargebacks podem liquidar mais rápido que cobranças e reduzem o payout). **[externo, não do curso]**
- **Stripe:** o valor contestado é debitado e retido durante a disputa; taxa de disputa listada de **US$ 15** por disputa e **US$ 15** adicionais se contestar manualmente (devolvida se ganhar), mas a própria busca avisou que a fonte de preços é antiga: **[não verificado]**, Stripe não acessível em 06/12/2026; **confirmar** em https://stripe.com/pricing e https://docs.stripe.com/disputes/how-disputes-work (acesso 05/12/2026). A disputa pode levar **2–3 meses**. **[externo, não do curso]**
- **Taxa de disputa (chargeback fee) na Shopify Payments**, lido 06/12/2026 em https://help.shopify.com/en/manual/payments/chargebacks/chargeback-process.md (seção "Chargeback fees by country"): **€15** na maioria dos países da UE (Alemanha, França, Itália, Espanha, Portugal, Países Baixos, Polônia etc.; Irlanda €15 + 23% de IVA), **£10 no UK**, **US$ 15 nos EUA**. O valor contestado e a taxa são debitados de imediato; se você ganhar, ambos voltam (a Shopify pode devolver a taxa conforme país). **[externo, não do curso]** Isso substitui a suposição de US$ 15 do exemplo abaixo no caso Shopify Payments (UE: €15).
- Curso: meta < 2%, alerta > 1%; negativa/escada de reembolso do Playbook de Suporte tem **risco legal na UE** ([06](../06-riscos-e-contradicoes.md)); IVA cobrado na entrega (DDU) **aumenta** o risco de chargeback (ver [iva-oss-ddp.md](iva-oss-ddp.md)).

## 5. Fórmula de capital necessário

- **Do curso:** `Caixa de teste = CPA × 12 + custos fixos do mês` (CPA = 30% do ticket; 12 = 3 × CPA/dia × 4 dias).
- **Capital total recomendado (extensão minha, não do curso):**
  `Capital = Caixa de teste + Giro do fornecedor + Reserva/retenção + Colchão de erro`
  - **Giro do fornecedor** = pedidos esperados até o 1º repasse × custo fechado por pedido.
  - **Reserva/retenção** = % da receita retida × receita do período (percentual desconhecido, ver §3).
  - **Colchão de erro** = (taxa de chargeback + reembolso) × receita + taxas de disputa.
  - O manual ([04](../04-custos-e-prazos.md)) já diz: somar caixa de teste ao giro e aos custos de erro; **não invista o que não pode perder**.

## 6. Exemplo numérico, cenário enxuto (R$)

Câmbio do curso: **€1 = R$ 6,20**. Premissas marcadas como **[suposição]** são minhas, para ilustrar:
- Ticket **€60** (curso) → CPA ideal **€18** → caixa de teste do curso = 18 × 12 = **€216 ≈ R$ 1.339** (+ fixos).
- Custos fixos do mês **[suposição]**: R$ 400 (domínio, apps mínimos; não vêm do curso).
- Custo fechado do fornecedor **[suposição]**: 35% do ticket = €21 ≈ R$ 130 por pedido (o curso usa 30–35%).
- Pedidos antes do 1º repasse **[suposição]**: 4 → giro = 4 × R$ 130 = **R$ 520**.
- Reserva/retenção **[suposição de pior caso]**: 10% da receita das 4 vendas (4 × €60 = €240 ≈ R$ 1.488) = **R$ 149**.
- Chargeback/reembolso **[suposição]**: 1 disputa de €60 + taxa US$ 15 (taxa a confirmar; US$1 = R$ 5,50 do curso) = R$ 372 + R$ 83 = **R$ 455** de colchão.

| Item | R$ |
|---|---|
| CPA × 12 (curso) | 1.339 |
| Fixos do mês [suposição] | 400 |
| Giro do fornecedor [suposição] | 520 |
| Reserva retida [suposição] | 149 |
| Colchão de chargeback [suposição] | 455 |
| **Total** | **≈ 2.863** |

Leitura: do total, o "básico do curso" é R$ 1.739 (caixa de teste + fixos); os **~R$ 1.100 extras** são giro, retenção e erro, que **o curso não cobre**. Com IVA/€3/€2 (ver arquivo de IVA), a margem por venda cai e o capital sobe. Os valores são **ilustrativos**; refaça com seus números reais e **[verificar com contador]**.

## 7. Boas práticas

- Separe **conta bancária/cartão** do negócio; reserve o dinheiro de anúncio do dinheiro pessoal.
- Antes de gastar, **leia a tabela de repasse e a política de reserva** do gateway do seu país; peça por escrito ao suporte se não estiver clara.
- Comece com **poucos pedidos por dia** até o primeiro repasse cair; escale só quando o caixa cobrir o giro.
- **Rastreio e atendimento rápidos** (Return App + Parcel Panel, curso) reduzem chargeback; responda disputa dentro do prazo do gateway, com provas de envio.
- Evite DDU (imposto surpresa na entrega); declare prazo real de entrega (curso já recomenda).
- Cartão de crédito com limite para anúncios cria **dívida** com juros se o repasse atrasar; planeje, **[verificar com contador]**.
- Monitore semanalmente: chargeback (< 1% alerta), reembolso, saldo pendente × disponível.
- Tributos sobre o lucro e remessa ao Brasil: **fora do escopo** deste arquivo; **[verificar com contador]**.

## Fontes (Shopify Help: lido 06/12/2026; Stripe: apenas trechos de busca de 05/12/2026, [não verificado])

- https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves
- https://help.shopify.com/en/manual/payments/shopify-payments/getting-paid-with-shopify-payments/view-payouts/schedule-payouts
- https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payout-timing
- https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/acceptable-business-practices
- https://support.stripe.com/questions/waiting-on-your-first-stripe-payout-what-you-need-to-know
- https://docs.stripe.com/payouts
- https://support.stripe.com/topics/reserves
- https://docs.stripe.com/disputes/how-disputes-work
- https://stripe.com/pricing
