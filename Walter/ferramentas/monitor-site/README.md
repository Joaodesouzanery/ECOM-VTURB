# Monitor diário do site HellCAT e do Meta Ads

Pedido do Aure (18/12/2026): todo dia de manhã, um aviso curto do que mudou no site e, quando houver acesso, um resumo do Meta Ads. Nada de relatório longo.

## Como funciona (site)
- Todo dia às **7h47 (horário de São Paulo)** uma tarefa agendada do Claude roda `monitor.py snapshot`.
- O script lê só páginas públicas de hellcatjewels.com: `products.json`, `collections.json`, página inicial, política de frete e de devolução.
- Guarda a "foto" do dia em `snapshots/AAAA-MM-DD.json` e compara com a foto anterior.
- O que ele pega: produto novo ou removido, nome, **preço**, preço riscado ("de"), estoque, **fotos** (novas, removidas, ordem), descrição, tags, coleções, título e descrição do Google, **tema e cores (branding)**, imagens e textos da página inicial (ofertas, faixas de aviso), textos das políticas.
- O que ele **não** pega: mudanças só no checkout, apps de upsell que carregam por JavaScript, e páginas fora da lista acima. Se precisar, adiciona aqui.

Rodar na mão: `python3 Walter/ferramentas/monitor-site/monitor.py snapshot`. Comparar dois dias: `python3 Walter/ferramentas/monitor-site/monitor.py diff snapshots/A.json snapshots/B.json`.

## Formato do aviso
> Walter, mudou no site: preço do Blood Crescent Ring de US$34,90 para US$39,90; 2 fotos novas no Hell Queen Ring.

Sem mudança: "Walter, nada mudou no site hoje."

## Meta Ads (leitura apenas)
As campanhas são dos mentores. **Só leitura, nunca alterar nada.** Para o resumo diário de métricas é preciso:
1. Os mentores darem ao Aure acesso de **Analista** (só ver desempenho) à conta de anúncios da HellCAT no Gerenciador de Negócios deles.
2. Ligar uma forma de leitura automática: um conector só de leitura no Claude ou um token `ads_read` guardado como segredo do ambiente (nunca no chat nem no GitHub). Passo a passo do token: `ferramentas/minerador/LEIA-ME.md`.
Enquanto isso não existir, o aviso diário traz só o site.

## Primeira foto (18/12/2026)
41 anéis, todos a **US$34,90** sem preço riscado; oferta na home "Up to 2 Rings Free"; 7 coleções (Mais vendidos 21, Dark Omens 11, Dark Romance 10, Creatures of the Night 10, Molten Metal 10, Unholy Relics 9, New Arrivals 41); tema "HellcAT - Oficial" (Maximeta). Política de frete: entrega 5–9 dias para EUA e Europa, impostos e taxas de importação por conta da loja.
