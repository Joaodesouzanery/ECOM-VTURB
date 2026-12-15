# Aula 22: E-mail Marketing

- **Módulo:** 13. E-mail Marketing
- **Quem fala:** Theo
- **Duração:** 2h45
- **Na Hubla:** https://app.hub.la/m/LCJapOFZ0B2o0MQTcQdC/p/DaXH6Yku
- **Etapa do roadmap:** 4. Marca, atendimento e pós-venda (LTV) (ver [ROADMAP](../../ROADMAP.md))

> Extraído da legenda em português da aula, bloco a bloco, com o minuto do vídeo (hh:mm). Só entra o que foi dito na aula.
> 🇧🇷 = vale só para o Brasil (o foco do projeto é drop global, só Shopify).
> "⚠️ Nota minha, não da aula" = observação do Claude, separada do conteúdo da aula.

## E-mail Marketing com o Theo. Parte 1 de 3 (00:00–00:50)
Quem conduz é o Theo, que tem uma agência de e-mail e cuida do e-mail das próprias lojas. O Grisi (chamado de "Felipe" na aula) participa nas perguntas.

**Glossário da aula**
• **ESP (provedor de e-mail):** a plataforma que envia os e-mails em massa e guarda os contatos (Klaviyo, ActiveCampaign, Omnisend, Mailchimp). Na legenda a Klaviyo aparece como "Clávio" ou "clave".
• **Lead:** pessoa que deixou o e-mail com você, mesmo sem ter comprado.
• **Pop-up (formulário de inscrição):** a janela que aparece no site oferecendo um desconto em troca do e-mail.
• **Taxa de inscrição:** de cada 100 visitantes que veem o pop-up, quantos deixam o e-mail.
• **Flow (funil ou fluxo):** sequência automática de e-mails disparada por uma ação da pessoa no site.
• **Gatilho (trigger ou métrica):** a ação que coloca a pessoa no flow, como "Viewed Product" (viu um produto) ou "Started Checkout" (começou o checkout).
• **Time delay:** a espera entre um e-mail e outro dentro do flow.
• **Campanha:** e-mail avulso que você manda num dia escolhido para uma parte da base (lançamento, data comemorativa, conteúdo).
• **Lista:** grupo fixo de contatos, que só muda quando alguém entra ou sai dela.
• **Segmento:** grupo que se atualiza sozinho por regras, como "abriu um e-mail nos últimos 60 dias".
• **Opt-in:** a pessoa aceitar receber seus e-mails. No double opt-in ela ainda precisa confirmar por um segundo e-mail; no single opt-in, não.
• **Entregabilidade:** a chance de o e-mail cair na caixa de entrada, e não no spam.
• **Bounce:** e-mail que nem chega a ser entregue.
• **Taxa de abertura e taxa de clique:** de cada 100 e-mails entregues, quantos foram abertos e quantos tiveram um clique.
• **Assunto e texto prévio:** a linha em destaque e a linha cinza logo abaixo, que aparecem na notificação do Gmail.
• **Cross-sell:** oferecer outro produto (ou mais uma unidade) a quem acabou de comprar.
• **ROI:** quanto volta para cada 1 investido.
• **LTV:** quanto um cliente gasta com a loja ao longo do tempo.
• **UTM:** etiqueta no link que diz de onde veio a venda (por exemplo, do "Email 1 Viewed Product").
• **CTA:** o botão ou chamada que pede o clique ("Continuar comprando").

**Por que fazer e-mail (início)**
• O tráfego pago está cada vez mais caro, e o e-mail aproveita gente por quem você já pagou para chegar à loja.
• Ele citou um ROI médio de 36 dólares para cada 1 dólar investido em e-mail.
• O e-mail também constrói marca: não é só promoção, entram e-mails informativos (como tendências de moda, se a loja é de roupa).

**Qual plataforma usar**
• A recomendada é a **Klaviyo**: melhor integração com a Shopify e melhor custo-benefício.
• ActiveCampaign é boa, porém cara. Omnisend é outra opção (detalhes na parte 2).
• 🇧🇷 A Reportana serve para WhatsApp; para e-mail ela é limitada e entrega pior.

**Os 5 pilares do e-mail marketing**
1. **Leads:** pop-up com desconto. O cliente costuma precisar de uns 7 pontos de contato antes de comprar.
2. **Funis (flows):** produto visto, carrinho abandonado, checkout abandonado, pedido confirmado e rastreio.
   • Carrinho e checkout são coisas diferentes. Quem abandona no carrinho ainda não deixou dado nenhum, e por isso o pop-up é tão importante.
   • Pedido confirmado e rastreio têm as maiores taxas de abertura, então é ali que entra o cross-sell.
   • Exemplo dele nos EUA: 40% de desconto relâmpago, válido por 15 minutos, só para quem comprou nos últimos 10 minutos.
   • 🇧🇷 Na CartPanda, o suporte consegue restringir o cupom desse jeito; na Yampi não dá.
3. **Campanhas:** lançamentos, datas sazonais, conteúdo informativo e prova social.
   • Não viva de desconto: fazer isso o tempo todo "prostitui a marca", nas palavras dele.
   • Crie um Gmail só para assinar a lista de e-mail dos concorrentes e das marcas que te inspiram.
4. **Segmentação:** não mande para quem não abre nada há 90 dias.
5. **Métricas de saúde:** taxa de entrega, de abertura e de clique. Cair no spam derruba a confiança na marca.

**Números de referência que ele deu**
• Participação do e-mail no faturamento: 15 a 20% no Brasil; 30% ou mais nos EUA.
• Taxa de inscrição no pop-up: no Brasil, 3% é o mínimo aceitável e 4 a 5% já é bom; fora (principalmente EUA), 5 a 6%.

**Klaviyo na prática: o pop-up**
1. Sign-up forms, depois Create form. Ele recomenda o pop-up padrão, **sem roleta de prêmios**.
2. Deixe o **teaser** ligado: a bolinha no canto inferior esquerdo que reabre o pop-up depois que a pessoa fecha.
3. Ofereça uma recompensa (o desconto) e coloque um aviso de consentimento: quem se inscreve concorda em receber e-mails promocionais.
4. Desligue o double opt-in: Lists, configurações da lista, consentimento, single opt-in.
5. Teste A/B de pop-ups: compare pelo número de visualizações, e não pelos dias. Ele deixa rodar pelo menos 5 dias.

**Klaviyo na prática: o flow de Produto Visto, passo a passo**
1. Flows, Build your own, e escolha o gatilho **Viewed Product**.
2. Filtros de perfil: "Placed Order zero vezes nos últimos 30 dias" (ou 7) **E** "Started Checkout zero vezes". Ele explica que filtros negativos sempre vão com "E". Assim, quem já comprou ou já está no checkout não recebe e-mail duplicado.
3. Time delay de 30 minutos, depois o primeiro e-mail.
4. O design copia a loja: barra de anúncio no topo e banner logo abaixo.
5. Uma tabela com foto, nome e preço do produto que a pessoa viu, tudo dinâmico:
   • Em Preview & Test, abra as propriedades do evento, copie o campo do nome e do preço e cole no e-mail com formatação.
   • Para a foto, use Image URL e escolha imagem dinâmica.
6. No e-mail de produto visto, não mostre dados de localização, porque parece invasivo. No de checkout abandonado, mostre o endereço e o subtotal.
7. Dê nome aos e-mails no padrão "Email 1 Viewed Product", que funciona junto com a UTM. Escreva o assunto e o texto prévio.
8. **Desligue o Smart Sending.** Ele bloqueia e-mails para quem recebeu outro nas últimas 6 horas, e a pessoa poderia ficar sem o e-mail de confirmação de compra.

## E-mail Marketing. Parte 2 de 3 (00:48–01:30)

**Terminando o flow (00:48)**
• Troque o Smart Sending pelo rastreio por UTM, para quem gosta de verificar de onde veio a venda.
• O flow nasce como rascunho (draft). Quando estiver pronto, mude para live.
• Segundo e-mail: espere 1 dia. Dá para mandar só num horário fixo, por exemplo "esperar 1 dia e enviar às 11h", com fuso de São Paulo (no global, use o fuso do país que você vende ⚠️ nota minha, não da aula).
• Para fazer o segundo e-mail mais rápido, salve o primeiro como template e duplique. Só mudam o assunto, o texto prévio e o conteúdo.
• Desconto em escada é uma opção: o primeiro e-mail sem desconto, o segundo com 5% e o terceiro reforçando os 5%. "Isso é como você quiser trabalhar o seu funil."

**Campanhas e inspiração de design (00:50)**
• Para criar: Campanhas, criar campanha, dar um nome.
• Ele mostrou dois sites de inspiração de e-mails. Num deles você filtra por nicho e por data (Natal, Páscoa) e vê e-mails que convertem bem. O nome de um deles aparece na legenda como "really good". O outro não é dito em voz alta; ele disse que mandaria o link no mapa mental.
• Para nicho tradicional, a dica é a mesma: assine a lista de e-mail das lojas que te inspiram e veja design e assuntos que elas usam.

**Segmentação (00:52)**
• A Klaviyo já cria alguns segmentos prontos. Exemplo: "engajados nos últimos 60 dias", com a regra:
  • abriu um e-mail pelo menos uma vez nos últimos 60 dias, OU
  • clicou num e-mail pelo menos uma vez nos últimos 60 dias, OU
  • entrou na lista nos últimos 30 dias.
• Essa terceira condição é essencial: quem se inscreveu hoje ainda não abriu nada e ficaria de fora da campanha de amanhã.
• Ele não colocou a lista completa de segmentos no mapa mental e ofereceu mandar por WhatsApp a quem pedisse. Esse material não está na aula.
• Por que segmentar: se as taxas de entrega, abertura e clique caem, os provedores (Gmail, Outlook) entendem que o seu conteúdo não interessa. Você passa a cair no spam ou nem é entregue (bounce).
• A frequência depende do engajamento: quem abre toda semana recebe mais; quem não abre há 30 dias recebe menos, porque já está "contando ponto" contra a reputação de quem envia.

**Recapitulando o plano de ação (00:54–01:00)**
• Funis e campanhas dependem do pop-up. Você já paga para levar gente ao site, então precisa de uma boa taxa de inscrição.
• Com produto visto, carrinho e checkout abandonados bem feitos, os funis chegam a 20% da receita sem gastar mais em anúncio.
• Ordem para começar:
  1. Criar a conta na Klaviyo.
  2. Fazer o pop-up.
  3. Fazer o design do e-mail copiando a home da loja: barra de anúncio, banner e, nas campanhas, uma coleção de produtos embaixo. "A forma mais simples de você começar."
  4. Flow de produto visto. É o que mais traz receita no total, porque muito mais gente vê produto do que chega no checkout. O de checkout abandonado converte mais em porcentagem, mas alcança menos gente.
  5. Começar com 3 e-mails: 30 minutos depois, mais 1 dia, mais 1 dia. Depois você pode acrescentar outros.
  6. Flow de checkout abandonado.
• No começo não precisa separar o de carrinho abandonado: quem abandona o carrinho já entra no de produto visto.
• **A maior oportunidade desperdiçada**, segundo ele: quem adiciona ao carrinho e não chega ao checkout. Compare as adições ao carrinho no Analytics da Shopify com quantos chegam ao checkout. Sem o e-mail dessas pessoas, você só tem o remarketing de anúncio, que ele chama de "traqueamento capenga".

**Pedido confirmado com cross-sell (01:00–01:06)**
• É disparado o e-mail com maior abertura (junto com o de rastreio). Funciona como um upsell de um clique depois da compra.
• "Para quem roda na gringa isso faz muita diferença, porque lá o segredo do jogo é o ticket médio": o tráfego é caro e ticket baixo dificilmente dá lucro.
• Ele gosta de ser agressivo aqui, com um desconto bom. 🇧🇷 No Brasil é difícil dar 40% numa segunda unidade; fora é mais viável.
• 🇧🇷 Yampi e CartPanda não segmentam bem cupom só para quem acabou de comprar; na CartPanda o suporte resolve. **No checkout nativo da Shopify é mais fácil**, e é o caso do global.
• Cupom ou produto no e-mail? Os dois funcionam:
  • Se faz sentido comprar mais uma unidade do mesmo produto, ofereça com desconto.
  • Se não faz, mostre um complementar. Exemplo dele, loja de roupa masculina: comprou calça, mostre uma grade de camisas logo abaixo da confirmação, com "desconto válido pelos próximos X minutos".
• A grade de produtos pode ser **estática** (você escolhe os produtos) ou **dinâmica** (a Klaviyo escolhe por regra: os que a pessoa viu, ou os mais vendidos dos últimos 30 dias).
• O mais fácil é dar um cupom, como "FLASH40", válido por 15 minutos com 40% off. A pessoa monta o carrinho e aplica no checkout. Na Shopify nativa também dá para criar um link que já aplica o cupom, "um pouco mais difícil".
• A Klaviyo integra muito melhor com o checkout nativo da Shopify do que com checkout transparente.

**Perguntas dos alunos (01:06–01:30)**
• **Por quanto tempo mandar e-mail para alguém?** Se a pessoa não engaja há 60 a 90 dias, dá para tentar uma estratégia de reengajamento. Se nada funcionar em 90 dias, pare de mandar.
• **Taxa de inscrição boa?** Brasil 3% ok, 4 a 5% bom; EUA 5 a 6%; América Latina provavelmente abaixo do Brasil.
• **Fluxos ou campanhas faturam mais?** Com tráfego diário alto, os fluxos, porque falam com gente quente (abandonou ontem). Loja com LTV alto e pouco tráfego tende a faturar mais com campanhas.
• **Como aumentar retenção e LTV?** Agregar algo na vida do cliente, equilibrando campanhas de venda, de conteúdo e de prova social. Outra ideia dele: quando o pedido chega, mandar e-mail pedindo avaliação e um feedback sincero, e oferecer mais alguma coisa. Funciona quando o prazo de entrega é bom.
• **Cashback?** Ele não usa. Se usasse, reforçaria nos e-mails como benefício, junto com frete grátis.
• **Campanha de prova social?** Funciona para loja de um produto só, que transforma ou precisa de demonstração (exemplo: chapinha). Pegue as avaliações do site e transforme em e-mail: depoimento, foto e antes e depois.
• **2,8% de conversão no fluxo de carrinho abandonado é bom?** Depende do custo por carrinho do país. Onde o carrinho é muito barato, a conversão do fluxo tende a ser menor, porque chega gente menos qualificada. Sem ver as métricas, ele não arriscou um número.
• **Que listas e segmentos criar?** Basta a lista padrão "Email List"; ele usa muito mais segmentos.
• **Lista de supressão (01:14):**
  • Ao criar uma campanha, você escolhe para quem mandar e também para quem **não** mandar. No campo "não enviar", entra a lista de supressão: quem não engaja e quem marcou como spam.
  • Depois, apague esses perfis da conta. A Klaviyo cobra por perfis e por envios, e mil perfis parados podem jogar você num plano mais caro automaticamente.
  • Ele não mostrou a tela de exclusão para não vazar dados.
• **Comentário do Grisi (01:16):** não existe roteiro para seguir 100%. Assine listas de várias lojas, estude e fuce a plataforma; há pouco conteúdo de Klaviyo em português e muito em inglês. Com a Klaviyo bem feita, você nem precisa dos e-mails automáticos da Shopify, Yampi, CartPanda ou AppMax. O cross-sell no e-mail pode retomar um order bump que a pessoa ignorou, explicado com mais calma.
• **Pop-up de roleta (01:20):** ele testou fora do Brasil e as pessoas cadastravam outros e-mails para tentar outro prêmio. Para quem está começando: pop-up normal. "Todo mundo quer desconto, não é só no Brasil."
• **Desligar os e-mails da plataforma de checkout?** Sim, todos os que der. A Shopify não deixa desligar o de pedido confirmado. O motivo: centralizar tudo na Klaviyo, com o design da marca, e não mandar e-mail repetido.
• **Base mínima para ter resultado?** Mesmo começando do zero, os funis já dão resultado. As campanhas é que dependem de base.
• 🇧🇷 **Reportana para e-mail?** Muito limitada. As grandes (Klaviyo, ActiveCampaign) têm boa reputação com Gmail, Yahoo e Outlook. Plataforma fraca ou envio manual em massa cai no spam.
• **Tendências?** Ele não segue tendência; segue princípios: falar com quem tem interesse e criar um canal próprio com o cliente.
• **E-book?** Ele não usa, mas acha excelente como conteúdo de valor. Mande em PDF ou com link; o que importa é o texto do e-mail que faz a pessoa querer.
• **Custo da plataforma (01:26):** varia com o tamanho da base e o volume de envios. Na loja principal dele (brasileira), paga uns 450 dólares por mês e fatura em média 110 mil reais por mês só com e-mail, "um ROI de, sei lá, 50". A base tem uns 30 a 40 mil contatos, de cabeça.
• **Plano grátis?** Existe, mas é pouco. Quem vende uns 20 mil reais por mês já sai dele. A lógica dele: pagar mil reais numa ferramenta que pode trazer 20 a 40 mil vale a pena.
• **Quanto do faturamento vem do e-mail?** Nos clientes, ele mira 15 a 20% nos primeiros meses; na loja dele, uns 20%.
• **Omnisend?** Nasceu mais barata para concorrer com a Klaviyo, é mais famosa fora do Brasil e já está subindo o preço. Ele não testou a fundo e acha os recursos mais limitados, com reputação menor.
• **Como saber quanto veio do e-mail?** O painel da Klaviyo atribui as vendas: mostra o faturamento de e-mail, a porcentagem sobre o total e quanto veio de cada campanha e de cada flow. Replique o que funciona.

## E-mail Marketing. Parte 3 de 3 (01:30–02:45)

**Como não cair no spam (01:30)**
• Tenha boa taxa de abertura e de clique, e não mande para quem não engaja (a lista de supressão).
• Abertura vem do assunto e do texto prévio: use o que você sabe de copy. A IA pode ajudar, "mas ela nunca vai ser tão boa quanto a sua cabeça".
• Clique mostra que o conteúdo foi relevante, e isso é um sinal positivo para os provedores.
• **Coloque um CTA logo na primeira dobra**, no banner ou logo abaixo dele, para a pessoa não precisar rolar. Ele lembra que isso vale também para o site.
• Comentário do Grisi: na loja dele, a Klaviyo sairia por uns 360 dólares por mês. É pouco para o retorno, desde que haja segmentação e flows bem montados.

**Por onde começar (01:34)**
• Ordem: conta na Klaviyo, pop-up, flow de produto visto, depois checkout abandonado, depois pedido confirmado e por último rastreio.
• Mailchimp: ele nunca usou. É mais comum fora do Brasil.
• Todas as grandes marcas de varejo fazem e-mail. Só ter e-mail marketing já passa mais credibilidade, justamente porque as grandes usam.
• **Comunidade de WhatsApp via e-mail?** Dá para colocar uma seção no fim de todo e-mail ("entre na nossa comunidade para descontos exclusivos") com um botão. O Grisi acha o caminho longo demais (pop-up, e-mail, rolar até o fim, WhatsApp) e prefere uma página de captura que manda direto para o grupo.

**Ideias de campanha (01:38)**
• Assine a lista das marcas de referência do seu nicho. Em moda feminina, ele cita uma marca que a legenda escreve "Chutes", como "uma das melhores" pelo volume e variedade de assuntos.
• Exemplos de ideias simples que, segundo ele, convertem muito: horóscopo do mês com uma peça para cada signo; "a cor vermelha está em alta" com 10 produtos vermelhos.
• Crie uma caixa de e-mail só para assinar lojas. Dá para se inspirar no que elas fazem, sem copiar.
• **Brasileiro lê e-mail?** Sim: a abertura do e-mail de pedido confirmado passa de 50%.
• Aparecer na caixa de entrada pelo Google (Display e Geração de Demanda) é Google Ads, não e-mail marketing.

**E-mail junto com os outros canais (01:42)**
• Ele roda Facebook, Google e TikTok. O e-mail chega a 20% do faturamento justamente porque a jornada de compra é longa e o e-mail captura os leads que os anúncios trazem.
• A virada para ele foi pensar: "Estou investindo 2 mil reais por dia no Facebook... essas pessoas estão adicionando ao carrinho... e eu não tenho o dado delas."
• Ele cuida do e-mail e do Facebook Ads e delega TikTok e Google: "se tem uma pessoa que faz melhor que eu, não faz sentido eu não delegar".
• **Medo de não dar retorno (Grisi):** o único gasto é a plataforma. Com uns 20 a 25 mil clientes, fica em 350 a 400 dólares por mês (ele multiplica por 6 e chega a uns 2.400 reais). Quem está começando, com poucos pedidos, paga bem menos. Com uma loja que já tem base, "a probabilidade de dar errado é quase zero".

**Aluno com 17.876 clientes e nenhum e-mail enviado (01:48)**
• Não existe "e-mail de visualização" como no Facebook: "e-mail é e-mail".
• Primeiro monte a segmentação, porque nem todo mundo deve receber. Depois faça o planejamento.
• Comece com **2 a 3 envios por semana** (ele começou com 2). Uma base grande que nunca recebeu nada não está acostumada, e o domínio não está "aquecido", o que prejudica a entrega.
• Proporção: a cada 3 promocionais, 1 informativo, ou o contrário. Teste qual serve para a sua marca. O objetivo é virar referência no nicho, não só vender.
• Mesmo com essa base, implantar os funis primeiro rende mais, porque milhares de visitantes chegam todo dia, às vezes mais qualificados do que a base antiga.
• A Klaviyo cobra pelo número de **perfis ativos**, não só por e-mail enviado. Com 17 mil perfis, ao sincronizar você já cai num plano mínimo de 20 mil perfis; não dá para ficar no grátis importando a base.
• Todas as plataformas boas cobram em dólar.

**Montagem ao vivo na loja de um aluno (01:54–02:38)**
Eles usaram a conta de uma loja da comunidade.
• O pop-up da loja estava desativado, e por isso nenhuma ação dos clientes chegava à Klaviyo. **O pop-up precisa ser o da Klaviyo** para os gatilhos funcionarem; o pop-up do tema não serve.
• O formulário só funcionou depois de assinar um plano pago (o mais barato, uns 30 dólares segundo ele) e ativar a Klaviyo no tema da Shopify.
• Na hora de pagar apareceu um campo de IVA ou GST. Ele disse que é imposto da Europa e que não precisava preencher. 🇧🇷 Isso foi para uma loja brasileira; ⚠️ nota minha, não da aula: numa empresa de fora o campo pode ser relevante, vale conferir com o contador.

*Pop-up, passo a passo (02:08):*
1. Formulários de inscrição, usar um template, nome "Pop-up 01", lista padrão.
2. Teaser ligado, em formato de círculo no canto esquerdo, aparecendo **depois** que a pessoa fecha o pop-up. Use um ícone de presente ou de cupom no lugar do texto.
3. Desconto: 5% ("depois vocês mudam").
4. Formato pop-up, tamanho médio. Ele não gosta de pop-up enorme, porque fica invasivo.
5. Texto: "Quer ganhar 5% off no seu primeiro pedido?". Campo de e-mail, botão "Receber desconto" e um botão menor "Não, obrigado" para fechar.
6. Hack para quando a inscrição estiver baixa: deixar o X de fechar branco, da cor do fundo, porque a pessoa procura o X por reflexo. Nesse caso, deixe o "Não, obrigado, fechar formulário" bem visível. Ele não começaria assim.
7. Sem SMS.
8. Tela de sucesso: "Obrigado por se inscrever", com o cupom num retângulo de borda arredondada, parecendo um botão de copiar. O cupom pode ser fixo (o mesmo para todos) ou dinâmico (um código único por cliente, gerado pela Klaviyo).
9. Aviso de consentimento embaixo.
10. Ele cita que uma das maiores lojas de drop, que a legenda escreve "oldmoney.com", usa exatamente esse pop-up simples, sem imagem.

*Flow de produto visto na loja real (02:16):*
• Mesmo gatilho e filtros da parte 1, aqui com "comprou zero vezes nos últimos 7 dias" e "iniciou checkout zero vezes nos últimos 7 dias". Quem chegou no checkout vai para outro funil, para não receber e-mail duplicado.
• 🇧🇷 Como a loja usava Yampi, o gatilho de checkout só apareceria depois de integrar a Yampi à Klaviyo. No global, com checkout da Shopify, o gatilho já vem da Shopify.
• Espera de 30 minutos. Assunto padrão: "Viu algo que te interessou?" com um emoji ("é sempre legal colocar um emoji"). Texto: "Percebemos que você gostou do [produto]", com o nome dinâmico.
• Smart Sending desligado e UTM ligada.

*Design do template de e-mail (02:20):*
1. Barra de anúncio no topo, com a cor da loja (ali, azul-escuro).
2. Banner: "alguma foto boa que vocês tenham da loja".
3. Bloco em 2 colunas: foto do produto à esquerda e nome e preço à direita, dinâmicos.
4. **Botão "Continuar comprando" logo abaixo do produto**, em largura total, com o link dinâmico que leva direto à página do produto, e não à home (o CTA na primeira dobra).
5. Grade "Achamos que você também pode gostar":
   • 2 produtos por linha, lado a lado também no celular (sem empilhar; ele diz que é gosto).
   • Estática (você escolhe) ou dinâmica com um feed. Ele criou o feed de "best sellers" (mais vendidos em 90 dias, podendo filtrar por coleção) e mostrou o de **remarketing**: primeiro os produtos que a pessoa viu ou adicionou ao carrinho; se não houver histórico, os mais vendidos dos últimos 90 dias. Ele usou 4 linhas.
   • O "Shop Now" da grade leva à página do produto. No funil de checkout, o botão pode levar direto ao checkout.
6. No fim, 4 colunas com um banner de cada coleção da loja.
7. Rodapé com links de Instagram, TikTok, Facebook e WhatsApp.
8. Reforce o cupom de 5% que a pessoa ganhou no pop-up e não usou: embaixo do "Continuar comprando" e embaixo da grade.
• No preview, olhe o **tamanho total do e-mail**: e-mail pesado não é bem entregue pelo Gmail. Use fotos em **JPEG, não PNG**, e comprima tudo.
• Esse mesmo template serve para todos os outros funis.

**Últimas perguntas (02:36–02:45)**
• E-mails que são uma imagem única, clicável: em geral são de empresa grande, feitos no Figma e importados. Para começar, monte pela própria Klaviyo, que é mais simples.
• **Assunto x conteúdo:** o assunto é a "headline" da notificação do Gmail, e o texto prévio é a linha de baixo; os dois decidem a abertura. Dentro do e-mail, a barra de anúncio pode dizer algo como "frete grátis para todo o Brasil".
• Assuntos agressivos ("você ganhou um desconto exclusivo", "lembrete: o desconto expira em breve") só em momentos estratégicos e **mais nos funis do que nas campanhas**, para não parecer "desconto, desconto, desconto".
• Remetente: configure o envio pelo domínio da loja (sualoja.com) e escolha o nome que aparece, normalmente o da loja.

**Checklist da skill: e-mail marketing (Klaviyo + Shopify)**
☐ Conta na Klaviyo integrada à Shopify, enviando pelo domínio da loja, com o nome da loja como remetente
☐ Pop-up da Klaviyo (não o do tema) ativo no tema, sem roleta, tamanho médio, 5% de desconto, teaser em círculo à esquerda, botão "Não, obrigado" e aviso de consentimento
☐ Single opt-in; sem SMS; cupom fixo ou dinâmico na tela de sucesso
☐ Meta de taxa de inscrição: 5 a 6% nos EUA (3% no Brasil é o mínimo)
☐ Template de e-mail copiando a home: barra de anúncio, banner, produto dinâmico, CTA na primeira dobra, grade de remarketing, coleções e rodapé com redes
☐ Fotos em JPEG comprimidas; conferir o tamanho total no preview
☐ Flow 1, Produto Visto: filtros "comprou 0 vezes" E "iniciou checkout 0 vezes" (7 ou 30 dias), e-mails em 30 min, +1 dia e +1 dia, desconto em escada opcional
☐ Flow 2, Checkout Abandonado: mostra endereço e subtotal, botão direto para o checkout
☐ Flow 3, Pedido Confirmado com cross-sell: mais uma unidade com desconto ou grade de complementares, cupom com prazo curto (exemplo dele nos EUA: 40% por 15 min)
☐ Flow 4, Rastreio; depois, quando o prazo de entrega for bom, o e-mail de pedido entregue pedindo avaliação
☐ Smart Sending desligado e UTM ligada em todos os e-mails; nomes no padrão "Email 1 Viewed Product"
☐ Desligar os e-mails duplicados da plataforma (o de pedido confirmado da Shopify não desliga)
☐ Segmento de engajados 60 dias (abriu OU clicou OU entrou há 30 dias); mais frequência para quem engaja
☐ Lista de supressão em toda campanha; parar de mandar após 90 dias sem engajamento; apagar esses perfis da conta
☐ Base nova: começar com 2 a 3 campanhas por semana, misturando promocional e informativo (3 para 1, ou o contrário)
☐ Gmail separado só para assinar concorrentes e marcas de referência
☐ Acompanhar no painel: e-mail chegando a 15–20% do faturamento (30% ou mais é a referência nos EUA)
