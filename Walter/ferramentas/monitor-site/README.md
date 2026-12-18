# Monitor diário do site HellCAT e do Meta Ads

Pedido do Aure (18/12/2026): todo dia de manhã, um aviso curto do que mudou no site e, quando houver acesso, um resumo do Meta Ads. Nada de relatório longo.

## Como funciona (site)
- Todo dia às **7h47 (horário de São Paulo)** uma tarefa agendada do Claude roda `monitor.py snapshot`.
- O script lê só páginas públicas de hellcatjewels.com: `products.json`, `collections.json`, página inicial, política de frete e de devolução.
- Guarda a "foto" do dia em `snapshots/AAAA-MM-DD.json` e compara com a foto anterior.
- O que ele pega: produto novo ou removido, nome, **preço**, preço riscado ("de"), estoque, **fotos** (novas, removidas, ordem), descrição, tags, coleções, título e descrição do Google, **tema e cores (branding)**, imagens e textos da página inicial (ofertas, faixas de aviso), textos das políticas.
- **Oferta de verdade no carrinho** (desde 18/12): põe 1, 3 e 5 anéis num carrinho de teste e anota o total e o nome do desconto. Foi assim que vimos a troca de 17/12 (3 anéis de US$39,90 para US$69,90).
- O que ele **não** pega: mudanças só no checkout, apps de upsell que carregam por JavaScript, e páginas fora da lista acima. Se precisar, adiciona aqui.

Rodar na mão: `python3 Walter/ferramentas/monitor-site/monitor.py snapshot`. Comparar dois dias: `python3 Walter/ferramentas/monitor-site/monitor.py diff snapshots/A.json snapshots/B.json`.

## Lembrete no fim do aviso
O aviso termina com "Lembrete: perguntas para mandar aos mentores", puxado da seção **Pendentes para mandar** de [`00-contexto/perguntas-para-os-mentores.md`](../../00-contexto/perguntas-para-os-mentores.md). Toda dúvida nova que surgir nas conversas entra lá.

## Formato do aviso
> Walter, mudou no site: preço do Blood Crescent Ring de US$34,90 para US$39,90; 2 fotos novas no Hell Queen Ring.

Sem mudança: "Walter, nada mudou no site hoje."

## Shopify (conectada em 18/12/2026, só leitura)
- Conector oficial da Shopify no Claude, ligado pelo Aure (Configurações > Plugins > Shopify). Loja "Hell Cat Jewels", moeda USD, fuso de São Paulo, plano Basic.
- O aviso diário traz: pedidos, faturamento, ticket médio, visitas e conversão de **ontem**. Uso só consultas de leitura (ShopifyQL), nunca altero a loja.
- Se o conector pedir login de novo: Configurações > Plugins > Shopify > três pontinhos > desconectar e conectar, ou pedir os pedidos da loja numa conversa normal do Claude, que abre o botão de login.
- **Lucro ainda não entra**: os custos por pedido (produto, frete, imposto) estão com os mentores. Quando chegarem, o aviso passa a mostrar margem e CPA de verdade.

## Meta Ads (leitura apenas)
**Ligado em 18/12/2026.** Chave `ads_read` guardada como segredo do ambiente (vence ~16/02/2027; renovar antes). Moeda da conta: R$.
Passo a passo completo, tela por tela: [`../conectar-meta-ads-leitura.md`](../conectar-meta-ads-leitura.md).
As campanhas são dos mentores. **Só leitura, nunca alterar nada.** O Aure já tem acesso ao Gerenciador. Falta a chave de leitura (uns 10 minutos):
1. developers.facebook.com > Meus apps > criar app do tipo "Empresa".
2. Explorador da API do Graph > escolher o app > marcar só `ads_read` > Gerar token.
3. Ferramenta de depuração de token > "Estender token de acesso" (dura 60 dias; renovar a cada 60 dias).
4. Guardar no Claude: Configurações do projeto > Ambiente na nuvem > engrenagem > Network secrets. Host `graph.facebook.com`, cabeçalho `Authorization`, valor `Bearer <token>`.
5. ID da conta de anúncios: **act_1056633547374279** (conta "Hellcat", portfólio empresarial "Max E-comm 00"). Recebido em 18/12. Campanha ativa vista no print: `[CBO Teste] [Ads 01][Estáticos] [WW]`.

**Nunca colar o token no chat nem no GitHub.** O site `graph.facebook.com` já foi liberado na rede do ambiente (18/12). Passo a passo alternativo (usuário do sistema): `ferramentas/minerador/LEIA-ME.md`.

## Primeira foto (18/12/2026)
41 anéis, todos a **US$34,90** sem preço riscado; oferta na home "Up to 2 Rings Free"; 7 coleções (Mais vendidos 21, Dark Omens 11, Dark Romance 10, Creatures of the Night 10, Molten Metal 10, Unholy Relics 9, New Arrivals 41); tema "HellcAT - Oficial" (Maximeta). Política de frete: entrega 5–9 dias para EUA e Europa, impostos e taxas de importação por conta da loja.

## Primeira leitura da Shopify (11 a 17/12/2026)
| Dia | Visitas | Pedidos | Faturamento |
|---|---|---|---|
| 11/12 | 217 | 0 | US$0 |
| 12/12 | 403 | 1 | US$75,31 |
| 13/12 | 309 | 1 | US$43,10 |
| 14/12 | 47 | 0 | US$0 |
| 15/12 | 236 | 0 | US$0 |
| 16/12 | 257 | 1 | US$71,85 |
| 17/12 | 282 | 1 | US$41,98 |
| **Total** | **1.751** | **4** | **US$232,24** |

Ticket médio US$58,06. **Conversão 0,17%** (1 venda a cada ~580 visitas). Referência de mercado para drop: 1% a 2% (**hipótese** de referência, não medida aqui). Leitura: tráfego está chegando; o gargalo está entre a visita e a compra (oferta, página de produto ou checkout). Próximo passo: olhar o funil (adicionar ao carrinho, iniciar checkout) por dia.
