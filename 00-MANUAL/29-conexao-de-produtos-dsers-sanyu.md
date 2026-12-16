# 29 – Conexão de produtos à loja: DSers + Sanyu (fluxo da Maximeta)

**O que é:** o roteiro de como a Maximeta faz a parte inicial da loja: achar os produtos no AliExpress, subir para a Shopify pelo **DSers** e depois ligar a loja pronta a um **agente chinês pela Sanyu**, que é quem de fato compra e despacha.

**Fonte:** relato do Guilherme sobre como a Maximeta trabalha (16/12/2026). O que vem desse relato está marcado como **(Maximeta)**. O que foi acrescentado por nós (boas práticas, checagens, armadilhas) está marcado como **(nosso)** e deve ser conferido na prática.

**Onde se encaixa:** depois da mineração da oferta ([19-oferta-validada](19-oferta-validada.md), [23-processo-de-criacao-de-loja-de-nicho](23-processo-de-criacao-de-loja-de-nicho.md)) e antes de rodar anúncio. Complementa o capítulo de fornecedores ([08-fornecedores-e-operacao](08-fornecedores-e-operacao.md)), onde a Sanyu já aparece na lista de plataformas de agenciamento.

---

## 29.1 As duas plataformas e o papel de cada uma

| Plataforma | O que faz no fluxo | Analogia |
|---|---|---|
| **DSers** ([app na Shopify](https://apps.shopify.com/dsers)) | Puxa o produto do AliExpress (fotos, variantes, preço de referência) e envia para a Shopify. É o **catálogo**: monta a loja rápido. | "O catálogo monta a loja" |
| **Sanyu** ([SANYU Dropshipping na Shopify](https://apps.shopify.com/leiding-technology)) | Agente na China que liga cada produto da loja a uma **fábrica/fornecedor real**, cota, recebe o pagamento do pedido e despacha. | "O fornecedor manda a caixa" |

**(Maximeta)** As duas têm intuito parecido (ligar produto a fornecedor), mas o uso é em sequência: DSers para **montar** a loja, Sanyu para **processar** os pedidos.

**(nosso)** Isso bate com o que o curso diz em [08 §8.1](08-fornecedores-e-operacao.md): AliExpress serve como catálogo e o pedido deve sair por plataforma de agenciamento (preço melhor, imposto coberto, extravio por conta deles).

---

## 29.2 O fluxo completo

```mermaid
flowchart TD
    A[1. Minerar a OFERTA<br/>loja de referência na biblioteca da Meta] --> B[2. Levantar os produtos da loja<br/>ex.: Hellcat ~50 SKUs]
    B --> C[3. Achar cada produto no AliExpress<br/>1 por 1]
    C --> D[4. Importar no DSers<br/>1 por 1, lista de importação]
    D --> E[5. Precificação geral pelo AliExpress<br/>mesmo estilo = mesma faixa]
    E --> F[6. Enviar em massa DSers → Shopify]
    F --> G[7. Trocar fotos, nomes e descrições na Shopify]
    G --> H[8. Orçamento na Sanyu<br/>cotar 5–6 produtos amostra]
    H --> I{Valores batem com<br/>a faixa do AliExpress?}
    I -- Não --> J[Rever preço / trocar fornecedor<br/>ou cotar mais SKUs]
    J --> H
    I -- Sim --> K[9. Conectar a loja pronta na Sanyu<br/>ligar TODOS os produtos ao fornecedor]
    K --> L[10. Testar com pedido real<br/>pagar e processar pela Sanyu]
    L --> M[Loja pronta para anúncio]
```

---

## 29.3 Passo a passo detalhado

### Etapa 1 – Minerar a oferta e levantar os produtos (Maximeta)
- A Maximeta minera **ofertas** de lojas (não produtos soltos) e anota mais ou menos os produtos que o vendedor está vendendo.
- Exemplo Hellcat: anéis, na faixa de **~50 SKUs** (número exato a conferir).
- **(nosso)** Montar uma planilha simples antes de começar: `nº | nome na loja de referência | link da referência | link AliExpress | importado no DSers? | na Shopify? | cotado na Sanyu? | ligado na Sanyu?`. Isso evita perder SKU no meio do caminho e serve de checklist até a etapa 9.

### Etapa 2 – Achar no AliExpress e importar no DSers, 1 por 1 (Maximeta)
- Para cada produto da referência, buscar o equivalente no AliExpress e importar no DSers. **É manual, produto por produto.**
- **(nosso)** Formas de achar o produto: busca por imagem do AliExpress (foto da loja de referência) ou a extensão do DSers no Chrome, que importa o produto direto da página do AliExpress para a lista de importação do DSers.
- **(nosso)** Na escolha do anúncio no AliExpress, preferir: vendedor com boa avaliação, muitas vendas, fotos reais do produto e o **mesmo vendedor** para o máximo de SKUs possível (facilita a cotação depois, já que no nicho de anéis o estilo e a fábrica costumam se repetir).

### Etapa 3 – Precificação geral (Maximeta)
- Não precisa cotar os 50 produtos. Como são todos do mesmo estilo (ex.: anéis de aço), o preço de custo fica na mesma faixa.
- Faz-se uma **precificação geral** com o preço do AliExpress e se aplica a regra de preço a todos.
- **(nosso)** Usar a regra e a planilha em [precificacao](guias/precificacao.md) e a calculadora do projeto. Em oferta pack (ex.: compre 2 leve 5), o custo que importa é o do **kit inteiro** com frete, não o de 1 unidade.

### Etapa 4 – Enviar em massa para a Shopify (Maximeta)
- Com tudo na lista de importação do DSers, enviar **em massa** para a Shopify.
- **(nosso)** Antes do envio em massa, conferir no DSers: variantes (tamanhos de anel, cores) com nome padronizado, preço de venda aplicado, e o produto enviado como rascunho/oculto se a loja já estiver no ar.

### Etapa 5 – Personalizar fotos, nomes e descrições (Maximeta)
- Já na Shopify, trocar **fotos, nomes e descrições** para a identidade da nossa marca (nada de título e foto crua do AliExpress).
- **(nosso)** Seguir o molde de loja em [22-padrao-de-loja-de-nicho](22-padrao-de-loja-de-nicho.md) e as seções em [25-secoes-essenciais](25-secoes-essenciais.md).
- **(nosso)** Trocar nome e foto na Shopify não quebra o vínculo com o DSers, porque o vínculo é pelo produto e variante, não pelo título. **Cuidado** ao apagar ou recriar variantes: aí o vínculo (mapping) se perde e o produto precisa ser religado.

### Etapa 6 – Orçamento na Sanyu com 5 ou 6 produtos (Maximeta)
- Mandar para o agente da Sanyu uma amostra de **5 ou 6 produtos** para cotação.
- Se os valores **baterem** com a faixa do AliExpress, assume-se que os outros SKUs estão na mesma faixa e não é preciso cotar um por um.
- **(nosso)** Escolher a amostra para cobrir os extremos: o mais barato, o mais caro e os mais vendidos da referência. Pedir preço de 1 unidade **e do kit da oferta** (ex.: 5 anéis num pedido), com frete para os países-alvo e se é DDP. As perguntas completas estão em [08 §8.2](08-fornecedores-e-operacao.md).
- **(nosso)** Se algum item da amostra vier muito fora da faixa, cotar mais SKUs daquele tipo antes de assumir a média.

### Etapa 7 – Conectar a loja pronta na Sanyu (Maximeta)
- Última etapa: conectar a loja **já pronta** na Sanyu (app na Shopify) e ligar cada produto ao fornecedor do agente.
- **Sem essa etapa os pedidos não andam.** O DSers sozinho não processa com o agente: o pedido fica parado esperando alguém ligar o produto e pagar.
- **(nosso)** Depois de conectar, conferir na Sanyu que **todos** os SKUs e variantes da planilha estão ligados (nenhum "não vinculado") e processar um pedido de teste.

---

## 29.4 Situação atual da Hellcat (16/12/2026)
- Loja conectada no **DSers**: sim.
- Produtos ligados ao fornecedor na **Sanyu**: **ainda não**.
- Consequência: **3 vendas feitas e não processadas**, porque não há como pagar e despachar pela Sanyu enquanto os produtos não estão ligados ao fornecedor.
- **Próximo passo:** etapas 6 e 7 (orçar a amostra na Sanyu e ligar os produtos), e então processar os 3 pedidos. **(nosso)** Quanto mais tempo parado, maior o risco de pedido de reembolso e chargeback; ver prazos de envio prometidos na loja e [18-devolucoes-e-reembolsos](18-devolucoes-e-reembolsos.md).

---

## 29.5 Checklist rápido para a próxima loja
- [ ] Planilha de SKUs criada com links da referência
- [ ] Cada SKU achado no AliExpress e importado no DSers
- [ ] Precificação geral aplicada (custo do kit da oferta conferido)
- [ ] Envio em massa DSers → Shopify
- [ ] Fotos, nomes e descrições trocados na Shopify
- [ ] Amostra de 5–6 SKUs cotada na Sanyu e conferida com a faixa
- [ ] Loja conectada na Sanyu e **todos** os SKUs ligados ao fornecedor
- [ ] Pedido de teste processado e pago pela Sanyu antes de ligar os anúncios

## 29.6 Armadilhas (nosso)
- **Ligar anúncio antes da etapa 7**: é exatamente o que gerou os 3 pedidos parados na Hellcat.
- **Variantes recriadas** depois da importação quebram o vínculo no DSers e na Sanyu.
- **Cotar só 1 unidade** quando a oferta vende kit: o frete do kit muda a conta.
- **Assumir a média** sem olhar se a amostra cobre os SKUs mais caros.
