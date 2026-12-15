# Aula 16: Trackeamento

- **Módulo:** 9. Trackeamento
- **Quem fala:** Jhonny Marinho
- **Duração:** 1h31
- **Na Hubla:** https://app.hub.la/m/LCJapOFZ0B2o0MQTcQdC/p/fYdZ8fU6
- **Etapa do roadmap:** 6. Rastreamento (ver [ROADMAP](../../ROADMAP.md))

> Extraído da legenda em português da aula, bloco a bloco, com o minuto do vídeo (hh:mm). Só entra o que foi dito na aula.
> 🇧🇷 = vale só para o Brasil (o foco do projeto é drop global, só Shopify).
> "⚠️ Nota minha, não da aula" = observação do Claude, separada do conteúdo da aula.

## Trackeamento com Jhonny Marinho (1h31)

**Glossário desta aula**
• **Rastreio:** saber de onde veio cada venda (qual canal, qual anúncio). Fica no Google Analytics e não mexe nos anúncios.
• **Traqueamento:** mandar a venda de volta para a plataforma de anúncio (Meta, Google, TikTok) para ela aprender quem compra. Isso sim afeta a otimização das campanhas.
• **Atribuição:** a plataforma decidir qual anúncio "ganha o crédito" pela venda.
• **Pixel:** código da Meta (ou de outra plataforma) instalado no site que avisa o que o visitante fez: viu página, adicionou ao carrinho, comprou.
• **Cookie / FBC:** arquivinho que o navegador guarda para lembrar o visitante. O FBC é o cookie que liga o clique no anúncio da Meta ao visitante.
• **API de Conversões:** envio dos eventos direto do servidor da loja para a Meta, sem depender do navegador. Não é bloqueada, mas atribui mais devagar e depende dos dados do cliente.
• **Evento:** cada ação registrada (PageView = viu página, AddToCart/ATC = adicionou ao carrinho, InitiateCheckout/IC = iniciou checkout, Purchase = comprou).
• **GTM (Google Tag Manager):** ferramenta gratuita do Google para montar e controlar todos os eventos num lugar só. "Web" roda no navegador (pixel); "Server" roda num servidor (API).
• **Stape:** serviço que hospeda o GTM Server (~US$20/mês, segundo ele).
• **UTM:** etiqueta no link do anúncio (utm_source, utm_campaign...) que diz ao Analytics de onde veio a visita.
• **Nota de correspondência (Event Match Quality):** nota de 0 a 10 que a Meta dá para o quanto de dados do cliente você mandou junto com o evento.
• **Desduplicação:** a Meta perceber que o mesmo evento chegou duas vezes (pixel e API) e contar só uma.
• **Connect rate:** de cada 100 cliques no anúncio, quantos realmente carregaram o site.
• **CPM:** quanto custa mostrar o anúncio mil vezes. **CTR:** de cada 100 pessoas que viram, quantas clicaram.
• **ROAS:** quanto voltou de faturamento para cada 1 real investido.

**1. Rastreio não é traqueamento (início)**
• O Analytics serve para saber a origem das vendas. O traqueamento serve para a plataforma otimizar. São coisas diferentes, e muita gente confunde.
• Tempo para a venda aparecer: o Analytics leva cerca de 24h; Meta e Google Ads podem levar até 72h.
• Exemplo dele: a pessoa clicou num anúncio do Google e depois num da Meta, e comprou. As duas plataformas marcam a venda para si. O Analytics dá a venda para o último clique.
• Conclusão dele: os gerenciadores não são exatos. Para saber a origem real, olhe o Analytics. O pixel existe para otimizar, não para "contar as vendas".

**2. "Traqueamento não faz milagre"**
• Primeiro vem oferta, site e preço. Um traqueamento básico e correto já é suficiente para vender.
• O erro mais comum é ter eventos duplicados, não ter "pouco" traqueamento.

**3. Os três níveis de traqueamento**
• **Simples:** a integração nativa (o app oficial da Meta na Shopify). São uns 5 ou 6 cliques, é grátis e tem alguns erros. É por onde ele recomenda começar.
• **Intermediário:** apps pagos como Solomon e Tracklead. Ele não recomenda, por quatro motivos:
  • você não consegue auditar o que eles mandam;
  • eles impõem UTMs próprias, que quebram os canais padrão do Analytics;
  • custam de R$70 a R$100 ou mais por mês, e o preço sobe por plataforma e por pixel (comentário do Grisi);
  • muitos vendem "traqueamento" mas só entregam rastreio e um dashboard.
  O Grisi contou: com o Solomon a experiência foi média; com o Tracklead foi ruim (vendas que não existiam e valor do pedido errado).
• **Avançado:** pelo Google Tag Manager, Web + Server.
  • Cada evento é montado à mão, com o nome certo da documentação, o ID do produto e o valor.
  • Os dados do cliente vão no formato de cada plataforma. Exemplo: telefone "55DDDnúmero" para a Meta e "+55 (DDD) xxxx-xxxx" para o Google.
  • Dá para auditar tudo no modo de depuração do GTM e até mandar uma cópia para uma planilha.
  • GTM Web = o pixel, no navegador. GTM Server = a API, hospedada no Google Cloud ou na Stape (~US$20/mês, único custo fixo).
  • Um programador fazendo tudo em código é a opção mais cara.

**4. Por que existe a API de Conversões**
• Até junho de 2021 o pixel marcava 100%.
• Depois, leis de privacidade (LGPD) e navegadores como o Safari passaram a bloquear cookies de terceiros. O FBC é esse cookie do pixel.
• A API foi criada para isso: não é bloqueada, mas atribui mais devagar e depende de você mandar os dados do cliente.
• Conclusão dele: marcação 100% não existe mais. Sempre há perda e atraso. Quando possível, faça GTM Web + Server, e use o Analytics para ver origem, público, páginas e eventos.

**5. Perguntas dos alunos**
• **"Como subir a nota de correspondência?"** Ela sobe quanto mais dados você manda (nome, e-mail, telefone, cidade, FBP/FBC...), mesmo se forem dados falsos tipo "ABC". Por isso nota alta não prova que está certo. No PageView, nota 9 é impossível, porque só cidade, estado e país vêm do IP. Nota baixa significa que faltam dados. Cuidado com quem "vende nota 9".
• **"Por que minhas vendas aparecem duplicadas?"** Porque tem mais de uma instalação ao mesmo tempo: app + checkout + GTM + a ferramenta de configuração de eventos da Meta ou o Gateway. Regra: só UMA fonte de instalação.
• **"A venda caiu no conjunto errado."** Mesmo assim a otimização funciona. Para saber a origem real, use UTMs + Analytics.
• **Janela de análise:** de 7 em 7 dias.
• **"Não aparece ROAS nem faturamento."** Confira se a coluna é "compras no site" ou "todas as compras".
• **Eventos de ecommerce no Analytics:** page_view, view_item_list, view_item, add_to_cart, begin_checkout, view_cart, remove_from_cart, add_payment_info, add_shipping_info, purchase. Sem UTM, o tráfego aparece como "not set" ou "unassigned".
• **"Evento não desduplicado em março."** Foi um bug da Meta de 2 a 3 dias.
• **Connect rate:** em algumas contas a Meta mostrava 20–30% e o Analytics mostrava ~70–75%. Como conferir: sessões vindas do Facebook no Analytics ÷ cliques na Meta (o Analytics não tem cliques). O connect rate baixo do Daniel vinha de um tema antigo e do app Avada SEO.
• **CPM x CTR (Grisi):** ele prefere CPM de R$7 com CTR de 0,9% a CPM de R$80 com CTR de 5%, porque o primeiro entrega umas 10 vezes mais impressões. CTR alto com CPM caro é "ilusório". A taxa de conversão se mede por sessões ou visualizações da página, não por impressões. Nichos disputados, como bolsas, têm CPM de R$60–80 ou mais; a loja dele de bolsas e calçados tinha CPM acima de R$60 e mesmo assim fez R$800 mil em 6 meses.
• **Preço do serviço do Jhonny:** ~R$1.500 para Meta + Google + Analytics, variando por plataforma. A validação é cruzar o Analytics com os gerenciadores, que devem bater uns 90–95%. O app Google & YouTube da Shopify já instala o Analytics. Ele dá 21 dias de acompanhamento e ofereceu 20% de desconto.

**6. Fechamento do Grisi**
• Não dá para economizar em traqueamento. Traqueamento ruim pode quebrar a loja, e ele precisa de manutenção depois de instalado.

**🇧🇷 Só Brasil**
• CartPanda: basta colocar o ID do pixel e o token da API.
• TikTok Shop: marketplace com pagamento e logística dentro do app. Segundo o Gustavo Alves, os dados serão separados do TikTok Ads, e o lançamento estava previsto para a metade do mês para anunciantes e maio para compradores (na data da aula). Exige estoque próprio no Brasil, então não aceita dropshipping.

**Checklist da aula (para a skill)**
1. Comece pela integração nativa da Shopify (app oficial da Meta e app Google & YouTube).
2. Uma única fonte de instalação por plataforma. Nada de app + GTM + ferramenta da Meta ao mesmo tempo.
3. UTMs em todos os anúncios, e use o Analytics para a origem real das vendas.
4. Quando der, migre para GTM Web + Server (Stape ou Google Cloud).
5. Analise de 7 em 7 dias e espere até 72h antes de concluir algo pelo gerenciador.
6. Cruze Analytics com gerenciador (meta: 90–95%) e confira o connect rate (sessões ÷ cliques).
7. Não confie em nota de correspondência alta como prova de que está certo.
