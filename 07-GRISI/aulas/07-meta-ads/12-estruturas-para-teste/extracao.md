# Aula 12: Estruturas para Teste de Produtos (Meta Ads)

- **Módulo:** 7. Meta Ads
- **Quem fala:** Grisi
- **Duração:** 2h20
- **Na Hubla:** https://app.hub.la/m/LCJapOFZ0B2o0MQTcQdC/p/XlDTw2Ut
- **Etapa do roadmap:** 7. Meta Ads (ver [ROADMAP](../../ROADMAP.md))

> Extraído da legenda em português da aula, bloco a bloco, com o minuto do vídeo (hh:mm). Só entra o que foi dito na aula.
> 🇧🇷 = vale só para o Brasil (o foco do projeto é drop global, só Shopify).
> "⚠️ Nota minha, não da aula" = observação do Claude, separada do conteúdo da aula.

## Estruturas para Teste de Produtos (Meta Ads). 2h20. Parte 1 de 4 (00:00–00:50)
Quem dá a aula é o Grisi, mostrando ao vivo o gerenciador de anúncios de uma loja dele de **pesca** (público masculino). Ele avisa que vai mostrar primeiro a prática e depois montar um resumo técnico.

**📖 Glossário desta aula (o que cada termo quer dizer)**
• **Gerenciador de anúncios**: o painel da Meta (Facebook/Instagram) onde se criam e acompanham os anúncios.
• **Campanha → conjunto → anúncio**: os três níveis do Meta. A **campanha** define o objetivo (aqui, vendas). O **conjunto de anúncios** define público, orçamento e onde aparece. O **anúncio** (o "criativo") é o vídeo ou imagem que a pessoa vê.
• **Criativo**: a peça do anúncio (vídeo, foto, carrossel).
• **Interesse / direcionamento detalhado**: segmentação pelo que a Meta sabe que a pessoa curte (ex.: "cerveja", "Copa Libertadores").
• **Público aberto**: sem interesses, só país, idade e gênero; a Meta escolhe quem ver.
• **ABO** (orçamento no nível do conjunto): você define quanto cada conjunto gasta por dia.
• **CBO / Advantage+ campaign budget** (orçamento no nível da campanha): você dá um valor para a campanha e a Meta distribui entre os conjuntos.
• **Advantage+**: os modos automáticos da Meta, em que ela decide mais coisas sozinha.
• **Funil**: o caminho da pessoa: vê o anúncio, clica, vê o produto, adiciona ao carrinho, inicia o checkout, compra. "Topo" é o começo, "meio" é carrinho e checkout, "fundo" é a compra.
• **ATC** (Add to Cart, adição ao carrinho): quantas vezes alguém clicou em "adicionar ao carrinho". **Custo por ATC** = gasto ÷ número de ATCs.
• **IC** (Initiate Checkout, finalização de compra iniciada): quantas pessoas chegaram ao checkout (tela de pagamento). **Custo por IC** = gasto ÷ ICs.
• **Métricas de meio de funil**: ATC e IC. Ele as chama às vezes de "métricas de meio".
• **Conversão / venda**: compra concluída.
• **CPA** (custo por aquisição): quanto custou cada venda. Gasto ÷ vendas.
• **CPA ideal**: o CPA máximo que ainda deixa você com o lucro que quer. Cada produto tem o seu (depende de preço, custo e margem).
• **ROAS** (retorno sobre o gasto em anúncio): faturamento ÷ gasto. ROAS 3 = cada R$1 em anúncio trouxe R$3 em vendas.
• **Margem**: o que sobra depois de pagar produto, anúncio e taxas.
• **Validar**: ter evidência de que um público, criativo ou produto vende com lucro de forma repetida.
• **Otimizar**: ajustar (cortar, aumentar verba, trocar) com base nos números.
• **Escalar**: aumentar o investimento num público ou criativo que já deu certo.

**Para que serve esta estrutura (00:00–00:06)**
• Tema escolhido porque, nas caixinhas de perguntas dele, muita gente tinha dúvida de **teste de criativo e teste de público**.
• "Tudo que vai ser tratado aqui serve para esses três tipos de campanhas": criativo em **vídeo**, em **foto** e **catálogo**. "Essas estruturas... servem para a validação de qualquer produto, qualquer estratégia de campanha e qualquer tipo de criativo."
• Ele separa o assunto em três: teste de público, teste de criativo e otimização desses testes.
• Lembra que nem todo mundo tem caixa para testar muitos criativos de uma vez, e por isso vai mostrar formas de testar com controle de dinheiro.
• (00:02) Sobre margem que oscila (20% num dia, zero no outro): é questão de "otimização de orçamento", tema que ele deixou para outra aula gravada num dia em que precise fazer isso ao vivo.

**As campanhas de teste da loja (00:06–00:10)**
• Ele mostra a lista de campanhas de teste dessa conta: **27/05, 06/07, 12/08, 27/08, 23/09, 15/10, 12/11 e 09/12**. "Estão numerados... tem sete, mas na verdade são oito." Quase todas tiveram venda.
• "A estrutura é validada... Caso você não consiga validar algo, muito provavelmente o problema não vai estar na estrutura... mas sim no seu criativo, às vezes no seu produto." Diz que usa a mesma lógica nas outras quatro operações dele.
• **Por que há um intervalo entre um teste e outro**: nesse meio tempo ele sobe outras campanhas em cima do que o teste mostrou (público ou criativo que funcionou), e também porque o público "perde performance" com o tempo e precisa ser renovado. O teste novo serve para achar o conjunto que vai substituir o que cansou.
• Nome: ele chama de "teste de público", mas diz para pensar como **"teste de público + teste de criativo"**, porque a mesma campanha testa os dois juntos.

**Quantos conjuntos (00:10)**
• Ele começa sempre com **5 conjuntos**. "Colocar cinco conjuntos na campanha é regra? Mano, não é regra." Pode ser 3 ou 12. "Imagine ele como uma variável X", que depende do dinheiro que você tem para o teste.
• Cada conjunto é um grupo de interesses e ele nomeia por número ("Interesses 7", "Interesses 9"...). Alguns alunos preferem nomear pelo tema do grupo.

**Quantos criativos por conjunto (00:12–00:14)**
• No teste de 06/07 ele usou **4 criativos** em cada conjunto. Mínimo que indica: **2**.
• O porquê: com 1 criativo só, pode ser que o público seja bom e o criativo é que não combine com ele. Com mais de um, "a probabilidade de você acertar um formato de criativo para aquela segmentação... tende a ser maior."
• A Meta **nunca divide a verba igualmente** entre os criativos de um conjunto, "seja em ABO, seja em CBO, seja em Advantage". Por isso a análise tem que ser feita também abrindo cada anúncio, não só olhando o conjunto. No exemplo, dentro de um conjunto 3 criativos venderam e um teve desempenho pior.

**Idade e gênero no teste (00:14)**
• Os primeiros testes ele fez com **25 a 65 anos**. Nos seguintes, já com dados, foi percebendo que o público dessa loja era um pouco mais velho e recortou a idade.
• Regra: se você já tem dados, recorte idade e gênero desde o teste, olhando qual faixa traz **ATC e IC mais baratos**. Loja só para homem = só homem; só para mulher = só mulher; produto unissex fica com os dois, e o ajuste por gênero vem depois.

**Como ele monta cada grupo de interesses (00:14–00:20)**
• Ele escolhe um **interesse-base** e a partir dele monta o resto.
• Raciocínio na loja de pesca: "Minha loja é para público masculino... O que o público masculino gosta de fazer?... Homem gosta de beber." O produto não tem nada a ver com bebida, mas o público tem.
• Por quê: muita gente segmenta só pelo óbvio (o próprio nicho) e enfrenta "um leilão mais caro". Interesse não óbvio pode atingir "uma parcela de público que ninguém nesse nicho vai estar anunciando".
• **Passo a passo no gerenciador**: no conjunto, em "Direcionamento detalhado", digite o interesse-base ("Bebidas alcoólicas") e clique em **"Sugestões"**. Aparecem interesses ligados. Ele selecionou: cerveja, Brahma, Budweiser, Campari, chope, Corona, happy hour, Heineken, Jack Daniel's, Stella Artois (na legenda saiu "Kohl, Stellar Poir"). Deixou outros de fora "porque isso vai de feeling".
• **Quantos interesses?** "Não tem um número mínimo nem um número máximo." Ele olha o **"Tamanho estimado do público"** que a Meta mostra ao lado: nesse conjunto, **31,7 a 37,3 milhões** de pessoas. Dê preferência a interesses com público grande, porque facilitam escalar depois.
• Contou ao vivo: o conjunto "Interesses 9" tinha **12** interesses; o "Interesses 8" tinha **16**, com tamanho de público parecido.
• Outro grupo: "Homem gosta de futebol": Vasco, Flamengo, Cruzeiro, campeonatos, Copa Libertadores, Copa do Mundo. Depois ele isolou "Libertadores" num conjunto só e "vendeu para cacete".
• Pergunta de aluno: muitos interesses atrapalham com orçamento baixo? "Não necessariamente... o orçamento do conjunto vai ser condicionado não à quantidade de interesse... mas ao seu CPA ideal."
• Teto que ele sugere, "que também não é uma regra": até uns **20 interesses**. "Mais de 20 eu já acho que fica muito."

**Orçamento do teste: CPA ideal ÷ 3 (00:32–00:36)**
• Nessa loja o CPA ideal está entre **R$80 e R$120**. Por isso o orçamento inicial é **R$26 por conjunto** (5 conjuntos = **R$130/dia**).
• A regra que ele ensina: **orçamento diário do conjunto = CPA ideal ÷ 3**. Por quê: em 3 dias o conjunto gasta mais ou menos um CPA ideal; se sair 1 venda nesse período, aquele conjunto deu lucro. A campanha inteira pode estar no prejuízo, mas "a gente está buscando em um teste, o quê? O lucro no conjunto."
• "Tendo um conjunto validado... dá pra você fazer tanta campanha... que um conjunto validado só basta."
• Pergunta: e testar já com o CPA ideal cheio por conjunto? É possível, mas veja a conta dele: CPA ideal R$40, 5 conjuntos a R$40 = **R$200/dia**; em 3 dias são **R$600**, e você precisaria de umas 15 vendas para não ter prejuízo. Com orçamento alto "a tendência é você... desligar esse conjunto mais rápido", e muitas vezes o conjunto só melhoraria no 4º, 5º ou 7º dia. "Ninguém aguenta colocar 40 reais de teste por conjunto e deixar a campanha rodar sete dias." Ele diz ter visto "muita gente queimar a grana" assim.
• Se você tem pouco caixa: calcule quanto pode investir, quantos testes quer fazer e quanto cada teste pode gastar por dia, e defina o número de conjuntos a partir disso.

**Caso 1: o teste de 06/07, passo a passo (00:20–00:44)**
• Começou com cerca de R$21 (gastou R$17 no 1º dia por ter começado tarde).
• Dos 5 conjuntos, **2 venderam: "Interesses 8" e "Interesses 9"**. Os outros 3 gastaram quase R$100 cada sem vender. Ele deixou porque estavam com ATC e IC e o CPA ideal é alto (com CPA de R$113 ele tem ROAS de 3,27, "uma margem saudável").
• **Primeiros 6 dias (06 a 11/07)**: 3 vendas, **CPA R$193,98**, **ROAS 1,79**, prejuízo. "Qual que é a tendência de uma pessoa?... Eu vou desligar tudo."
• Mas olhando só os 2 conjuntos que venderam, o ROAS era **3,62** (Interesses 8 com **3,19**, Interesses 9 com **3,95**), ou seja, lucro. Os 3 ruins é que puxavam a média para baixo.
• **No 7º dia (sexta-feira, 12/07)** ele desligou os 3 conjuntos sem venda e deixou os 2. Nesse mesmo dia os dois venderam e o ROAS da campanha já subiu de **1,79 para 2,94**.
• Na semana seguinte (12 a 19/07) o investimento nesses conjuntos "praticamente quintuplicou" (na 1ª semana tinham gastado cerca de R$200 e R$150).
• Em 14 dias, a campanha saiu de **ROAS 1,79 para 3,96**.
• "Você não validou nada antes de sete dias. Antes de sete dias você... está pré-validando." Exceção: se você aumentou o orçamento antes disso e o volume de vendas acompanhou.
• "Se você for ansioso, você vai tomar uma cacetada de decisão errada."
• Pergunta: quanto gastou até virar? R$581 nos primeiros dias, mas ele diz que não precisa gastar isso: em 3–4 dias já dá para ter uma base.
• **O sinal que estava lá desde o começo**: nos 3 primeiros dias, o conjunto "Interesses 18" (é como ele chama um dos que venderam nesse trecho) tinha o **custo por ATC e por IC mais baixos de todos**. No fim, foi o melhor: **12 vendas a CPA de R$90**. O outro que vendeu tinha métricas de meio parecidas com as dos ruins e terminou com CPA mais caro e ROAS menor. Conclusão dele: "Nos primeiros três dias de campanha você consegue ter uma noção de quais vão ser os conjuntos que vão ser validados... através das métricas de adição ao carrinho, de finalização de compra."
• Por que deixou os 3 ruins rodarem tanto: as métricas de meio estavam parecidas com as dos bons (o "Interesses 10" tinha custo por ATC só R$9 mais caro e até mais valor em carrinho). Mas o custo por IC deles estava mais caro, e ele admite que "poderiam ter sido cortados há um tempo". Deixou porque pensou "se sair uma venda, eu tô tendo lucro no conjunto". "Isso vai muito de feeling."

**Caso 2: o teste de 15/10 e a regra de corte por tempo (00:44–00:50)**
• 1º e 2º dia: venda no mesmo conjunto, ROAS 3,38. No 3º dia ele já tinha aumentado o orçamento desse conjunto (de cerca de R$25 para R$41). Nos 3 primeiros dias, esse conjunto estava com **CPA R$45 e ROAS 8**, enquanto a campanha toda estava com ROAS 2.
• Um conjunto ("31") ficou **2 dias sem nenhum ATC**. No 3º dia ele já estava desligado.
• **Regra: 2 dias sem ATC, corta.** "Dava até pra ter cortado antes": com **1 dia e ¾**. Exemplo: campanha ligada à meia-noite do dia 15; se às **18h do dia 16** não houve nenhum ATC, pode cortar. (Ele divide o dia em 4 blocos de 6h: 6h, 12h, 18h, 24h.)
• Os outros conjuntos continuaram porque as métricas de meio estavam parecidas com as do que vendeu (que até tinha ATC mais caro). Um deles foi desligado no 4º dia, e ele começa a explicar o motivo, que continua na parte 2.

## Estruturas para Teste de Produtos (Meta). Parte 2 de 4 (00:50–01:42)

Termos novos desta parte:
• **Duplicar:** copiar uma campanha ou um conjunto dentro do gerenciador. A cópia nasce do zero para o Meta e passa de novo pela fase de aprendizado.
• **Fase de aprendizado:** os primeiros dias de uma campanha ou conjunto, quando o Meta ainda está descobrindo para quem entregar o anúncio. Nesse período os resultados oscilam.
• **Isolar:** tirar um elemento (um interesse, um criativo, uma faixa de idade) de dentro de um conjunto e colocá-lo sozinho num conjunto novo, para ver se ele funciona por conta própria.
• **Público aberto:** conjunto sem nenhum interesse escolhido. O Meta decide para quem mostrar.
• **Advantage+ audience (público Advantage+):** opção do Meta que deixa ele entregar também para pessoas fora do público que você definiu.
• **Catálogo:** anúncio que puxa os produtos direto da loja (foto, nome e preço), em vez de um vídeo ou imagem feitos à mão.
• **CTA (chamada para ação):** o botão do anúncio, como "Comprar agora", "Saiba mais" ou "Obter oferta".
• **Fadiga do criativo:** quando o mesmo anúncio roda por muito tempo, o público cansa dele e o resultado cai.
• **Conversão do checkout:** de quem chega ao checkout, quantos de fato pagam.

**1. Continuação do caso de 15/10 (00:50)**
• O conjunto "Interesses 32" tinha métricas parecidas com as dos outros, mas **zero IC** (ninguém iniciou o checkout). Foi desligado no 4º dia.
• Os outros conjuntos foram cortados por volta do 6º dia. Nesse ponto a campanha estava com CPA de R$256 e ROAS de 1,41, ou seja, no prejuízo.
• O conjunto que ficou ("Interesses 35") fez 9 vendas. Ele chegou a ROAS 4,54 e depois 5,54 até 31/10. Depois caiu e também foi cortado.

**2. As 7 campanhas que ele montou a partir do "Interesses 35"**
A ideia foi pegar o conjunto vencedor e testar variações dele em campanhas novas:
• Isolamento de interesses: deu ruim, cerca de R$20 gastos em cada um.
• Teste de criativo e isolamento de criativo.
• Otimização.
• Isolamento de idade 25–34: foi a única que deu bom, com ROAS de 2,73. Segundo ele, essa campanha pagou todas as outras, e no geral ficou mais ou menos no zero a zero.
• Frase dele: "isso aqui é a realidade". Nem todo teste vira escala.

**3. Por que ele cria campanha nova em vez de duplicar igual**
• Duplicar a campanha idêntica, lado a lado (duplicação horizontal), nunca funcionou para ele. Tentou 3 vezes.
• Por isso, toda cópia que ele faz muda alguma coisa: o criativo, a segmentação, o posicionamento, o gênero ou a idade.

**4. Quando cortar um conjunto (perguntas dos alunos)**
• Ele normalmente não mata no 3º dia, porque tem caixa para esperar. Só corta cedo quando as métricas do meio do funil estão "horrorosas".
• **Regra para matar:** gastou de 40% a 50% do CPA ideal e não teve nenhum ATC (ninguém adicionou ao carrinho).
• Público aberto não funciona na loja de pesca dele. Ele testou muitas vezes.
• Sobre o Advantage+ audience: o Meta entrega para gente fora do que você configurou. Só mantenha se CPA, ROAS e as métricas do meio estiverem bons.

**5. Por que dividir o CPA por 3 no orçamento**
• Um aluno contou que gastou cerca de R$600 com orçamento igual ao CPA cheio por conjunto (CPA de R$55, para uma margem de 20%) durante 4 dias. Teve 1 venda.
• Resposta do Grisi: 99% das pessoas não têm a experiência, o tempo e o caixa para testar assim. Por isso ele divide por 3. Pode ser por 2 ou por 4, não é regra fixa. O tempo de teste é um dos fatores mais importantes.
• Outro aluno comentou que consultorias pagas ensinam a testar com CPA cheio e queimam dinheiro. O Grisi respondeu: "nada do que eu falo... levem como uma regra absoluta". O importante é entender a lógica.

**6. Quando e quanto subir o orçamento**
• Depois de 2 conversões com CPA saudável e ROAS alto.
• No começo, sem agressividade. Exemplo dele: de R$30 para R$52 ou R$60 por dia (no máximo o dobro).
• O objetivo de subir é "mais vendas em menos tempo".
• Reativar uma campanha antiga faz ela voltar à fase de aprendizado, igual a duplicar. Ele prefere reativar a original e dar 3 a 4 dias para ela.
• Frase dele: "Às vezes você vai cortar a campanha... pela conjuntura... mas sempre vai ter alguma variável... que te trouxe um resultado bom." Ou seja, mesmo numa campanha cortada, procure o que funcionou (um público, um criativo, uma idade) e reaproveite.

**7. Exemplo com CPA de R$60 (as faixas de custo que ele usa)**
• Orçamento do conjunto: 1/3 do CPA, ou seja, R$20 por dia.
• **Custo por ATC saudável:** de 10% a 30% do CPA, no máximo 40%. Com CPA de 60, 40% dá R$24.
• Se gastou R$24 e não teve ATC: alerta amarelo. Dá para deixar rodar até mais ou menos metade do CPA (R$30–35, cerca de 1 dia e ¾). Se ainda assim nada, mata, desde que os outros conjuntos estejam tendo ATC.
• **Custo por IC saudável:** de 30% a 50% do CPA, no máximo 60%.

**8. Quanto tempo deixar o teste rodando**
• Um aluno disse que valida com R$7 por dia. O Rafael respondeu que um teste mais longo mostra em que dia da semana o público compra (por exemplo, sexta à noite). Por isso tente manter rodando por 7 dias os conjuntos que estão razoáveis.
• Magno contou que os criativos mudam de um teste para outro (no começo AD7, AD11, AD1, AD10; nos recentes AD22, AD26, AD30). Os interesses ele guarda numa planilha.

**9. Como testar criativos (01:14)**
Dois jeitos:
• Vários criativos dentro do mesmo conjunto (sai mais barato).
• 1 criativo por conjunto.

Exemplo da Casio, mostrado no gerenciador:
• O conjunto começou em 29/11 com dois criativos, AD30 e AD31. O AD30 foi muito melhor.
• Ele desligou o AD31 para o Meta não passar a verba para ele mais tarde.
• Depois testou o AD31 sozinho, num conjunto duplicado chamado "Casio AD31": gastou R$30 e não teve nenhum ATC.
• Casio é um público já validado. O AD25 sozinho também performou.
• **Regra:** 1 criativo por conjunto só depois que o público já está validado.

A conta do orçamento:
• 20 criativos, cada um num conjunto de R$26, dariam R$520 por dia. Não é viável.
• O jeito dele: 5 conjuntos com 4 criativos cada, R$130 por dia. Depois fica com os 2 melhores, duplica e isola.

Exemplo do Otto (outro mentor):
• Com 10 criativos e 5 públicos, fazer uma campanha por criativo daria 10 campanhas e 50 conjuntos. Em vez disso ele faz 3 campanhas com 3 criativos por conjunto e analisa no nível do anúncio.
• Segundo o Otto, um criativo cansa em cerca de 2 semanas. Desligando ele, a campanha volta a performar.
• O Grisi hoje duplica o conjunto e isola os criativos que receberam pouca verba, para dar chance a eles.
• Magno: um criativo vencedor pode ser reaproveitado em públicos novos ("tenho certeza que vai dar bom").

**10. Público aberto x público de interesse (01:24)**
• São públicos diferentes. Um criativo que ganha no aberto não necessariamente ganha no de interesse, e o contrário também vale.
• No aberto, o que você aprende é só gênero, idade e posicionamento.

Ele mostrou outra operação que roda toda em público aberto mais catálogo (01:28):
• Formatos usados: carrossel sem preço, apresentação multimídia sem desconto e com desconto, carrossel com preço e imagem única.
• 14 conjuntos ativos.
• Os mesmos três públicos de base (caneta, gastronomia e "interesses 25") em 3 campanhas. A única diferença entre elas é o CTA: "Comprar agora", "Saiba mais" e "Obter oferta".
• Começaram em 05/12 e rodaram 7 dias. Deu diferença grande entre elas. Alguns conjuntos chegaram a ROAS 3 e acima de 4, e o "Obter oferta" estava promissor.
• **Texto do catálogo:** deve ser genérico, porque serve para todos os produtos. Exemplos: troca e devolução, frete grátis, % de desconto, condição exclusiva, compre 1 leve 2.

**11. Perguntas dos alunos (01:32)**
• Ele julga pelo **custo por ATC** (10% a 30% ou 40% do CPA), não pela quantidade de ATC. O corte final é pelo CPA e pelo ROAS.
• Aluno: 35 ATC, 7 IC (1 checkout a cada 5 carrinhos) e nenhuma venda, numa loja com oferta. O problema está entre o carrinho e o checkout, ou na conversão do checkout, no preço, na oferta ou na credibilidade. O Daniel Fonseca apontou a conversão do checkout. O Grisi olha o IC e a taxa de conversão do checkout. 🇧🇷 Ele cita a CartPanda e a Yampi; no global isso é o checkout da Shopify.
• Como escalar um produto por muito tempo: dá para testar ofertas e ângulos de preço (por exemplo, compre 1 leve 2). Mas o mais importante é girar criativos e públicos, com testes de público frequentes.
• Aluno com oferta "compre 1 leve 3" (cerca de 100 mil em vendas, margem abaixo de 10%) subiu o preço em US$2 depois que o fornecedor aumentou o custo e nada mudou. O Grisi disse que só daria para responder de verdade olhando a conta dele. O Otto ajustou ticket, ângulo e formato do criativo ao longo de meses. Para ele, US$2 é irrelevante: mude o ângulo ou o preço (para cima ou para baixo) de verdade e deixe pelo menos 7 dias do mesmo jeito.

## Estruturas para Teste de Produtos (Meta). Parte 3 de 3, final (01:42–02:20)
(Eram 4 partes no plano, mas o fim da aula coube em uma só.)

Termos novos desta parte:
• **Ticket médio:** quanto cada cliente gasta, em média, por pedido.
• **Order bump:** produto extra oferecido com um clique dentro do checkout.
• **Upsell:** oferecer uma versão maior ou mais cara depois que a pessoa decide comprar.
• **Downsell:** oferecer algo mais barato para quem recusou a oferta principal.
• **Cross-sell:** oferecer um produto complementar (que combina com o que ela está comprando).
• **Métricas de topo:** as que medem o começo do funil, antes do site. **CPM** é o custo para mostrar o anúncio mil vezes, **CPC** é o custo por clique e **CTR** é a porcentagem de quem viu e clicou.
• **Pixel:** código do Meta instalado na loja que registra quem viu, adicionou ao carrinho e comprou. Quanto mais vendas ele já registrou, mais "dados" a conta tem.
• **BM (Business Manager):** a conta empresarial do Meta onde ficam as contas de anúncio e o pixel.
• **Checkout de 1 etapa x 3 etapas:** de 1 etapa é tudo numa página só. De 3 etapas divide em dados pessoais, entrega e pagamento.

**1. Aluno com margem oscilando (01:42)**
Ele tem oferta "compre 1 leve 3", margem abaixo de 10% e resultado que oscila muito. O Grisi listou o que revisar, nesta ordem:
1. Precificação. Se mudar, deixe pelo menos 7 dias do jeito que mudou antes de analisar, e não mude de novo porque um dia foi ruim.
2. Oferta.
3. Criativo. Talvez exista um criativo diferente do atual que resolva.
4. Estrutura da loja.
5. Aumentar o ticket médio para ter margem mais saudável, com order bump, upsell, downsell e cross-sell.

Também olhar para dentro da operação, começando pela conversão do checkout. A do aluno era de 20% a 30%. O Grisi disse que "não é tão baixo", mas dá para buscar uma melhor.

**2. Não depender só do Facebook (01:44)**
• O aluno roda só no Facebook e teve dia com 40% de margem, prejuízo no dia seguinte e depois zero a zero, mesmo com CPM e CPC tranquilos.
• O Grisi: diversificar as fontes de tráfego ajuda a ter um resultado mais constante, porque o Facebook "é completamente instável". Ele cita que, nos dias da aula, o Facebook estava com instabilidade e quem dependia só dele sofreu.

**3. Criativo chinês x criativo autoral (01:46)**
• O aluno é do nicho automotivo. Os criativos que mais vendem e duram são vídeos chineses (de fornecedor) que ele edita bem. Os que ele grava com a camisa da loja (estilo review ou explicando o produto) trazem algumas vendas, mas sem o mesmo impacto.
• Dica do Grisi: "fazer um criativo igual ao chinês, mas autoral", ou seja, copiar o formato que funciona gravando com o próprio produto.

**4. Não mexer no orçamento olhando só 1 ou 2 dias (01:48–01:50)**
• O aluno teve 2 dias de lucro (o segundo com 40% de margem), aumentou o orçamento e tomou prejuízo no outro dia.
• Regra do Grisi: "Não faça um aumento ou uma diminuição só pela entrega de resultado que o conjunto te trouxe num dia e num dia antes." Olhe também os últimos 4 dias e os últimos 7 dias. Isso diz se o aumento é saudável e quanto aumentar ou diminuir, porque pode ter sido um dia muito bom esporádico.

**5. CTR no teste de criativo (01:50)**
• Na visão dele, o CTR tem que estar acima de 1%. Acima de 2% é sempre melhor.
• Mas é métrica de topo. Ele tem vários criativos com CTR baixo que vendem com CPA e margem bons. "Pra ser 100% sincero, eu não olho muito pra CTR."

**6. Advantage+ distribuindo verba fora da idade escolhida (01:52)**
• Pergunta: num conjunto Advantage isolado por idade, no começo 80% da verba ia para a idade escolhida. Depois de subir o orçamento, passou a dividir igual entre as idades. É normal?
• Resposta: sim, nos primeiros dias a distribuição é desigual. Com o tempo o conjunto tende a entregar mais para a faixa que é melhor. Se quiser forçar antes, duplique e segmente o conjunto só para aquela idade.
• Outra pergunta (02:00): como impedir o anúncio de aparecer para quem você não quer? Resposta: com Advantage+ você fica "refém" de o Meta entregar em algum momento para quem você não quer. Mas, olhando um período maior, a faixa escolhida é a que mais recebe, só que leva tempo.

**7. Advantage+ que "não vira" (01:52–01:54)**
• Pergunta: um aluno tem 3 criativos que foram validados no passado e morreram porque ele não soube otimizar. Vale testar de novo? E o Advantage+ dele "não vai de jeito nenhum".
• Resposta: tem operação e produto em que o Advantage+ não funciona. Na primeira operação que ele mostrou (a de teste de público), "pode fazer pacto" que não vai.
• Ele começou a perceber que um fator crucial são os **dados de conversão do pixel**. Numa operação o Advantage+ só começou a funcionar depois de uns 8 meses rodando.
• Um aluno opinou (02:00) que depende mais da BM, da conta de anúncios e da "popularidade" do pixel do que da operação. O Grisi concordou: "Tem isso também."

**8. Caso da conversão de checkout de 8% (01:54–01:58)**
• O aluno do teste de R$600 corrigiu os números: na campanha inteira foram 35 ATC, 15 IC e 2 vendas. A conversão do checkout dele estava em 8%.
• O Grisi: a proporção entre IC e ATC está legal, mas a conversão do checkout "está horrível". Pode ser precificação, credibilidade do checkout ou o formato do checkout.
• 🇧🇷 Sugestão dele: testar o checkout de 3 etapas na CartPanda (o aluno usava de 1 etapa) ou testar a Yampi.
• 🇧🇷 Relato do Davi (aluno): na CartPanda a conversão de checkout dele era 15% a 16%, e um conhecido do mesmo nicho disse que era "padrão de nicho". O Grisi disse que estava errado. Ele trocou para a Yampi com 3 etapas e foi para 25% a 30%.
• O Grisi completou: a média do Davi parecia 15%, mas tinha muitos dias de 7% a 8%, e dias esporádicos altos puxavam a média para 12% a 13%. A loja e os criativos do Davi eram muito bons, mas a oferta não era a melhor. Só trocar a oferta e o checkout foi "determinante".
• Também sugeriu pensar se vale manter a oferta atual: às vezes mudar um pouco a oferta permite usar um checkout melhor.
• Checkout de 1 etapa para público mais jovem? "Só testando." Não dá para prever por público ou idade.
• Para o global: o formato de checkout e as plataformas citadas são do Brasil. O que vale para nós é o princípio: medir a conversão do checkout, saber que 8% é muito ruim e que o Grisi chama 20% a 30% de "não tão baixo".

**9. TikTok ou Facebook para marca nova? (02:00)**
• Pergunta: marca nova de saúde nasal, produto que chama atenção. Começa no TikTok Ads?
• Resposta: "vou te dar uma resposta muito chata": testaria os dois.

**10. Instagram influencia na venda? (02:02–02:04)**
• O Grisi: não é tanto confiança, é **conexão** do cliente com a marca. Quanto mais conectado o trabalho nas redes, melhor, e isso impacta a conversão.
• Mas, com bom produto, boa oferta e um Instagram "minimamente apresentável", não é o que muda o jogo da operação.

**11. Loja "feia" que vende: a estrutura tem que conversar com o público (02:04–02:18)**
• O aluno automotivo comparou a sua loja com uma concorrente do mesmo nicho (na legenda aparece como "Jeta Shop" ou "Jota Shop", não deu para confirmar o nome). Segundo o aluno, ela tem mais de 500 anúncios na biblioteca porque testa muito produto, e o Instagram dela é fraco. Mesmo assim escala muito.
• O Grisi achou o site dela "horrível", mas explicou: tem nicho e produto que **pede** estrutura simples. O público dela é quem anda de carro popular (ele cita Polo 2008 e Fiat Uno), que segundo ele é 92% da população brasileira. Uma loja com branding muito elaborado pode fazer esse cliente pensar "isso aqui não conversa comigo".
• O que essa concorrente tem e o aluno não: rotatividade altíssima de criativos e de produtos testados, e uma comunicação que conversa melhor com o público.
• Ele diagnosticou que o aluno está errando na análise e na otimização das campanhas: "não é normal" ter 40% de margem num dia e prejuízo no outro.
• O nicho automotivo, segundo ele, exige testar e validar muito produto e muito criativo.
• 🇧🇷 Ele mostrou na tela as classes sociais do Brasil por renda familiar (classe A a partir de cerca de R$26 mil; classe B de R$7 mil a R$12 mil) e disse que o público do aluno é classe C/B. Quem é classe A compra direto no AliExpress ou em loja física.
• Outros exemplos citados (nomes como saíram na legenda): "Corato" tem site simples, mas conversa muito bem com o público dela (homens e mulheres de 30 anos para cima, classe B/C) e vende muito até no Mercado Livre. "Blox" é visualmente muito melhor. "Melhor pra quem? Pra que público?" Os clientes da Blox não comprariam na Corato.
• **Regra da aula:** a estrutura da loja (site, Instagram e criativos) tem que ser moldada para o público-alvo, não para ficar bonita.

**12. Última pergunta (02:18)**
• Conjunto com ATC custando R$36, CPA ideal de R$60, no 2º dia. Desliga?
• O Grisi: deixaria rodar até a metade do dia seguinte. Se não melhorar, corta.
• (Pela faixa da parte 2, R$36 é 60% do CPA, acima do teto de 40%.)

**Resumo da aula 12 (regras ditas por ele)**
• Orçamento de teste: CPA ideal ÷ 3 por conjunto (pode ser ÷2 ou ÷4, não é regra absoluta).
• 5 conjuntos por teste, pelo menos 2 criativos por conjunto. 12 a 16 interesses por conjunto, no máximo cerca de 20.
• Custo por ATC saudável: 10% a 30% do CPA, teto de 40%. Custo por IC saudável: 30% a 50%, teto de 60%.
• Matar o conjunto: gastou 40% a 50% do CPA sem nenhum ATC.
• Subir o orçamento: depois de 2 conversões com CPA bom, no máximo o dobro, olhando os últimos 4 e 7 dias.
• Nunca duplicar idêntico: toda cópia muda uma variável.
• Manter rodando 7 dias quando estiver razoável. Depois de mudar preço ou oferta, esperar pelo menos 7 dias.
• Criativo isolado só depois que o público já está validado. Um criativo cansa em cerca de 2 semanas (Otto).
• CTR acima de 1%, mas o que decide é o CPA e o ROAS.
• Advantage+ depende muito dos dados do pixel e da conta.
• A conversão do checkout é a primeira coisa a olhar quando tem ATC e IC mas não tem venda.
