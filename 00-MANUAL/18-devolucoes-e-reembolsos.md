# 18. Devoluções e reembolsos: logística, perda e simulação

Responde: para onde vai a devolução, dá para usar o produto com influenciadores, conta como perda, e quanto isso pesa numa operação de 500 vendas/mês. **O repositório já tinha as metas e os templates de suporte, mas não a logística reversa nem a conta da perda; este capítulo preenche isso.** Premissas do exemplo = suas (500 pedidos, €50, 20% líquido, 6% de devolução); o resto é **[premissa]**.

## 18.1 O que o repo já dizia
- Metas: chargeback <2% (alerta >1%), reembolso <5% do faturamento ([05](05-formulas-e-metricas.md), [08 §8.4](08-fornecedores-e-operacao.md)).
- Política modelo (7 dias, Brasil) × UE (14 dias + formulário) × tema (30 dias): escolher **um** prazo ([08 §8.5](08-fornecedores-e-operacao.md), [06](06-riscos-e-contradicoes.md)).
- Escada de reembolso do Playbook de Suporte (30%, 50%, reenvio) tem **risco legal na UE** ([06](06-riscos-e-contradicoes.md)).
- Return App (Return Prime, AfterShip Returns Center, ReturnGO) desde o dia 1; tabela de medidas reduz devolução (Zalando: 3,8% calçado, 4,3–6,6% t-shirt).
- Chargeback e reembolso reduzem o repasse do gateway ([lacunas/capital-de-giro](lacunas/capital-de-giro.md)).

## 18.2 Regra da UE (fonte oficial)
Fonte: europa.eu/youreurope, "Returns" (lida em 09/12/2026): direito de desistir em **14 dias da entrega**, sem justificar; **o consumidor paga o frete de devolução**, salvo se o vendedor se oferecer a pagar **ou não tiver informado os custos antes da compra**; custo de devolução de produto **defeituoso** é do vendedor; exceções (personalizados, perecíveis, lacrados abertos etc.).
**[verificar]** O prazo para o lojista reembolsar (14 dias após receber o bem ou a prova de envio) e a devolução do frete de ida padrão vêm da Diretiva 2011/83/UE, que **não li** nesta rodada. Confirmar com o contador/advogado e informar o custo da devolução na política, antes da compra.

## 18.3 Como a devolução acontece no dropshipping
Dropshipping não tem estoque nosso; o produto vem do fornecedor (muitas vezes da Ásia). Quatro opções:

| Opção | Como | Custo | Quando |
|---|---|---|---|
| 1. **Reembolso sem devolução** (cliente fica com o produto) | Reembolsamos, produto não volta | Perde o produto (custo já pago) | Frete de volta > ~50% do valor ou produto não revendável. É o padrão em muita operação, mas na UE o reembolso total dentro dos 14 dias é direito do cliente; ficar com o produto só se **você** decidir oferecer |
| 2. **Devolução ao fornecedor** | Endereço de devolução do fornecedor | Frete longo/caro; muitos não aceitam | Só se o contrato do fornecedor tiver endereço de devolução na UE |
| 3. **Endereço próprio ou 3PL na UE** | Cliente devolve para nós/armazém; reinspecionamos | Frete + manuseio (**[verificar]** preço de 3PL) | Ticket alto, produto revendável, volume que justifique |
| 4. **Troca/reenvio** | Fornecedor reenvia (com ou sem devolução do original) | Custo do produto + frete de novo | Tamanho errado, defeito leve |

Regra de decisão: 1) defeito/erro do fornecedor → cobrar do fornecedor ([08](08-fornecedores-e-operacao.md), [lacunas/trocar-de-fornecedor](lacunas/trocar-de-fornecedor.md)); 2) se o frete de volta passa de ~50% do valor e o item não é revendável → opção 1; 3) senão → 3 ou 2.

## 18.4 Aproveitar devoluções com influenciadores
Possível, mas **só** com devolução física que chega a um endereço nosso. Cuidados:
- Conferir estado, higiene e segurança (cosméticos, itens de uso íntimo e eletrônicos usados não devem ir a creator). Não revender produto usado como novo.
- O criador deve declarar a parceria (publicidade oculta é risco UE; skill `compliance-ue`).
- **Não condicionar reembolso a conteúdo** nem pressionar o cliente a ficar com o produto.
- Melhor e mais barato: **pedir amostras ao fornecedor** (seeding) para creators, em vez de esperar devoluções; custo e modelos em [lacunas/custo-de-creators](lacunas/custo-de-creators.md) (Billo, Insense).
- Uma devolução em perfeito estado e embalada pode virar amostra; tratar como exceção, não como processo.

## 18.5 Isso conta como perda?
Sim, em parte. O que se perde num pedido devolvido (reembolso total):
1. **Receita** devolvida.
2. **Anúncio** gasto para vender (não volta).
3. **Custo do produto** já pago ao fornecedor, salvo se ele reembolsar ou o item for revendido.
4. **Taxas do gateway**: **[verificar]** por gateway (em geral a taxa percentual não volta; confirmar).
5. **Frete** de volta, se pago por você, e tempo de suporte.
Na DRE: reembolsos entram como dedução da receita; custo de produto perdido e frete de volta como custo de devolução. Acompanhe taxa de devolução **por produto**.

## 18.6 Simulação com os seus números
`python3 ferramentas/simula_devolucoes.py --outros 4` (500 pedidos × €50 = €25.000; 20% = €5.000/mês; 6% = 30 devoluções). Premissas **[premissa]**: anúncio 30% (€15), taxas 10% (€5), custo 32% (€16), outros custos €4/pedido para fechar os 20%; frete de volta €6.

| Cenário (30 devoluções) | Perda por devolução | Lucro do mês | Margem |
|---|---|---|---|
| A. Reembolso total, produto perdido, taxa não volta | €40 | €3.500 | 14,0% |
| B. A + fornecedor devolve o custo | €24 | €3.980 | 15,9% |
| C. Devolução física revendável (frete €6) | €30 | €3.800 | 15,2% |
| D. Reembolso parcial 50%, cliente fica com o produto (só se aceitar) | €15 | €4.250 | 17,0% |
| E. Melhor caso (gateway e fornecedor devolvem) | €19 | €4.130 | 16,5% |

Leitura:
- **Se o seu €5.000 já considerava devolução**, o resultado é o que você planejou. **Se era antes das devoluções**, 6% custa de €750 a €1.500 (15% a 30% do lucro).
- Cada devolução no pior caso custa €40, mais os €10 de lucro que o pedido daria.
- Sensibilidade (cenário A): 3% → €4.250; 6% → €3.500; 9% → €2.750; 12% → €2.000. O lucro zera perto de 20% de devolução (**modelo simples**).
- Portanto: sim, "tira muita margem". Dá para resolver **reduzindo a taxa e recuperando parte do custo**, não aceitando 6% como normal.

## 18.7 Como reduzir e recuperar
- **Prevenir:** tabela de medidas e fotos/vídeo fiéis; descrição sem exagero; prazo de entrega honesto (expectativa quebrada é a maior causa de reembolso em dropship **[inferência]**); QA/amostra do fornecedor antes de escalar; rastreio proativo; e-mail pós-compra.
- **Absorver:** Return App com **troca ou crédito oferecidos antes do reembolso** (opção, nunca imposta); negociar com o fornecedor reembolso por defeito/erro dele; incluir colchão de devolução no preço (a equação do ticket já reserva ~25–30% de margem; olhar [05](05-formulas-e-metricas.md)).
- **Monitorar:** semanalmente por produto; se passar de 5% de reembolso, pausar o produto e investigar ([08 §8.4](08-fornecedores-e-operacao.md)).

## 18.8 Lacunas
Preço de 3PL/endereço de devolução na UE; taxas de gateway nos reembolsos; prazo legal de reembolso (Diretiva 2011/83/UE); regra por país (ES/FR/DE); política do fornecedor escolhido. Tudo **[verificar]**.
