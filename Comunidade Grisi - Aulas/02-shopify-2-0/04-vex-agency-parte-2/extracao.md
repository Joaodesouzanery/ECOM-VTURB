# Aula 4: Vex Agency parte 2 (Shopify 2.0)

- **Módulo:** 2. Shopify 2.0: personalização de temas
- **Quem fala:** Daniel, Grisi e Gustavo
- **Duração:** 3h50
- **Na Hubla:** https://app.hub.la/m/LCJapOFZ0B2o0MQTcQdC/p/ToiFvF3b
- **Etapa do roadmap:** 2. Montar a loja na Shopify (ver [ROADMAP](../../ROADMAP.md))

> Extraído da legenda em português da aula, bloco a bloco, com o minuto do vídeo (hh:mm). Só entra o que foi dito na aula.
> 🇧🇷 = vale só para o Brasil (o foco do projeto é drop global, só Shopify).
> "⚠️ Nota minha, não da aula" = observação do Claude, separada do conteúdo da aula.

## Vex Agency parte 2 (Daniel, Grisi e Gustavo, 3h50). Parte 1 de 3 (00:00–00:54)
É a continuação da Aula 3, para quem chegou depois. O foco é conversão: seções que geram confiança e criar essas seções com IA em minutos (na Aula 3, com o ChatGPT, levou ~2 horas). As 5 lojas analisadas no fim da aula (02:43–03:40) já foram refeitas loja por loja; as partes 1 e 2 cobrem o que vem antes.

**Glossário da aula**
• **Editar código (Edit code):** a área do tema com todos os arquivos. Ele mostra as pastas:
  ◦ Layout (theme.liquid, a base do tema)
  ◦ Templates (o modelo de cada tipo de página)
  ◦ Sections e Blocks (blocos)
  ◦ Snippets (pedaços reutilizáveis, como o snippet do checkout Yampi)
  ◦ Config (configurações)
  ◦ Assets (CSS, JS, imagens)
  ◦ Locales (traduções)
• **CSS global × CSS da seção:** o CSS em Configurações do tema muda o site inteiro (ex.: todos os cards). O "CSS personalizado" de uma seção muda só aquela seção.
• **Dawn:** o tema gratuito oficial da Shopify. Segundo ele, Impact, Prestige e outros temas famosos nasceram da base do Dawn, que a Shopify publica no GitHub para desenvolvedores.
• **Shopify Partners:** conta grátis para quem desenvolve lojas e temas. O "selo" de parceiro é o difícil de conseguir.
• **IA de código:** ferramenta que escreve código a partir de uma instrução. Ele usa Bolt.new, ChatGPT pago com o GPT "Liquid Section Builder", Blackbox e Pareto.
• **Thumbnail:** imagem de capa do vídeo.
• **Link de arquivo da Shopify (CDN):** endereço tipo "cdn.shopify.com/s/files/..." que você pega em Conteúdo → Arquivos depois de subir o vídeo ou imagem.
• **Autoplay:** o vídeo toca sozinho.

**1. Por que conversão é a alavanca mais barata (00:08–00:16)**
• **Daniel:** a "taxa de conversão sadia" do e-commerce brasileiro é de 1% a 1,5%. Sair de 1,5% para 3% é dobrar o faturamento: "se você vende 300 mil, vende 600". Ele cita um cliente no Google com conversão de 0,7% vendendo meio milhão por mês: chegar a 1,5% seria 1 milhão.
• Ele também diz que lojas gringas nichadas (EUA, Reino Unido) trabalham muito seções personalizadas, e que ainda há muita loja genérica em outros países.
• **Grisi:**
  ◦ A loja dele converte 1,55%, "dentro do ideal, mas não excelente". Chegar a 2–3% "é literalmente duplicar o resultado".
  ◦ Com o mesmo investimento, conversão dobrada é **CPA pela metade**, "cálculo básico".
  ◦ **Mas um teste de conversão não se lê de um dia para o outro:** use uma janela de 7, 14 dias, ou até um mês.
  ◦ Às vezes, só otimizar o que existe rende mais que investir mais ou abrir outra fonte de tráfego.
• **Outro participante:** quem está começando deve fazer isso já. "Uma hora você vai ter que fazer", e a experiência do usuário também conta para Google Ads e SEO.

**2. Seção de vídeos "estilo TikTok" na página do produto (00:16–00:28)**
• **A ideia:** embaixo da página de vendas, uma faixa de vídeos verticais de influenciadoras ou clientes, no formato do TikTok.
  O porquê: quem veio de um anúncio no TikTok "se sente familiarizado" e a conversão sobe.
• **Gustavo (TikTok) confirma com uma operação dele:** anúncios curtos de no máximo 7 segundos, e na página nova, embaixo, aparecem 3 desses anúncios. "O cara acabou de ver na plataforma e vê no site de novo o mesmo anúncio que deu o gatilho dele entrar."
• Daniel acha que uma grande loja gringa de clareamento dental (que ele diz ter faturado "meio bilhão") usa algo assim.
• **Gustavo cita um cliente que roda "a resga":** ~10% de conversão e ~US$235 mil por mês.
• **Instalar um script pronto (Custom Liquid):** Personalizar → página de produto (Default product) → Adicionar seção → **Custom Liquid** → colar o código → Salvar.
• **Trocar os vídeos:**
  1. Conteúdo → **Arquivos** → Upload do vídeo → **Copiar link**.
  2. No código, troque o link de cada vídeo (estão em ordem: vídeo 1, 2...).
  3. Para ter menos vídeos, apague o bloco de um vídeo inteiro (do começo ao fim do bloco).
• **Pergunta: pesa o site?** "Não pesa nada." É Liquid e CSS, e o vídeo só carrega quando a pessoa clica.
• **Pergunta: dá para fazer os vídeos rodarem sozinhos?** Dá, mas veja se pesa. Com 5 vídeos em autoplay num celular de entrada, "é cinco vídeos rodando ao mesmo tempo". Se só o vídeo que a pessoa está vendo tocar, "é ok".
• **Pergunta: onde conseguir vídeos para qualquer nicho?** O melhor é conteúdo autoral: vídeos de influenciadores e UGC que a loja já tem. "Gera engajamento, credibilidade, autoridade."
• **O que a seção comunica:** "engajamento, conhecimento, confiança, comunidade, proximidade". A marca "é séria e está nas redes".

**3. App pago × fazer com IA (00:38–00:44)**
• Os apps de vídeo ou story (citam o Wide/Wydeo e a "bolinha" de story no canto) custam caro: R$300–400 por mês.
• **Grisi abre os planos ao vivo:** o grátis permite 5 vídeos e 500 visualizações. Passou de 500 views, plano Starter de ~R$399 por mês, "e mesmo assim é limitado".
• Grisi: por ser um app integrado, "pesa muito mais do que um código CSS". Somando custo, limite e peso, "não vale a pena". "É bunda na cadeira e testar até dar certo. E é uma vez."

**4. As IAs que ele usa, todas pagas para funcionar bem (00:28–00:36)**
1. **ChatGPT pago (GPT-4)** com o GPT **"Liquid Section Builder"**. "O gratuito não serve para seção boa."
2. **Blackbox:** IA só para programação.
3. **Pareto:** ele está testando e gostando.
4. **Bolt.new:** "a melhor". Tem versão grátis limitada e a paga "mil vezes melhor". A própria Vex está criando os 3 temas dela com o Bolt.

**5. Criando a seção ao vivo com o Bolt (00:32–00:54)**
1. Instrução simples: "Quero colocar vídeos do TikTok embaixo da minha página de vendas. Esse script será adicionado à Shopify em um bloco de seção."
   O Bolt gerou uma **seção** completa em ~1 minuto, não um Custom Liquid.
2. Na Shopify: Editar código → **Sections → Adicionar nova seção** → nome igual ao do código ("video-gallery") → colar → salvar.
3. **Resultado:** em Adicionar seção aparece "Video Gallery", com campos para thumbnail e URL de cada vídeo.
4. **Primeiro problema:** só aceitava links do YouTube ou Vimeo.
   Grisi explica: vídeo vindo do YouTube ou do Vimeo deixa o site mais pesado. O link de arquivo da Shopify ("cdn.shopify.com/s/files/...") "ocupa muito menos espaço e pesa muito menos".
   Usar imagens e vídeos assim no site inteiro "é um trampo fodido", "um serviço que quem faz cobra caro".
5. **A correção:** cole no Bolt o código do Custom Liquid que já funcionava e peça a seção "igual a esse". Ele gerou a "TikTok video slider", com campos para os vídeos e degradê de fundo editável (gradient color 1 e 2).
6. **Ficou "literalmente igual"** ao script original. O único bug: o fundo ficava diferente quando as duas seções estavam ativas, porque um script interferia no outro. No celular ficou "até melhor": aparece um pedaço do próximo vídeo, "dá vontade de passar".
7. **Tempo:** "uns 3–4 minutos. Na aula passada, 2 horas."
• **A dica do fluxo:** use o Bolt para criar a seção inteira e o ChatGPT (Liquid Section Builder) para ajustes pequenos (título, espaçamento). Ele lembra: "a IA às vezes esquece alguma coisa. Seja específico no prompt."
• **Grisi:** "uma seção básica que um programador faz em 30 minutos e cobra milhares, ela fez em 10 segundos". E: dá para vender esse serviço, "porque quase ninguém faz".
• Ele diz que conheceram o Bolt num mastermind pago.

**6. Referências gringas que ele começa a mostrar (00:52–00:54)**
• **Old Money (de novo):** usa o Impact, mas muito modificado. A descrição fica do lado esquerdo (no Impact padrão é do lado direito), usa o app de reviews Loox e scripts na página. "A taxa de conversão deles é altíssima."
• **A marca gringa de clareamento dental:** site Shopify também bem modificado. A explicação dele continua na parte 2.

🇧🇷 **Só Brasil (parte 1):** a média de conversão "1–1,5%" que ele cita é do Brasil, o snippet do checkout Yampi e os preços dos apps em R$. Vale igual no global: as seções de vídeo, as IAs, os links de arquivo da Shopify e a lógica de conversão e CPA.

## Vex parte 2. Parte 2 de 3 (00:54–02:08)

Termos novos desta parte:
• **Custom Liquid:** um bloco do editor de tema da Shopify onde você cola código (HTML, CSS, JavaScript) e ele aparece na loja como se fosse uma seção nova.
• **Código-fonte (Ctrl+U):** o código que o navegador recebe de um site. Dá para abrir em qualquer loja e procurar um trecho com Ctrl+F.
• **Bolt (bolt.new):** uma IA que escreve código a partir de um pedido em texto. Na aula ele é usado para criar seções da Shopify.
• **Token:** a "moeda" das IAs. Cada pedido gasta tokens, e o plano define quantos você tem.
• **Pop-up de newsletter:** a janela que aparece pedindo o e-mail do visitante em troca de um desconto.
• **Slider infinito:** uma faixa de imagens que passa sozinha, sem parar.

**Por que fugir da loja "igual a todas" (00:54–01:15)**
• Exemplo de fora: uma loja gringa de clareamento dental que, segundo eles, fatura "meio bilhão". Tem animações na página e oferta em escada: compre 3 ganhe 1, compre 5 ganhe 2 (o pacote de 5 sai a US$39).
• Exemplo do Brasil: a Salve, citada como um dos maiores cases de Shopify no país.
• Lojas drop de suéter (Riviera, France, Fiorina): todas com a mesma estrutura, "só muda a cor".
• A Blaze vende o mesmo produto por R$500–600, enquanto as lojas drop vendem por R$170–200. A diferença é a marca e a apresentação.
• Por que isso importa: o cliente que já viu várias lojas idênticas passa a desconfiar e acha que é golpe.
• Singular: fotos modificadas com IA e tema Prestige. Comparação entre a Fiosato (tema Sabino modificado) e a Bellis.
• Um cliente deles com o tema Sabino sem mudanças chegou a 700 mil e depois ficou instável.
• A "receita" que eles dão: **estrutura diferenciada + criativo autoral + tráfego bom**.

**Biblioteca de seções do Daniel (01:15)**
Ele mostra as seções que guarda prontas: CTA com review no estilo Amazon, tabela de comparação, "produtos vendidos" e aviso de estoque.

**Ao vivo: copiando o slider de imagens da Old Money (01:20–01:40)**
Passo a passo que ele fez:
1. Abriu a loja Old Money, apertou Ctrl+U (código-fonte) e, com Ctrl+F, buscou um texto que aparece na seção para achar o código dela.
2. Juntou o código de 2 seções e colou num bloco Custom Liquid. Funcionou na primeira tentativa.
3. Trocou a fonte para serifada e o texto para "+75 mil clientes...".
4. Depois colou esse código no Bolt com o pedido "crie uma sessão com este custom liquid". O Bolt devolveu uma seção "infinite image slider" com ajustes no editor: espaço entre imagens, tamanho no celular, margem do botão e velocidade da animação. Ela intercala as imagens sozinha. A conclusão dele foi que ficou "melhor que o script", em 2 minutos.
• Preço do Bolt citado: cerca de US$20 por mês por 10 milhões de tokens. O plano grátis tem uns 900 mil.
• Sugestão de um aluno: pedir ao ChatGPT para escrever um pedido detalhado e depois colar esse pedido no Bolt.

**Ao vivo: vídeo flutuante tipo stories, inspirado na Saint Germain (01:40–01:50)**
• Pediu ao Bolt uma seção "float-story-player". Saiu com 360 linhas e funcionou de primeira: uma bolinha de vídeo flutuando na página, que abre como no Instagram, com vários stories (vídeo ou imagem).

**Ao vivo: pop-up de roleta de cupom (01:50–02:08)**
1. Pegou a seção de pop-up de newsletter que já vem no tema e pediu ao Bolt para transformá-la numa roleta, **mantendo a ligação com a lista de clientes da Shopify**.
2. Na primeira tentativa a roleta não apareceu. Ele corrigiu pedindo explicitamente para não remover a coleta de dados e para fazer o pop-up aparecer.
3. Resultado: roleta com 8 fatias de cupom (ex.: 15OFF). O e-mail digitado vai para a lista de clientes da Shopify, e eles conferiram isso ao vivo.
4. Uma versão com som feita pelo ChatGPT quebrou. A do Bolt, com som e cores ajustáveis no editor, funcionou, mas com defeito no computador: "tem que tomar cuidado, está bugando um pouquinho o site".
• Isso pesa o site? A animação em CSS só roda quando a pessoa clica, então pesa pouco. O slider que passa sozinho pesa um pouco.
• Contexto que eles dão: um programador indiano cobraria cerca de US$200 por uma seção dessas.

⚠️ Nota minha, não da aula: copiar o código de outra loja pode esbarrar em direito autoral do tema. Eles mesmos usam como inspiração e depois reescrevem com o Bolt, que é o caminho mais seguro.

## Vex parte 2. Parte 3 de 3 (02:08–02:43 + checklist)

Termos novos desta parte:
• **Remarketing:** voltar a falar com quem já visitou ou deixou o contato, por e-mail, SMS ou anúncio.
• **PageSpeed:** ferramenta grátis do Google que dá uma nota de velocidade ao site (0 a 100).
• **Template de produto:** um "molde" de página de produto no editor da Shopify. Você pode ter um molde padrão e outros só para certos produtos.
• **Cross-sell:** oferecer um produto complementar na mesma página para aumentar o valor do pedido.

**Roleta: ajustes e o que ainda faltava (02:08–02:28)**
• As cores dá para trocar no editor (cor 1, cor 2, botão). Conselho dele: siga a paleta da loja. Ele deixaria preto e branco com o botão numa cor de destaque.
• O defeito restante: o cupom só aparecia direito dependendo do tamanho do monitor. No celular ficou certo, no computador a roleta cortava.
• Pedidos dos alunos que ele disse ser possíveis: animação final de "você ganhou", um botão para copiar o cupom com um clique, coletar também o telefone e um pop-up com carrossel de produtos.
• Onde ficam os e-mails: em **Clientes**, na Shopify. Ele mostrou a lista com todos os alunos que se inscreveram ao vivo. "Agora eu vou remarketar todo mundo."
• Por que fazer isso: com essa lista dá para montar e-mail e SMS marketing. "O drop é só uma logística", mas a estrutura em volta pode ser grande.
• Economia: apps de pop-up custam US$15–20 por mês (um que eles olharam custava cerca de R$100 por mês, com limites). Em um ano dá "um salário mínimo".
• Velocidade: a loja Saint Germain usa muitos apps e travava no computador (41 no celular e 52 no PageSpeed). Para ele, o PageSpeed serve de referência, mas é preciso conferir se o que ele aponta acontece de fato.
• O Bolt bateu o limite diário de tokens no meio da aula, e a demonstração parou aí.

**Mensagem dele sobre ritmo (02:28)**
"Tira um dia, senta na cadeira e personaliza a loja toda diferenciada." Se não tiver tempo, delegue à IA, que é mais barata do que pagar US$200 a um programador.

**Perguntas dos alunos (02:30–02:36)**
• Dá para criar review pelo Bolt? Sim. Dá até para criar um app e subir na Shopify com conta Shopify Partner.
• Funciona em qualquer tema? "Qualquer tema."
• Dá para mexer no carrinho? É outra história: o carrinho não aceita seções e mexe em JavaScript e no checkout. "Tem que tomar muito cuidado para não ferrar seu tema."
• App de reviews que ele usa: **Loox** (o mesmo da loja Udmone, segundo ele).
• Grade de fotos com vídeo entre elas: dá, mas é uma mudança avançada na seção de página de produto. Alguns temas já suportam.

**Ao vivo: página de produto estilo landing page com templates (02:36–02:44)**
Por que fazer: num produto que está escalando, uma página com mais "copy" sobe a conversão, mais do que só a descrição. Mas dá trabalho, porque é página por página. Por isso ele não usa em todos os produtos.
Passo a passo:
1. No editor de tema, abra **Páginas de produto > Default product**. Tudo o que muda ali vale para todos os produtos.
2. Monte no Default a base que serve para todos (ex.: reviews da loja).
3. Para um produto especial, clique em **Create template**, dê um nome (ex.: "TikTok vídeo") e escolha o Default como base.
4. Nesse template novo, adicione seções do tema. No Impact (cerca de 40 seções) ele usou **Before/After** (antes e depois do uso) e **Imagens com texto em rolagem**, que trocam conforme a pessoa desce a página.
5. Na Shopify, vá em **Produtos**, abra o produto e, em **Template do tema**, troque de Default para o template novo. Salve e atualize a página.
• Exemplo real: a Udmone usa o mesmo tema bem modificado. Mostra o básico, um cross-sell, a descrição em abas que abrem e fecham (detalhes, trocas, tamanhos) e, abaixo, a parte de copy. Isso só em alguns produtos (nos mocassins sim, na camiseta não).

A parte de 02:43 em diante (as 5 lojas analisadas ao vivo) está logo abaixo, loja por loja.

🇧🇷 Só Brasil nesta aula: mostrar parcelamento na página e o exemplo de lojas brasileiras (Salve, Blaze, Fiosato).

**Checklist da aula (vira skill de personalização de loja)**
☐ A loja não pode ser igual às outras do nicho: estrutura própria, criativo autoral e bom tráfego.
☐ Tenha uma biblioteca de seções prontas (review estilo Amazon, comparação, vendidos, estoque).
☐ Para recriar uma seção que você viu: Ctrl+U, Ctrl+F no texto, Custom Liquid, depois Bolt para virar seção editável.
☐ Ao pedir ao Bolt, diga o que **não** pode ser removido (ex.: coleta de dados do pop-up).
☐ Teste toda seção nova no celular **e** no computador.
☐ Pop-up de e-mail ligado aos Clientes da Shopify; use a lista para e-mail e SMS.
☐ Prefira animação que roda só no clique; cuidado com sliders automáticos e muitos apps (confira no PageSpeed).
☐ Não mexa no código do carrinho sem cuidado.
☐ Em produtos que escalam, crie um template de produto com copy estilo landing page.

## As 5 lojas analisadas ao vivo, loja por loja (02:43–03:40)
Quem fala é o Grisi, o Daniel e, em alguns momentos, o Gustavo. A legenda não identifica quem fala.

**Afro Wigs: perucas para cabelo cacheado, tema Impact, ticket acima de R$1.000 (02:45)**
• Ícones de benefício (frete, parcelamento, segurança) estavam como imagem e ficaram pequenos e ruins de ver no mobile. Trocar por um script que passa automático, com "frete grátis" maior.
• A loja estava "irada" no desktop, com home e banners bem trabalhados.
• "Sem avaliação" aparecia no card e embaixo do título: "ou você adiciona avaliação em tudo ou você tira".
• O título estava grande demais, "roubando muita atenção". O texto pode ficar, mas a fonte tem que diminuir.
• Descrição com texto demais. Deixar mais humanizada.
• A maior objeção desse cliente é "visualizar a aplicabilidade". Faltam sections com passo a passo de como colocar a peruca e com os cuidados, em imagem ou texto curto.
• Os cuidados são iguais para toda peruca. Dá para fazer **um template de descrição universal** e aplicar em todos os produtos, ajustando só o que for específico.
• O Impact tem mais de 30 sections prontas, então dá para profissionalizar sem código.
• "Ninguém vai fazer uma compra de uma peruca de mais de mil reais num site aleatório" sem essas informações.
• O ponto principal, dito pelo Grisi: a home estava ótima, mas o tráfego (catálogo ou produto único) cai na **página do produto**. "Se você deixa a sua homepage muito personalizada, mas não personaliza a página do produto, você vai perder muita venda."
  • Faltava hierarquia visual e imagens descritivas e objetivas.
  • Outro produto (Olivia Lacy, com 7 avaliações) tinha os mesmos problemas.
• O carrinho em página separada deve virar **carrinho lateral**, porque a outra página dispersa a pessoa e o lateral permite cross-sell.
• 🇧🇷 Mostrar o parcelamento embaixo do preço ("3x sem juros", ou uma tabela com e sem juros, sem ficar grande demais), porque em ticket alto a maioria paga no cartão e não no Pix. A referência foi a Fiosato.

**Las Brasileiras: acessórios, porta-joias (02:55). Loja iniciante.**
• A dona trocou o nome da marca por conflito com uma marca de boné (🇧🇷 registro no INPI). A loja ainda não estava indexada no Google.
• O script de stories que ela tentou instalar "não deu certo", porque foi feito no ChatGPT.
• Tirar "Acessórios" do nome no logo, porque "Las Brasileiras" basta.
• Os banners estão bem trabalhados, "pra começo tá ok".
• Mais vendidos:
  • Os nomes ocupavam 3, 2 e 1 linha. Padronizar o tamanho dos nomes.
  • O verde no "12x de R$7,49" não combina com a identidade.
• A identidade era só preto e branco. Faltava uma **cor secundária ou terciária** para botões e destaques.
• O botão de comprar tinha outra cor. Padronizar todos os botões com o mesmo código de cor.
• Um bloco de texto tinha informação demais e o logo duas vezes. Deixar mais objetivo.
• Página do porta-joias:
  • O verde no preço e as avaliações só em alguns produtos (tira ou põe em todos).
  • A descrição tem muito texto. "Instala o Clarity, que você vai ver que o cliente morreu aqui."
  • Faltavam dados objetivos: peso (92 g), dimensões, número de compartimentos.
  • O trecho de baixo, feito como design de landing page, ficou "interessante", mas ainda com a logo antiga. O melhor seria transformar em section do tema.
• Do carrinho ao checkout:
  • Os botões estavam em verde, preto e azul, cada um de uma cor.
  • O botão do carrinho devia ser preto.
  • "Ver carrinho" devia dizer "Finalizar compra".
  • O caminho estava longo demais. Pular a página do carrinho e ir direto ao checkout, "senão você vai perder 50% dos seus leads fundo de funil".
  • O checkout não carregava, porque ela estava configurando a oferta "pague 2 leve 4".

**Cosmos Esportes: tênis de corrida, fotos próprias (03:08). Exemplo positivo.**
• Header transparente em cima do banner: escurecer a imagem com um efeito para dar leitura, inclusive no mobile.
• Página do produto: "tá mais bem construída".
  • Usa as sections do tema.
  • Tem tabela de medidas (inspirada na Fiosato), especificações técnicas, cross-sell e fotos com a caixa.
  • Único ajuste: o verde do "envio prioritário".
  • "A descrição não tem o que melhorar." Os apresentadores recomendaram essa descrição como referência para os outros alunos.
• Placa de carbono: os concorrentes dizem que é de carbono e a dele é de plástico. Dizer que é de carbono "é antiético" e abre margem para reclamação (🇧🇷 Reclame Aqui e Procon). Melhor dizer só que existe uma placa. Um tênis com placa de carbono de verdade custa cerca de 10 vezes mais.
• ⚠️ Nota minha, não da aula: na aula "Análises de Lojas", a mesma Cosmos levou nota 6,5 na página de produto por excesso de blocos. Não sei qual das duas gravações é mais recente.

**Loja de shorts e moda fitness masculina, com oferta "compre 1 leve 2" (03:25). O nome não aparece na legenda.**
• Algo em cima do banner deixava a imagem escura. Ver na área do tema.
• Os textos de promoção e coleção masculina estavam grandes demais.
• Positivo: sections da Shopify bem usadas, blog, FAQ, tabela de medidas, variações, benefícios (dry fit, elasticidade, bolso interno).
• Uma imagem grande demais "pode estar prejudicando você no mobile".
• Um elemento estava "puxando errado".
• Algo estava travando e dando lag no mobile. Tirar.
• O cálculo de frete falhava em algumas cidades. Sugestão: frete grátis, porque o aviso estranho no meio da navegação "causa uma impressão".
• No carrinho, pôr **cross-sell** (o ticket é baixo), mesmo já tendo order bump.
• Trocar o verde claro por um verde mais tranquilo.
• O tamanho dos textos estava "muito grande".
• Os apresentadores disseram que a descrição está parecida com a da Cosmos: bem construída.

**Loja de prata 925, minimalista, só Facebook (03:29), e a segunda loja do mesmo aluno (03:35)**
• Pegada minimalista: "eu curto". O rose gold "lembra joia".
• Faltava algo sobre frete, num estilo minimalista também.
• Na página do produto, o texto de frete estava grande demais e escondido numa aba. Deixar visível sem precisar clicar.
• Algumas fotos mostram que o produto "vem da China". Ajustar no Photoshop.
• Os banners têm baixa qualidade no desktop (no mobile estão melhores). O "visualizados recentemente" é bom.
• Botão verde trocado pelo rose gold da paleta, e carrinho lateral.
• **Caso do carrinho lateral:**
  • Ele pôs carrinho lateral e a conversão caiu cerca de 12% em duas semanas. "Duas semanas já é um tempo alto", então já dá para concluir.
  • A explicação aceita na aula: com carrinho em página, chega menos gente ao checkout, mas mais qualificada. Com o lateral, chega mais gente, só que menos qualificada. É preciso comparar a mesma etapa do funil.
  • A recomendação final continuou sendo o carrinho lateral.
• **Conversão no checkout: 40% é a média, 60% é alta.**
• Segunda loja do mesmo aluno (bolsas, ticket mais alto, começando no Google):
  • comunicação "pouco receptiva" e imagem grande demais no desktop;
  • home "rala", com só 2 banners e 2 coleções;
  • título pequeno demais perto do preço: o preço domina "e pode assustar";
  • só duas fotos, sem modelo usando;
  • carrinho lateral, "mesmo que a taxa de conversão seja menor".

**Resumo das 5 lojas: o que se repetiu**
• **Página do produto no mesmo nível da home.** É onde o tráfego cai (Afro Wigs, bolsas).
• **Descrição:** pouco texto. Passo a passo, cuidados e dados objetivos (peso, medida, compartimentos) em imagem ou section, com template universal quando a informação se repete (Afro Wigs, Las Brasileiras). Cosmos é o modelo.
• **Avaliações:** em todos os produtos ou em nenhum (Afro Wigs, Las Brasileiras).
• **Hierarquia:** o título não pode competir com o preço, nem para mais nem para menos (Afro Wigs, bolsas).
• **Cores:** paleta com cor primária, secundária e de destaque, e o mesmo código em todos os botões (Las Brasileiras, prata 925, shorts).
• **Mobile:** sem imagem pesada, sem elemento travando, ícones legíveis (Afro Wigs, shorts).
• **Carrinho:** lateral com cross-sell, botão "Finalizar compra" e o caminho mais curto até o checkout (todas).
• **Frete:** visível sem clicar, e sem cálculo que falha (prata 925, shorts).
• **Fotos:** sem sinal de "vem da China", com modelo usando, e várias fotos (prata 925, bolsas).
• **Honestidade nas especificações** (Cosmos).
• **Medir antes de decidir:** Clarity, uma janela de 2 semanas e a mesma etapa do funil.

## Perguntas finais (03:40–03:50)
• **Produto que já tem marca conhecida** (exemplo: tênis igual ao da Adidas): vende, sim. O Gustavo teve uma operação assim (Fastbear) e vendeu mostrando benefícios como respirável e antiodor, porque "ele não tá indo atrás de um tênis, a gente apareceu pra ele na hora". O preço costuma ser cerca de 3 vezes menor que o da marca.
• **Criativo que funcionou na loja de tênis do Gustavo:**
  • visual e narrado, com no máximo 30 segundos;
  • a pessoa tira o tênis da caixa, mostra a palmilha e fala dos benefícios;
  • sempre "com a loja de fundo" na tela do PC;
  • muito autoral, porque eram 40 lojas com o mesmo produto;
  • um criativo rodou mais de dois anos.
  Rodaram em TikTok, Google e Facebook.
• **Foto de famoso no site:** "é por sua conta e risco", tanto pelo risco de processo quanto porque, com uma estrutura fraca, gera desconfiança. Eles recomendam pessoas reais, como amigos ou gente da academia, com fotógrafo profissional e pagando se a pessoa topar.
• **App de reviews:** ele usa o **Loox**, o mesmo da Old Money. Um aluno contou que, num dia, o app de reviews dele perdeu todas as reviews com imagem. A legenda não deixa claro qual app era.
• **Velocidade:** usar o PageSpeed só como referência e conferir com extensões se o problema apontado existe de fato. A Saint Germain tinha nota 41 no mobile e 52 no desktop, por usar muitos apps.
• **Selo de confiança** (03:45): ele mostra um pacote com mais de 60 sections próprias. Um dos itens é um selo do **Trustpilot**, que ele diz ser "mais utilizado na gringa".

**🇧🇷 Só Brasil nesta aula:** parcelamento e tabela de juros, Pix, Reclame Aqui e Procon, registro no INPI, preços de app em reais, a média brasileira de 1 a 1,5% de conversão e o snippet da Yampi (00:03). O CartPanda foi citado numa pergunta, e o Daniel disse que não conhece.
