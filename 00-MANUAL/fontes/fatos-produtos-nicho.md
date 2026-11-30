---
tags: [fonte, analise]
---
# Pesquisar, escolher e validar produtos e nichos no SistemaBaseX

Caminho-base: `/home/user/VTURB/02-BASEX/sistema/SistemaBaseX/`. As abreviações usadas abaixo:
- **CONH** = `02. Conhecimento`
- **SK** = `03. Skills`
- **TXT** = `/home/user/VTURB/02-BASEX/texto/`
- **OPD** = `CONH/Operação Dropshipping`

O pedido citava `Minhas Lojas/` dentro do vault. Essa pasta existe, mas está vazia. Os documentos "Aula 1", "Doc …" e "Bloco 06" estão em TXT.

---

## 0. A tese central do método

**Produto/oferta primeiro, nicho depois.** (`OPD/Definição de nicho/Requisitos de definição/Ordem de análise de oportunidades.md`)
- A ordem é: (1) identificar a oportunidade no nível produto/oferta; (2) definir o nicho ou esteira. "O primeiro puxa o segundo."
- Escolher o nicho antes leva a pegar "o produto menos pior" do nicho. Também leva à loja "semi-genérica": nichada, mas refém da validação de um produto numa esteira grande.
- Exemplo citado: uma loja de acessórios femininos pronta e sem produto foi apagada quando surgiu a oportunidade de um produto. Virou a loja de relógios, "6M de faturamento em 12 meses".
- "Teoria do carro vermelho": quem procura só carros azuis nunca nota os vermelhos.

**Não validar nicho em loja genérica.** (`Definição de Nicho.md`)
- A loja genérica impede isolar a culpa do produto. Os fatores que contaminam o teste são:
  - comunicação fraca;
  - ambiente que não converte;
  - falta de domínio do nicho;
  - comparação de preço com marketplace;
  - ausência de conteúdo autoral;
  - baixo investimento no teste.

**Produto × execução.** (`Requisitos de definição.md`)
- Produto fraco com execução ideal dá resultado satisfatório ou "0 a 0".
- Produto forte com execução fraca dá resultado negativo.
- Os dois precisam estar juntos.

**Postura da Doc Introdução e da Doc Conceitos** (TXT)
- O maior esforço é estratégico, não financeiro: qual nicho, qual comunicação, qual persona, qual oferta.
- Venda é decisão de custo de oportunidade: o cliente europeu pode gastar €60 em jantar, roupa, viagem ou poupança. "Você não vende produto, vende prioridade."
- "O jogo não é barato vs caro, é vale a pena vs não vale."

---

## 1. Como achar ideias

**1.1 As 4 fontes (+1)** (`CONH/Produtos & Oferta/01. 4 Fontes de Ideia de Produto.md`, origem Aula 18 "Pesquisa de Oportunidades"; 2h; nível iniciante)
1. **Loja antiga sua.** Produtos que já se destacavam. Você já conhece a persona e possivelmente o fornecedor.
2. **Loja-espelho.** Uma marca que você admira ou consome.
3. **Senso comum e persona próxima.** Você, amigos e família, e tendências regionais (Natal, volta às aulas, virais).
4. **Mercado puro (cego).** Vá ao "Disparo" com estes filtros: Shopify, 10+ anúncios ativos, last seen recente, idioma EN ou país da UE. Role a tela, ache o padrão e escolha o segmento.
5. **Quinta fonte (Bryan Santos), YouTube sem Premium.**
   - Use os 3 pontinhos do anúncio e "ver mais anúncios deste anunciante", com VPN do país-alvo.
   - Pensada para LATAM.
   - Complemento: "Gap temporal Brasil-LATAM", ou seja, recriar produtos que escalaram no BR 2-3 anos antes.

**Fluxos**
- Com ideia: ideia → GPT com agente de palavras-chave → palavras nativas da UE → Disparo por palavra-chave → 10+ lojas similares → análise.
- Sem ideia: Disparo com filtros → rolar → segmento atrativo → voltar ao fluxo 1.

**Saída esperada:** 5+ candidatos de nicho, com 3+ referências cada e pré-julgamento de qual tem mais chance.

**Palavras-chave**
- Use o GPT, não o Google Tradutor: "GPT entende como nativo pesquisa, tradutor não".
- Na mineração, use termos em inglês e na língua de cada país. O exemplo oficial é `men's watch, watches, montre homme, herrenuhr`.
- Termo genérico demais ("watches") traz smartwatch, joalheria e loja de departamento. Termo com o produto inteiro ("men's watch") vem mais limpo. (`SK/136`)

**1.2 Ferramentas e fontes**
- **Acervo de Nichos BaseX** (`SK/113`).
  - É o mesmo "Repositório de Nichos" do site. Traz nichos, lojas, anúncios no ar, dias no ar, apps detectados e dossiês loja a loja.
  - Levantamento de 10/11/2026: 15 nichos, 2.532 lojas, 692 dossiês, sem veredito. Esses números mudam a cada levantamento.
  - Comandos: `nichos`, `nicho <slug>`, `lojas <slug>`, `dossies`, `dossie <dominio>`, `veredito`, `buscar <termo>`.
  - Trilhos: Descoberta rara (WILDCARD), Explodindo agora (BREAKOUT), Escalando, Perene funciona sempre (EVERGREEN) e Consolidada. 829 de 2.532 lojas estão sem trilho, então use o filtro para explorar, nunca para fechar a lista.
- **Mineração na biblioteca de anúncios** (`SK/136`): ver 2.4.
- **Benchmarking** (`OPD/Estudos pré estruturação/Benchmarking/benchmarking.md`). Ferramentas citadas, em material genérico:
  - Google Trends;
  - SimilarWeb;
  - Semrush e Ahrefs;
  - Instagram, LinkedIn e TikTok;
  - marketplaces (Amazon, Shopee, Mercado Livre) para preço e diferenciação.
- **Persona sem contato direto** (`Estudo de Persona.md`): Google Analytics, Insights de Facebook e Instagram, relatórios da Shopify, SEMrush/Ahrefs/SimilarWeb, avaliações e comentários, Reddit, Quora e grupos de Facebook.

**1.3 Recomendação "pessoal" do autor** (`Requisitos de definição/Recomendações pessoais/Recomendações pessoais.md`)
- Saturação não é do nicho nem do produto, é da **comunicação no topo de funil**. Só performa em larga escala a loja que se estabeleceu primeiro ditando o estilo.
- Em 2023-24, muita gente copiou o estilo "formal e sóbrio" de commodities (roupa, relógio, óculos) e saturou a comunicação.
- Para 2025, a diretriz é buscar nicho não convencional em que o produto já seja atrativo por si, com Gap de Preço mais Gap de Demanda e comunicação de altíssimo nível.
- Exemplo: miniaturas de carros, com shooting em encontros de carros, influenciadores do segmento e camiseta a R$250 ancorando miniatura a R$400. O texto avisa que esse nicho também pode saturar.

---

## 2. Como filtrar e validar nicho e produto

### 2.1 Requisitos de produto (`OPD/Definição de nicho/Requisitos de definição/Requisitos de definição.md`)

**Requisito 1, obrigatório: só produtos já estabelecidos no mercado tradicional.**
- Produto inovador ("vencedor") atinge só os Innovators, 2,5% do público (curva de adoção). Exige mais persuasão e encarece o CPA.
- Produto estabelecido alcança "81,5% da base apta" e não "morre em curto período".
- Os Laggards (16%) só compram de marcas muito consolidadas.
- A Doc Conceitos (TXT) repete a lógica em outros números: produto funcional ou desconhecido "trabalha com apenas 16% (contra 64%)" e perde o senso comparativo.
- Exemplos de produtos estabelecidos: carro, óculos. O padrão de consumo varia por país (roupa de neve não serve para o Brasil).
- Commodities de consumo, segundo a Doc Conceitos: vestuário, acessórios, decoração, utilidades do dia a dia. Vantagens:
  - não depende do "próximo gadget milagroso";
  - dá para construir marca em compra recorrente;
  - a sazonalidade fica previsível.
- O papel muda: você deixa de convencer que o produto é necessário e passa a convencer que **você é uma boa opção**.

**Requisito 2: Gap de Preço** (`CONH/Produtos & Oferta/01. Gap de Preço.md`, `Requisitos de definição/Gap de Preço.md`, Doc Oferta e Bloco 06)
- É gap quando o **segmento inteiro** cobra caro e você entra bem abaixo, com qualidade percebida igual.
- Exemplos válidos:
  - colar folheado a ouro a €40 contra joalheria a €200+;
  - berloque a €25 contra Pandora a €55-60;
  - kit de pulseira com 3 berloques a R$210 contra 1.300+ em Pandora ou Vivara;
  - colar de ouro a €400 num segmento de €2.000.
- **Não é gap:** vender abaixo de grife (Louis Vuitton a €900-10.000, você a €60). Teste: tirando a marca da equação, o produto ainda tem preço esperado alto? Se não, é só produto barato.
- O que quebra o gap é ser visto como "um degrau abaixo" (réplica ou bijuteria). Isso é 100% branding. Berloque que custa €2 no fornecedor: lido como bijuteria, €25 não vende; lido como alternativa à Pandora, €25 é barato.
- Só vale quando o senso comum do público já conhece o preço alto do tradicional.
- Quando aplica:
  - aplica: referência de preço alta e conhecida, qualidade sustentável, fornecedor que permite preço bem abaixo;
  - não aplica: acessório genérico sem referência, produto fácil de identificar como réplica, branding ainda não construído.
- **Realidade europeia** (Doc Oferta):
  - commodities já são muito baratas na Europa;
  - a economia tem de compensar trocar de marca: "10-20 euros de diferença realmente vale a economia?";
  - o jogo é "commodity com experiência premium" (fotos, embalagem, narrativa, usabilidade, pós-venda);
  - a Doc Conceitos chama de "mito" o "vou ganhar na diferença de preço".
- **Teto e piso:** o gap define o teto que o mercado aceita na etiqueta; a margem define o piso. Se o piso passa do teto, a decisão é trocar produto ou fornecedor, não espremer a margem.

**Requisito 3: Gap de Demanda** (`Requisitos de definição/Gap de Demanda.md`, com `Gregory Mankiw.md` como base teórica)
- É oferecer um produto cuja demanda supera a oferta do mercado tradicional. A saturação é medida pela **forma de comunicar**, não pela quantidade de marcas.
- Exemplo: muitas marcas vendem camisa fitness, mas a "insider" a posiciona como "a camisa mais tecnológica", e isso gera demanda para uma marca só.
- Exemplo da batata palha (Yoki): a R$10, entrar com a mesma qualidade não atrai. A R$4 há carência por qualidade equivalente. É um misto de Gap de Preço e de Demanda.
- Não é preciso "escolher" um gap. O melhor caso é o produto ou esteira que se enquadra nos dois.

**Requisito 4: ser commodity ou não** (`CONH/Produtos & Oferta/03. Produto Commodity vs Nao-Commodity.md`)

*Teste dos 30 segundos* (passar em 2 dos 3):
1. Foto ao lado de 5 concorrentes sem logo: alguém acerta qual é a sua?
2. O cliente acha o mesmo item no Google Shopping ou na Amazon em menos de 1 minuto?
3. Se você subir o preço 20%, quantos compram?

*Números do arquivo:*

| | Commodity | Não-commodity |
|---|---|---|
| Margem típica | 10-25% | 45-75% |
| Vida útil na loja | 3-8 semanas até saturar | meses ou anos |

*Contas ilustrativas (valores do próprio arquivo):*
- Cabo USB-C: custo €1,80 + frete €2,20, venda €9,90. Clique de ~€0,45 na Alemanha e conversão de ~1,2% dão ~€37 por venda, e a conta não fecha em nenhum cenário.
- Mesmo cabo como kit de bancada com 4 cabos, case e garantia de 2 anos a €39,90: custo de €9 e sobra de €30,90.

*Dois eixos* (comparabilidade e necessidade de educação):
- Pior quadrante: commodity que exige explicar o mecanismo, como a máscara LED do AliExpress vendida por 200 lojas. Você paga a educação do mercado e o cliente compra do mais barato.
- Melhor quadrante: não-commodity com mecanismo nomeado, marca e garantia.

*Sinais de commodity:*
- dezenas de lojas com a mesma foto;
- o nome de busca já descreve tudo;
- existe na Amazon com entrega em 24h;
- o anúncio precisa de desconto para funcionar;
- qualquer um importa o SKU amanhã.

*Cinco alavancas para sair da commodity:*
1. bundle com lógica;
2. nicho de público;
3. mecanismo nomeado;
4. marca e experiência (garantia de 30 dias, atendimento em 2h);
5. exclusividade de sourcing (private label, MOQ de 300 unidades com molde alterado).

*Quando commodity ainda faz sentido:* produto de entrada com upsell, estoque local em 48h, item complementar, canal orgânico ou SEO.

*Exemplo real:* o copo Stanley Quencher, a US$45 contra US$15 do genérico. A linha passou de US$750 milhões em 2023. Mudaram cores em coleção limitada, base para porta-copo e distribuição por criadoras no TikTok.

**Checklist de produto** (`Commodity vs Nao-Commodity.md`). Falhou em 3 ou mais, o produto entra na lista de descartados:
- passou em 2 dos 3 do teste dos 30s;
- mecanismo em uma frase;
- público nomeável;
- **margem bruta acima de 60%**;
- sabe o que vai em volta (bundle, marca, garantia ou sourcing);
- não está na 1ª página da Amazon do país-alvo com entrega em 48h.

**Nota de inconsistência.** O arquivo Commodity cita "margem bruta > 60%" e "commodity 10-25%". O arquivo Margem Europa mira 25-30% de margem **líquida** e custo de 30-35% do ticket. São métricas diferentes (bruta e líquida), mas isso não está explicado nos arquivos.

### 2.2 Viabilidade do nicho

**Passo a passo** (`CONH/Estratégia & Nicho/01. Análise de Viabilidade de Nicho.md`, Aulas 01 e 02; prazo "2-5 dias", ~3 dias por candidato)
- Pré-requisitos: 3+ candidatos, caixa estimado, acesso a Google, biblioteca de anúncios do Facebook e Instagram.
- Princípio: benchmark de **viabilidade** ≠ benchmark de execução. O objetivo é medir o esforço para competir, não copiar.
1. Coletar **10+ operações**: 3-4 marcas tradicionais mais 6-7 operações digitais bem ranqueadas no Google Shopping e com mais anúncios na biblioteca.
2. Capturar de cada uma:
   - site (print da home e da PDP, com GoFullPage);
   - Instagram (fotos, sazonalidade, modelos, stories);
   - anúncios (quantidade ativa e formato);
   - oferta (preço e bundles);
   - audiovisual estrutural e de GTM.
3. Achar padrões repetidos (ex.: 80% têm fotografia autoral em fundo branco, logo é essencial).
4. Aplicar a Matriz Moscow.
5. Decidir.

**Descarte automático**
- Um item do "Deve ter" fora do seu alcance.
- Não conseguir suprir os 5 critérios finais. (Esses "5 critérios finais" e a nota "Critérios de Viabilidade Final" são citados, mas não estão detalhados em nenhum arquivo lido. Lacuna.)

**Matriz Moscow** (`CONH/Estratégia & Nicho/04. Matriz Moscow para Decisão de Nicho.md`)
- Faixas de repetição entre as operações estudadas:
  - 70% ou mais: **Deve ter**;
  - 30-70% e correlacionado com faturamento: **Deveria ter**;
  - menos de 30%, mas melhora a experiência: **Pode ter**;
  - ausente nas top performers: **Não deve ter**.
- Exemplo do caso óculos (Blocks):
  - Deve ter: ensaio dedicado a todos os produtos, múltiplas ambientações com modelos, fotografia conceitual de alto nível, múltiplos produtos abaixo de €200, criativos gravados com celular, UGC.
  - Não deve ter: ausência de ensaio, comprar só parte dos produtos, vídeo de alta produção como anúncio principal.
- Regra: "se você não consegue executar QUALQUER item do Deve ter, descarte o nicho."
- A Moscow vale também antes de lançar produto novo e antes de internacionalizar (cada mercado tem seu "Deve ter"). Com mais de 1 ano de operação, use RFM.
- Saída esperada: com 1 olhada na matriz dizer o esforço financeiro, o tempo até o 1º pedido e os riscos que você não mitiga.

**Viabilidade financeira e de execução** (`Requisitos de definição/análise de viabilidade do nicho.md`)
- **Preço:** existe fornecedor com custo que permita um mark-up saudável e competitivo, dentro do Gap de Preço e do Gap de Demanda?
- **Execução:** o investimento necessário para a execução em mais alto nível cabe no seu caixa? Se não, repensar o nicho. "Mais vale atuar em um nicho menos exigente com atuação excepcional."
- **Perfil dos sócios:**
  - Exemplo: público feminino com sócios só homens traz comunicação menos assertiva, atendimento sem áudio e dificuldade de aparecer em stories ou ensaios.
  - É resolvível, mas depende de terceiros, e "pessoas não sócios não se entregam o suficiente".
- Exemplo de relógios: o posicionamento "governante, sóbrio" exige ensaio fotográfico. Envio a influenciador não resolve.

**Erro comum: investimento × retorno não são proporcionais** (`(ERRO COMÚM) Não proporcionalidade…md`)
- Caso do "Joãozinho": kit fitness feminino (top e legging) contra a Live!. O caminho ideal custa R$7.500 + tráfego; ele tinha R$3.000.
- Cortou ensaio profissional, influenciadores e personalização, achando que era um "MVP".
- A operação não se sustentou e ele nunca executou o caminho ideal.
- Lição: se não tem caixa para o caminho ideal da oportunidade, estude um MVP bem embasado ou busque uma oportunidade de menor barreira. Cortar custo que não é um MVP real tira você da oportunidade analisada.

### 2.3 Grau de nichagem (`CONH/Estratégia & Nicho/03. Graus de Nichagem - Quadrante.md`, `02. Benefícios da Loja Micronichada.md`, Aula 22)

| Tipo | Complexidade / Retorno | Veredito |
|---|---|---|
| Genérica (Shopee) | alta / baixo | Don't do it |
| Macronichada (Nike) | alta / médio | difícil para começar |
| Nichada (atletismo) | média / alto | sweet spot |
| Micronichada (só relógios, só berloques, só óculos) | média-baixa / máximo | melhor para entrar |
| OneProduct | baixa / baixo-médio | 3ª-4ª operação ou pico curto |

- Quando usar: 1ª operação micronichada, 2ª nichada relacionada, 3ª-4ª OneProduct ou macro, nunca genérica.
- Anti-pattern: a "loja Frankenstein", com produtos cuidados misturados a produtos chineses não tratados.
- **8 benefícios da micronichada:**
  1. especialista percebido;
  2. ecossistema coeso (1 ensaio cobre ~80% do site);
  3. investimento inicial menor (10-15 produtos);
  4. persona única;
  5. reaproveitamento de dados;
  6. CPA menor;
  7. remarketing e RFM mais simples;
  8. GTM mais barato para o produto N+1.
- Variante Bryan Santos (LATAM): loja nichada por gênero, com Google Ads/PMAX e gap temporal. Preferir micronichada em mercado maduro, ticket alto e branding como diferencial.
- Canvas "Ordem de leitura.canvas": o nicho gera dados reaproveitáveis (a loja de relógios faturou 6M num modelo e reaproveita criativo, segmentação, página e base de leads para outro modelo). A loja genérica não gera esse aprendizado.

### 2.4 Mineração, filtros numéricos e validação em campo

**Os 4 filtros da casa** (`SK/136. Minerar Concorrentes.md`)
- **50 a 200 anúncios ativos.** Com 2 mil, o volume vende até criativo ruim, e a loja só serve para estudar estrutura.
- **Preço mediano entre 49 e 79.** O lance é um só para a coleção inteira.
- **Loja de coleção (20+ produtos).** A casa valida coleção, não produto único.
- **Oferta com contexto** (encerramento, Black Friday), que justifica o desconto.

**Filtros de mineração de criativos** (`CONH/Tráfego & Aquisição/Filtros de Mineração de Criativos.md`, nota mais antiga, jun/2026)
- Anúncios ativos da página:
  - 1-4: ignorar;
  - 5-150: padrão, "ouro";
  - mais de 500: enterprise, excluir;
  - nicho saturado: apertar para 5-80;
  - nicho nichado: 2-200.
- Dias no ar:
  - menos de 7: sem dado;
  - 21-60: "sweet spot";
  - 60-180: vencedor confirmado;
  - padrão da skill: 30 dias ou mais.
- Variações do mesmo conceito: 3-5 é scaling; 6-15 é vencedor; mais de 15 pode ser bot.
- Rejeitar: sem domínio próprio, selo azul, linktree, idioma diferente do país, página com menos de 3 meses.
- Há score numérico, lanes (Vencedores 75 ou mais) e blacklists por nicho.
- Esse arquivo trata de criativos, mas serve de referência para escolher quem estudar.

**Sinal público de que uma peça vende** (`SK/137`): "dias no ar é o único sinal público". Peça viva há 90 dias venceu o leilão; peça de 3 dias é teste; o que ele desligou em uma semana não funcionou.

---

## 3. Seleção de produtos e escada de valor

**Skill 87** (`SK/87. Seleção de Produtos.md`; gatilho `/selecao-produtos`; gate de validação obrigatório)

Princípios:
1. A skill pesquisa e sugere; **você valida** antes do PDF final.
2. Cada produto tem um papel na escada, e "catálogo aleatório não vende".
3. Papéis canônicos:
   - Herói: maior valor percebido, ancora o premium.
   - Desejo: o mais fotogênico, aparece no anúncio.
   - Isca/porta de entrada: barato, "o primeiro sim".
   - Recorrência: vende o ano todo.
   - Uso diário: dá o segundo item no pedido.
   - Emocional/presente: peça de data comemorativa.
4. A tese é o "vão de mercado": referência aspiracional cara entregue a uma fração do preço (Gap de Preço).
5. Honestidade técnica: escrever o que o produto realmente é (moissanita ou zircônia, prata 925 com banho). Escrever "diamante" quando não é gera devolução, contestação e conta bloqueada.
6. Foto, vídeo e caixa fazem parte do produto.

- **Meta:** cerca de **6 produtos** com papéis definidos.
- **Pergunta sem resposta fixa:** quantos produtos a loja precisa para começar? A Aula 1 manda perguntar isso ao Claude, mas não há número fixo na seção "Seleção". Os números nos arquivos são 10-15 produtos para micronichada e 6 para a seleção inicial.
- **Fluxo (5 fases):**
  1. Levantamento: abrir 3-5 lojas reais e catalogar linha, preços e referência cara.
  2. Pesquisa e sugestão: candidatos em AliExpress, CJ ou fornecedor.
  3. Gate de validação.
  4. Construção do estudo.
  5. Validação e entrega.
- Para achar o **link exato do fornecedor**:
  - use a foto de busca da galeria da loja;
  - use a busca por imagem do AliExpress, peça a peça;
  - compare lado a lado;
  - "exato" é a mesma peça com todo detalhe igual.
  - Google Lens e Bing travam por "unusual traffic".
  - Numa lista de 209 peças, ~13% dos "exatos" eram só parecidos.
- **Próximo passo:** cotação com fornecedor (`SK/117`).
- Sequência: nicho definido → Seleção → cotação → precificação → domínio e Instagram → loja pronta.

**Padrão-ouro: Estudo de Joias** (`05. Guias/Referências de Padrão/Estudo de Joias - texto extraido.md`)

Escada de valor:

| Papel | Peça |
|---|---|
| Isca | argolinha rosé com pendente |
| Emocional | colar coração |
| Recorrência | argolas cravejadas |
| Uso diário premium | pulseira flexível quadrada |
| Desejo | pulseira riviera oval |
| Herói | anel solitário |

- A pulseira é "item de desejo puro" e o anel é o herói.
- **Por que joia é bom negócio:**
  - peso mínimo (poucos gramas, "6 gramas" na infografia), frete internacional barato e envelope acolchoado;
  - margem pela distância entre custo e valor percebido;
  - calendário previsível (Natal, Namorados, Mães, aniversários, formaturas) que permite planejar estoque, anúncio e caixa;
  - baixa troca (sem numeração, exceto o anel, que precisa de tabela de aro).
- Conjuntos (colar+brinco, pulseira+anel) sobem o valor médio do pedido.
- Os 5 elementos visuais: fundo claro, macro da cravação, vídeo curto com movimento de luz, foto no corpo para escala, caixa apresentável.
- **Compradores:** o presenteador (homem de 25-55 que compra para companheira, mãe ou filha) e o autopresente (mulher de 25-50). A página precisa responder "vai chegar a tempo?" e "ela vai gostar?".
- **Princípios replicáveis:**
  - uma estética inteira;
  - âncora numa referência cara;
  - escada com papéis;
  - pelo menos um item sem data;
  - produto leve, sem numeração, caro de imitar visualmente;
  - honestidade técnica;
  - foto, vídeo e embalagem como produto.
- **Erros a evitar:**
  - misturar estéticas;
  - chamar a pedra de diamante;
  - anel sem tabela de aro;
  - só peças caras;
  - só peças baratas, sem herói;
  - foto ruim;
  - enviar sem caixa.
- O arquivo traz 10 "mandamentos" no resumo executivo.

**Aula 1, Parte 2** (TXT): `Cria uma seleção de produtos… a partir da aba Produtos da minha Central: os mais vendidos de cada referência que combinam com a minha marca`.

---

## 4. Estudar concorrentes e persona

**Fluxo Mineração → Raio-X → Apresentação da nova marca → Produção** (`SK/136`, `SK/137`, TXT Aula 1)

**Mineração (`SK/136`)**
- Pré-voo: `python3 _engine/concorrente/preflight.py` (`--instalar` na 1ª vez).
- Briefing: o que vender (termos por país), países (padrão US e GB), contexto de oferta, lojas achadas à mão e nome da pasta.
- Comando: `python3 _engine/concorrente/minerar.py --nicho "men's watch,watches,montre homme,herrenuhr" --paises US,GB,DE --incluir … --saida "Minhas Lojas/<operação>/01 Mineração"`
- Prazo: 5-8 minutos para 4 termos em 3 países.
- Padrão: máximo de 10 lojas (`--max`), cada uma bem olhada.
- Escolha 3 lojas para o raio-x, de preferência as que passam em mais filtros. Use os botões Usar e Descartar na aba Mercado da Central.
- Prévias: `node _engine/concorrente/previa.mjs … --mercado` e `central.py`.
- Erros: termo genérico, erro 429 (aguardar), "—" nos anúncios (subir `--contar`), "1000+" no catálogo, várias páginas da mesma loja contam como uma operação. A biblioteca muda de hora em hora.

**Raio-X (`SK/137`)**
- Comandos: `loja.py`, `catalogo.py`, `previa.mjs`, `coletar_pecas.py --page <id> --max 80` (1-4 minutos; ~300 MB por concorrente), classificar com `classificar.md`, `organizar.py`, `central.py` e `conferir.py`.
- O Claude classifica o formato (12), o gancho (4), o funil, a oferta, o ângulo, a dor e a promessa. O motor mede os dias no ar, as versões, os desligados e a copy.
- Perguntas de leitura com o dono (passo 5):
  1. Qual formato domina e qual vive mais?
  2. Qual a peça mais antiga?
  3. O que ele testou e desligou rápido?
  4. Qual a oferta e há motivo para o desconto?
  5. O que se repete? **"Em duas lojas é padrão, em uma é hipótese."**
- Limites: o desligado só aparece se rodou na UE ou no Reino Unido; formato e ângulo são "leitura, não medida"; criativo de concorrente é referência, nunca peça para subir.
- A Central tem abas: Início, Debriefing, Mercado, Referências, Banco, Produtos (mais vendidos, coleções e CSV de importação Shopify), Site, A marca, Criativos, Tráfego e Tasks.

**Minerar criativos** (`SK/43`)
- Comando: `node coletar-navegador.mjs --pagina <id> --pais DE`. Padrão de 40 peças; `--so-contar` só conta.
- Cuidado com o total de anúncios: o número que vale é o "~N resultados" da própria página. O id da página pode ser o da institucional, não da que anuncia.
- Pede um briefing por criativo e uma nota de padrões em comum.
- Prazo: 3-5 minutos por concorrente.
- Troque o nome do concorrente por `[MARCA]`, para a IA não escrever o nome dele na arte.
- Caminho pago opcional via Apify: ~US$5 por mês, ~5 minerações; score = variações×0,5 + (dias até 90/90)×30 + (placements/5)×20.

**Raio-X de loja de referência** (`SK/82`)
- Lê a loja só pelo lado de fora, no celular e no computador, em 8 dimensões:
  - primeira impressão;
  - navegação;
  - coleção;
  - PDP;
  - carrinho e checkout;
  - conteúdo e bandeiras vermelhas;
  - visual;
  - sinais técnicos.
- Há um catálogo de bandeiras (B1.1 a B6.5). A pontuação é impacto × confiança × facilidade, com notas de 1 a 5.
- Em loja de referência, o resultado é a lista do que copiar e do que evitar.

**Dossiê do Nicho** (`SK/86`)
- Documento HTML/PDF de 15-17 telas: o que é o nicho, por que agora, mercado, cliente, produtos, lojas de referência com print, padrão repetido, oferta, ângulo, estética, preço, sazonalidade, riscos e próximos passos.
- "Nada de chute": dado sem fonte vira "não encontrei fonte".
- Os **dois arquétipos de oferta, nunca misturados**:

| | Agressiva | Premium |
|---|---|---|
| Preço | dois dígitos | três dígitos |
| Desconto | 50-70%, preço riscado ao dobro | escada curta de 15-25%, ou nada |

  Misturar (ex.: três dígitos com selo de 70% off) é "o erro clássico".
- Nomes de loja de terceiros não entram no documento.

**Benchmarking (teoria)** (`OPD/Estudos pré estruturação/Benchmarking/benchmarking.md`)
- Tipos: competitivo, funcional, genérico e interno.
- Passos: objetivos → referências → coleta → tabela de comparação → qualificação ("é replicável?", "há viabilidade financeira?", "quais riscos?") → insight → plano de ação.
- O texto é genérico, não específico de dropshipping.

**Persona** (`OPD/Estudos pré estruturação/Persona/Estudo de Persona.md`)
- Fontes:
  - dados analíticos;
  - concorrentes;
  - avaliações e feedback indireto;
  - Reddit e fóruns.
- Ficha: nome, idade e gênero, profissão e renda, objetivos, dores, comportamento de compra e canais.
- Validar a persona por teste A/B, taxa de conversão e mídia paga, e revisar sempre.
- O exemplo "Carla, 34, designer, R$5.000" é genérico.

**Persona na Aula 1, Parte 3** (TXT, `/apresentar-nova-marca`)
- Roteiro por prompt: persona, nome, identidade (3 paletas com contraste medido) e depois posicionamento e oferta.
- Perguntas de persona: para quem vendo, idade e momento de vida, faixa de preço, como quer ser vista, o que teme errar.
- A saída da persona traz o "e daí?" três vezes até a dor final, o desejo e 3 frases reais de quem compra.
- A persona sai de Referências, avaliações das lojas e comentários dos anúncios.

---

## 5. Preço e margem do produto

**Equação Europa** (`CONH/Produtos & Oferta/02. Margem Europa 25-30.md`; `SK/57`; Bloco 06 em TXT)
- Ticket = 100% = **Ads 30%** + **Taxas 10%** + **Custo com frete 30-35%** + **Margem líquida 25-30%**.
- `Preço = Custo ÷ (1 − 0,30 − 0,10 − margem)`.
- Margem 25%: custo é 35% do ticket, multiplicador 2,86. Margem 30%: custo é 30% do ticket, multiplicador 3,33.
- Atalho do Bloco 06: preço ≈ custo com frete × 3.
- Exemplo: custo €12 vira ticket €34 (25%) ou €40 (30%).
- **Por que a Europa pede mais que o Brasil (20%):** o volume é menor e cada venda precisa carregar mais. A "Nota adicional" da SK/57 diz ~30-50% menos pedidos com o mesmo investimento. O Bloco 06 diz "validado em campo pela equipe".
- Se o custo passar de 40% do ticket que o mercado aceita, não fecha: "o problema é fornecedor, não preço".
- **Brasil, para comparação** (`OPD/Precificação/Processo de precificação.md`, material em reais):
  - Custos: gateway 4,99-5,99%, checkout 0,5-2,5%, imposto a partir de 6%.
  - CPA por faixa de preço: R$100-150 → CPA 40-50; R$150-200 → 50-60; R$200-300 → 60-90.
  - Exemplo: custo R$65, venda R$150, CPA R$40, gateway 5,99%, checkout 2,5% dão lucro de R$32,35 (21%).
  - Dica: se o CPA estiver apertado, aumente o CPA na conta e suba o preço para manter 20%.

**CPA alvo e caixa de teste** (`CONH/Produtos & Oferta/03. CPA Alvo e Caixa de Teste.md`; `CPA ideal.md`)
- `CPA alvo = ticket × 0,30`.
- `Teste/dia = CPA × 3`.
- `Caixa de teste = CPA × 12 + custos fixos do mês` (4 dias de teste).
- Exemplos do arquivo:
  - ticket €40: CPA €12, teste/dia €36, 4 dias €144;
  - ticket €60: CPA €18, teste/dia €54, 4 dias €216;
  - ticket €90: CPA €27, teste/dia €81, 4 dias €324.
- Bloco 06: ticket €600 pede CPA-alvo de €180 e "passa de €2.000" de teste, contra caixa de €1.500. "A escolha do produto não é só sobre margem. É sobre o que o seu caixa aguenta testar."
- **Aviso:** `CPA ideal.md` ainda diz "20% de margem" nos exemplos em reais (referência Brasil).

**Status por margem** (`SK/57`)
- Menos de 20%: reprovado.
- 20-24,9%: só com AOV obrigatório.
- 25-29,9%: aprovado, piso Europa.
- 30-34,9%: sweet spot.
- 35% ou mais: premium.
- Tickets padrão simulados: €49,90 a €119,90. Para premium, expandir até €299/499; para impulso, descer a €29,90.
- **Gap de preço (SK/57):**
  - menos de 60% do senso comum: gap forte;
  - 60-90%: moderado;
  - 90% ou mais: sem gap;
  - preço muito baixo com branding ruim: risco de "degrau".
  - Tiers de referência: Primark, H&M e Action (básico); Tom Tailor, Levi's, Mango e Decathlon (médio); Calvin Klein, Hugo Boss e Lacoste (premium); marcas DTC (nicho).
- **Três cenários:**
  - agressivo: 20-25%;
  - recomendado: 27-30%;
  - premium: 30-35%.
- **Entrada em dólar.** O custo vem em US$ com frete incluído e é convertido pela cotação do dia. Nunca pergunta frete nem chuta câmbio.
- **AOV** (SK/57 e Bloco 06):
  - orderbump de 10-20% do ticket (SK/57: 15-30%, margem de 60-80%);
  - cross-sell com lift de +10-20%;
  - upsell pós-compra (Aftersell, ReConvert), de 30-50% off;
  - bundle: 2x ≈ ×1,7-1,8, 3x ≈ ×2,4-2,6.
- **Ancoragem:** `compare_at_price` entre 150% e 200% do preço de venda. "O preço riscado só funciona se for verdade."

**Casos com números**
- **Cuecas de bambu** (Bloco 06): custo €25,29. A €59 reprova (custo 43% do ticket). A €79,90 com bundle fecha (custo 32%).
- **Camisa tech (Doc Oferta):** fornecedor $9 + CPA $15 = COGS $24, venda $30 para 20%. Packs: 3 por $48 e 5 por $66. "Você tem 1/3 do preço da grande marca."
- **Berloque:** marca de referência R$550 e senso comum R$300 contra operação R$130 por 12 pulseiras. A Doc Oferta explica que o gap só vale se a estrutura for do mesmo nível.
- **Canvas "Ordem de leitura 1":** venda de 124 com custo de 33 (3 unidades a 29€… o canvas lista 1un 13€, 2un 22€, 3un 29€, 4un 33€), anúncio 35,55 e taxas 4,34.

**Regras de saída** (Bloco 06)
- Quando não fecha, três saídas, nessa ordem: renegociar o fornecedor, montar bundle, subir o preço.
- **Não é saída:** aceitar margem de 15% e esperar o volume.
- Erros 1 e 2: multiplicar o custo por 2 e achar que lucra; copiar o preço do concorrente e tirar 10%.
- "Preço errado não se conserta com anúncio."
- **Missão:** fechar 5 números antes de montar a loja: preço de venda, margem, CPA ideal, CPA máximo e caixa de teste.

**Fornecimento e cotação**
- Aula Fornecedor (TXT):
  - Abra conta em 4 plataformas: SIHI, FFOrder, Flowborder e Wiio. O mesmo produto sai com preço e frete diferentes.
  - Peça preço de 1, 2 e 3 unidades, frete e prazo por país, dias para despachar, envio sem nota e sem marca, e o melhor preço.
  - Envie às 22h de Brasília (9h na China), com cobrança escalonada nas noites seguintes.
- `SK/117`:
  - Perguntas fechadas: preço por faixa, prazo de produção e entrega, envio sem marca, direto ao cliente, quebra, se o frete está incluso, estoque e MOQ, e quem paga imposto e IVA.
  - Tabela comparativa; custo fecha em US$ com frete dentro.
  - Prazo: 2-5 dias.
  - Rode uma vez por produto.
- `OPD/Fornecimento/*`:
  - Plataformas de agenciamento são as melhores para iniciantes (Fforder, Sihi, Wio, Sanyu e DV Shipping; cobrem taxa e extravio).
  - Agentes privados são para quem já está em escala, com poucos SKUs e equipe.
  - O AliExpress "não é mais viável", por taxação e frete.
  - Observação: o texto fala de ICMS (Brasil), e a Aula Fornecedor mais recente é para a Europa.
  - Divergência: o `SK/87` ainda cita AliExpress ou CJ como busca de candidatos. As duas coisas coexistem (catálogo versus fornecedor).

---

## 6. Erros comuns citados

- Definir nicho antes de achar oportunidade de produto, e validar em loja genérica.
- Analisar 1-2 operações em vez de 10+; não incluir marcas tradicionais; confundir "deveria ter" com "deve ter"; querer começar com tudo do "deveria ter". (`CONH/Estratégia & Nicho/01. Análise de Viabilidade de Nicho.md`)
- Focar numa ideia única sem comparar; pular do Disparo ao cadastro de produto; usar Google Tradutor. (`CONH/Produtos & Oferta/01. 4 Fontes de Ideia de Produto.md`)
- Cortar custo do "caminho ideal" achando que é MVP (o "Joãozinho"). (`(ERRO COMÚM) Não proporcionalidade de Investimento inicial VS Retorno inicial.md`)
- Trabalhar produto inovador (2,5% do público).
- Confundir preço alto com não-commodity (€89 num item de €12 na Amazon). (`CONH/Produtos & Oferta/03. Produto Commodity vs Nao-Commodity.md`)
- Vender abaixo de grife e chamar de gap; ser visto como degrau abaixo (bijuteria ou réplica). (`CONH/Produtos & Oferta/01. Gap de Preço.md`)
- Usar a margem de 20% do Brasil na Europa; precificar por multiplicador redondo; achar que volume resolve margem apertada. (`CONH/Produtos & Oferta/02. Margem Europa 25-30.md`)
- Produto sem conta de CPA e caixa, que "trava no terceiro dia de teste". (`CONH/Produtos & Oferta/03. CPA Alvo e Caixa de Teste.md`)
- Loja Frankenstein; catálogo "porque achei bonito". (`CONH/Estratégia & Nicho/03. Graus de Nichagem - Quadrante.md`; Estudo de Joias)
- Misturar arquétipos de oferta; citar contagem de anúncios do acervo como se fosse de hoje; decidir com cache velho (use `--atualizar`); deixar vazar nome de loja de terceiros. (`SK/86`, `SK/113`)
- Copiar criativo do concorrente como peça final; deixar o nome dele no briefing. (`SK/43`, `SK/137`)
- Não segmentar países cedo demais (Doc Escolha de Países: "segmentar muito de início te trava").
- Confundir saturação de nicho com saturação de comunicação. (`Requisitos de definição/Recomendações pessoais/Recomendações pessoais.md`)
- Overselling técnico ("diamante"), anel sem tabela de aro, envio sem caixa, e vestuário sem tabela de medidas, que é gate de bloqueio em `05. Guias/Temas Prontos por Nicho.md`.

---

## 7. Ferramentas, skills, comandos e prazos (resumo)

| Etapa | Skill ou fonte | Prazo citado |
|---|---|---|
| Ideias | CONH `01. 4 Fontes…` + Disparo + GPT | 2h |
| Ver nichos prontos | SK/113 `node ler-acervo.mjs nichos / nicho / lojas / dossie / buscar` | minutos |
| Minerar concorrentes | SK/136 `/minerar-concorrentes` | 5-8 min |
| Raio-X | SK/137 `/raio-x-concorrente` | 1-4 min por coleta |
| Minerar criativos | SK/43 `/minerar-criativos-fb` | 3-5 min por concorrente |
| Raio-X de loja | SK/82 `/raio-x-loja-referencia` | não informado |
| Dossiê do nicho | SK/86 `/dossie-do-nicho` | não informado |
| Seleção | SK/87 `/selecao-produtos` | não informado |
| Cotação | SK/117 `/cotacao-fornecedor` | 2-5 dias |
| Precificação | SK/57 (gatilhos "preço de venda do produto" etc.) | imediato |
| Viabilidade manual | CONH `01. Análise de Viabilidade de Nicho` | 2-5 dias; ~3 por candidato |

**Skills de produto na loja.** Elas operam sobre o catálogo e não ajudam a escolher produto (SK/03, 05, 06 e 47):
- **03:** edição em lote, com política "continuar vendendo sem estoque" e 301 ao trocar marca.
- **05:** tradução (PP→XS, cores e signos).
- **06:** SEO, com meta title de 50-65 caracteres, meta descrição de 145-160, descrição de 200+ palavras e 12-15 tags.
- **47:** campos do Google Merchant, sem GTIN/MPN inventados.

**Persistência da decisão:** `Minhas Lojas/Meus nichos.md`, uma linha por nicho com decisão entrar, observar ou descartar. O acervo não publica veredito.

---

## 8. Exemplos reais citados (produtos e números)

- **Relógios:** a loja de "6M em 12 meses" num modelo (`Ordem de análise de oportunidades.md`).
- **Óculos (Blocks):** benchmark que gerou a Moscow, com múltiplos produtos abaixo de €200.
- **Joalheria:** berloque e pulseira a R$210 contra R$1.300 (Pandora/Vivara); berloque a €25 contra €55-60; colar a €40 contra €200+.
- **Ushluz:** loja só de berloques.
- **Miniaturas de carro:** camiseta R$250 e miniatura R$400 (ancoragem).
- **Cuecas de bambu:** custo €25,29, reprova a €59 e fecha a €79,90 com bundle.
- **Camisa tech:** $9 + $15 de CPA = $24, venda $30; packs de $48 e $66.
- **Stanley Quencher:** US$45 contra US$15 do genérico; US$750 milhões em 2023.
- **Cabo USB-C:** CPA estimado em €37 numa venda de €9,90.
- **Estudo de Joias:** a escada de 6 peças acima.
- **Cuecas e outros nichos em `Temas Prontos por Nicho.md`:** vestuário masculino e feminino, acessórios masculinos e femininos, coringa.
- **Países** (`TXT/Doc Escolha de Paises.md`; ilegível em parte por OCR):
  - Tickets de referência: UK £19-£49; "39-69" para o país que mais escala; Alemanha com ticket médio muito alto; Espanha 39-59€.
  - O país de cada coluna não está legível no texto extraído.

---

## Lacunas e dúvidas a confirmar

1. **`Pesquisa ativa e passiva de produtos.md`** é linkado no `Ordem de leitura.canvas` e não existe no vault. É provavelmente o conteúdo que explicaria como pesquisar produtos de forma ativa e passiva. Não está acessível.
2. **"Critérios de Viabilidade Final" e os "5 critérios finais"** são citados em `01. Análise de Viabilidade de Nicho.md` e `04. Matriz Moscow…` sem arquivo próprio.
3. O texto cita "Aula 18 – Pesquisa de Oportunidades", "08. Filosofia de Mineração no YouTube", "09. Gap Temporal Brasil-LATAM" e "11. Estrutura Multi-Loja". Esses arquivos não foram encontrados no vault, só as referências.
4. O **"Disparo"** é citado como ferramenta (mineração por filtros), mas não há tutorial dela no vault. Não sei dizer se é a mesma coisa que o Acervo de Nichos ou uma ferramenta externa.
5. **Sazonalidade:** a nota de lançamento (`OPD/Lançamento de Produtos Físicos/Oferta de Sazonalidade/Sazonalidade para um lançamento.md`) lista as datas do **Brasil** e dá como ideia criar datas próprias. Não há calendário europeu de sazonalidade nem critério numérico de "nicho sazonal ruim".
6. **Peso, frete e ticket como critérios de escolha de produto:**
   - Só aparecem no Estudo de Joias (peso mínimo, frete barato, sem numeração).
   - Não há regra numérica (peso máximo, faixa de ticket), exceto: ticket de referência €39-79 nas métricas Meta (`02. Métricas Meta - Topo Meio Fundo.md`) e custo de até 35% do ticket.
7. **Inconsistência entre as margens citadas:** bruta (60% no checklist de commodity), margem de 45-75% (não-commodity) e líquida de 25-30%. Os arquivos não explicam como as métricas se relacionam.
8. **Doc Escolha de Países:** o texto extraído por OCR mistura as colunas por país, e a alocação de tickets ao país errado é um risco.
9. **Os filtros do `SK/136`** (50-200 anúncios, preço mediano 49-79) têm origem "da casa" e não há justificativa numérica adicional além da descrita (vende até criativo ruim com 2 mil).
10. **Material da Comunidade Grisi** (`CONH/Tráfego & Aquisição/07. Precificação como Base…`): os valores absolutos são em reais. Só as proporções atravessam para a Europa.
11. **Persona e benchmarking teóricos** são em grande parte genéricos (exemplo "Carla"); o método prático mais específico mora nas skills 136/137 e na Aula 1.
12. A diretriz "só produtos estabelecidos" convive com a skill de mineração, que prioriza lojas com anúncios no ar. Não há critério explícito de como confirmar que um produto é "estabelecido" além de a persona já entender a necessidade e existir no varejo tradicional.
