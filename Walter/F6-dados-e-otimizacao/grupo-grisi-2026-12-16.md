# Conversa do grupo com o Grisi (16/12/2026): teste de criativos, estrutura e fornecedor

**Conclusão primeiro:** a Loja 1 está na fase de **validar criativo e validar país**, não de escalar. Dos ~10 criativos, 2 deram venda com gasto baixo; a Meta empurra a verba para os que não vendem; o Grisi corta os que já gastaram o suficiente e vai concentrar verba nos que venderam. Fonte: relato colado pelo usuário em 17/12/2026 (transcrição de áudio, partes truncadas). **É relato, não dado verificado.**

## 1. O que o Grisi está fazendo (dados do relato)
| Ponto | O que foi dito | Para nós |
|---|---|---|
| Volume de teste | ~10 criativos; o teste demora mais porque se analisa onde vale deixar gastar | Meta de volume em `00-MANUAL/30-criativos-com-ia.md` (10–15 no teste) |
| Problema | As 2 vendas vieram de criativos com **pouco gasto**; a Meta direciona para criativos que **não vendem** | Padrão normal sem dados; ver `00-MANUAL/26-quando-as-vendas-param.md` |
| Corte | Corta quem já gastou o valor que considera "testado"; deixa os demais gastarem para testar com qualidade | Definir nosso valor de "testado" por criativo (ex.: gasto até ~1,5–2× o CPA ideal; hipótese, ver cap. 26) |
| Próximos 1–2 dias | Verba só nos criativos que venderam; novos criativos entram em teste | Hoje (17/12): se não vender, cortar tudo menos o que vendeu |
| Estrutura | **1-1-10 em CBO**: 1 campanha, 1 conjunto, 10 anúncios | Anotar como padrão de teste atual |
| Países | Vai testar **formato novo de campanha** para separar grupos de países e ver onde dá mais certo | Liga a F1: margem por país (EUA a pior) |
| Regra de gasto | Deixar gastar até o **CPA máximo** se carrinho e checkout estiverem com boas métricas | CPA máximo = empate, ver `00-MANUAL/32-ponto-de-equilibrio.md` |
| Não mexer | Nós acompanhamos e executamos por fora, sem mexer em campanha sem alinhar | Regra já em `00-contexto/projeto.md` |

## 2. Fornecedor, integração e preço (Ella)
- A fornecedora mandou uma base de especificação (usada para montar a oferta). Agora o usuário envia a **planilha dos produtos vendidos** para ela **cadastrar na plataforma dela**; o pedido da loja Shopify é processado e pago **pela plataforma da fornecedora** (integração pendente; ele já cobrou).
- Duas formas de integrar pedido: **app do fornecedor** e **DSers** (processa no AliExpress; mapeia produto da loja ↔ AliExpress; envio em massa para a Shopify; seleção no AliExpress é produto a produto). Detalhe em `07-GRISI/relatos-de-aula.md`.
- O grupo usa o AliExpress **mais para minerar e importar produtos** com facilidade; o pedido real sai pela fornecedora.
- **Desconto da fornecedora para a HellCAT: US$4 em 3 itens e US$6 em 5 itens.** Se o desconto vier sobre o custo atual, a contribuição por pedido sobe US$4 (pack de 3) e US$6 (pack de 5), ≈ R$23 e R$34 (câmbio 5,75). Estimativa: CPA máximo do pack de 3 vai de ~R$125 para ~R$148 e do pack de 5 de ~R$247 para ~R$281. **Hipótese:** confirmar com a Ella se o desconto é sobre o preço unitário e se vale para todo pedido.

## 3. Criativos e imagens
- **Foto é 100% Claude + Magnific** (relato). Regra nossa: a imagem tem de representar o produto real (ver `00-MANUAL/30-criativos-com-ia.md`).
- Criativos em imagem ainda têm muito a explorar: testaram pouquíssimas variações. **Não há necessidade, neste início, de creators/UGC profissional.** Para escalar a nível alto pode vir a ser necessário (e fora do Brasil é uma barreira nova que o grupo ainda não enfrentou). **Isso reduz a prioridade do piloto de parcerias de conteúdo** (`00-MANUAL/33-parcerias-de-conteudo.md`): fica opcional e para depois de validar criativos de imagem.

## 4. Pontos de risco do relato (não adotar sem decidir com os mentores)
O usuário pediu para registrar "para termos de conhecimento". Dois trechos descrevem práticas que **não recomendo copiar** e por quê:
1. **"Pegamos tudo da gringa, até avaliação... se alguém reclamar a gente tira."** Avaliações copiadas de outras lojas são avaliações falsas para o cliente. Nos EUA a regra da FTC de 2024 proíbe avaliações falsas ou que não refletem experiência real, com multas; na UE a Diretiva Omnibus também proíbe [verificar o texto em fonte oficial antes de decidir]. Além do risco legal, há o risco de **bloqueio de conta** (Meta, Shopify Payments retém repasse/reserva) e de perder a confiança do cliente. Alternativa: avaliações **reais** de clientes (pedir após a entrega), UGC autorizado "Worn by the pack", e, até ter reviews, usar prova social honesta (nº de pedidos, política de devolução 30 dias).
2. **"É melhor copiar coisa de marca grande, ela nem liga."** Direitos autorais e de marca valem para qualquer tamanho; marca grande tem equipe jurídica e, quando acha, a Shopify/Meta derrubam. Copiar nome, logo, texto ou foto de marca (incluindo concorrentes pequenos) é o que nossas regras proíbem (`06-MARCA/`, anti-lookalike). Podemos **estudar a estrutura** e fazer o nosso.
Registrar como pendência para conversar com o Aure e os mentores: a posição do projeto sobre avaliações e imagens de terceiros.

## 5. Decisões e pendências
- Aguardar o novo formato de campanha por grupos de países (Grisi, hoje ou amanhã).
- Pedir ao Grisi: planilha com CPA ideal por país e custo do serviço (para fechar o break-even).
- Confirmar com a Ella: desconto de US$4/US$6, data da integração dos produtos, planilha completa de precificação.
- Medir venda do anúncio × orgânica com `utm_content={{ad.name}}` (`00-MANUAL/31-painel-proprio-shopify-meta.md`).
