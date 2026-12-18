# Registro de decisões, testes e aprendizados

Uma linha por evento, mais recente em cima. Formato: data · tipo (decisão / teste / aprendizado / pendência) · o quê · por quê ou resultado · onde está o detalhe.

| Data | Tipo | O quê | Por quê / resultado | Detalhe |
|---|---|---|---|---|
| 18/12/2026 | Decisão | Trilha de criativos por etapa (biblioteca de anúncios → ofertas → criativos → marca → site → por que o nicho → Instagram), com piloto no Teste 1 (anel anti-stress). Limites: API da Biblioteca só UE/UK e sem mídia; Track Hunter só lê conta própria; Shopify sem escrita aqui | Pedido do dono do projeto para começar a testar e ver o que dá para automatizar | `00-MANUAL/34-trilha-criativos-por-etapa.md` |
| 18/12/2026 | Decisão | Trilha de criativos, molde de criativo e prompt 06 ficam no repositório geral (`00-MANUAL/34`, `35`, `ferramentas/`, skill `molde-de-criativo`), porque servem a qualquer loja; dados específicos (HellCAT, Teste 1) ficam em `Walter/` | Pedido do dono do projeto | `00-MANUAL/34-trilha-criativos-por-etapa.md` |
| 18/12/2026 | Aprendizado | 4 lojas de pack achadas para o Teste 1 (Norudia 3+3, Sockenschuhe.at, Laimer, Alessio 4+4) não vendem anel; padrões em comum: pack múltiplo de 3/4, garantia 30–60 dias, prova com número no topo. A chave `ads_read` está em graph.facebook.com, que esta sessão não alcança | Ficha das 4 e pendência do nicho do Teste 1 | `F1-concorrentes-e-paises/fichas-4-ofertas-teste1.md` |
| 18/12/2026 | Aprendizado | Oferta mudou em 17/12: 1 anel US$34,90; 3 por US$69,90; 5 por US$104,90 (antes 29,90/39,90/69,90). CPA máximo do pack de 3 sobe de ~R$125 para ~R$287 (hipótese de custos) | Mentores subiram o ticket no mesmo dia em que criaram o teste de países. Esperar 7 dias para ler | `00-contexto/historico-hellcat.md` |
| 18/12/2026 | Aprendizado | Meta Ads ligado (só leitura). 11–16/12: R$614 gastos, 2 compras, CPA ~R$307, ROAS ~1,38. 308 carrinhos → 17 checkouts (5,5%) | Gargalo é carrinho → checkout. Orçamento subiu para R$280/dia com nova campanha de teste de países | `F6-dados-e-otimizacao/meta-ads-leitura-2026-12-17.md` |
| 18/12/2026 | Decisão | Meta Ads: acesso do Claude é **só leitura** (permissão `ads_read`). Nunca mexer nas campanhas, que são dos mentores. Objetivo: estudo do Aure e dos sócios | Regra do Aure | `ferramentas/conectar-meta-ads-leitura.md` |
| 18/12/2026 | Aprendizado | Shopify conectada ao Claude (só leitura). 11–17/12: 1.751 visitas, 4 pedidos, US$232, ticket US$58, conversão 0,17% | Gargalo está na conversão, não no tráfego. Aviso diário passa a trazer os números de ontem; Meta Ads entra quando houver token `ads_read` | `ferramentas/monitor-site/README.md` |
| 18/12/2026 | Decisão | Monitor diário do site HellCAT (preço, fotos, textos, branding) com aviso curto às 7h47; Meta Ads entra quando houver acesso de leitura | Pedido do Aure. Achado na 1ª foto: anéis a US$34,90 (o registro antigo dizia US$29,90) e oferta "Up to 2 Rings Free" | `ferramentas/monitor-site/` |
| 18/12/2026 | Decisão | Papéis de aprovação: o Nery (dono) publica direto e aprova PR; o Aure e os demais sócios abrem PR | Ajusta `REGRAS.md` e `CLAUDE.md` | `REGRAS.md` |
| 18/12/2026 | Decisão | Criada a pasta `automacao/` (ideias, rotinas e 33 cartões de automação) e a matriz v3 do time de 3 | Base para o Nery aprovar o que entra em rotina | `automacao/README.md`, `00-contexto/matriz-time-de-3-completa.md` |
| 18/12/2026 | Decisão | O projeto é do Nery: o que ele aprova entra direto na `main`; PR vale só para os outros sócios | Corrige a leitura anterior de que o dono precisava de PR | `00-contexto/processos-e-papeis-detalhado.md` |
| 18/12/2026 | Aprendizado | Revisão das automações n8n: lógica de Odoo/PIM/COD/foto vira livro de pedidos, mapa de produtos, catálogo mestre, checagem de pedido; 2º lote (24) triado | 6 itens na Fase 1, 11 na Fase 2 | `ferramentas/automacoes-n8n-proposta.md` |
| 18/12/2026 | Pendência | Proposta de automações n8n (Fase 1: relatório diário, alertas, pedidos no canal) e divisão v2 do time de 3 | Aguardam aprovação do usuário | `ferramentas/automacoes-n8n-proposta.md`, `00-contexto/processos-e-papeis-detalhado.md` |
| 17/12/2026 | Pendência | Divisão de tarefas do time de 3 em papéis A (dados), B (criativos), C (loja e fornecedor) | Proposta, falta decidir quem assume cada papel | `00-contexto/divisao-de-tarefas-time-de-3.md` |
| 18/12/2026 | Aprendizado | Tabela das 30 lojas candidatas para novas lojas de drop global, com prós e contras; sócios eliminam juntos até 5 | Padrões: anel anti-estresse (5 lojas), joia de fé (4), 7 lojas fora de joias | `F1-concorrentes-e-paises/30-lojas-drop-global.md` |
| 17/12/2026 | Aprendizado | Grupo: ~10 criativos em teste, 2 vendas vieram de criativos com pouco gasto; estrutura 1-1-10 CBO; cortar quem gastou o suficiente; fornecedora deu desconto de US$4 (3 itens) e US$6 (5 itens) | Fase atual é validar criativo e país; desconto sobe o CPA máximo em ~R$23/R$34 (hipótese) | `F6-dados-e-otimizacao/grupo-grisi-2026-12-16.md` |
| 17/12/2026 | Pendência | Posição do projeto sobre avaliações copiadas e imagens de marcas: não recomendado (risco legal e de bloqueio) | Decidir com Aure e mentores | `F6-dados-e-otimizacao/grupo-grisi-2026-12-16.md` seção 4 |
| 17/12/2026 | Aprendizado | 3 primeiras vendas: sobra US$117,20; 2 do anúncio = empate (CPA ~R$271) | CPA ideal pack 3: R$57–69; pack 5: R$100–121 | `00-MANUAL/32-ponto-de-equilibrio.md` |
| 16/12/2026 | Decisão | Todo conhecimento do projeto vai para `Walter/` no repositório; mudanças sérias fora dela só por PR | Centralizar e proteger o conteúdo dos outros | `REGRAS.md` |
| 15/12/2026 | Aprendizado | Mapeados ~45 criadores de drop global; top 10 definido | Régua de preço de mentoria BR: R$497–648 (curso gravado) | `referencias/quem-seguir.md` |
| 11/12/2026 | Aprendizado | 11 de 24 lojas do Grisi passam nos filtros; 17+ usam "leve mais" com desconto automático | Padrão: preço 45–55 riscado ~70, prova social com número no topo | `F1-concorrentes-e-paises/mineracao-ofertas-grisi.md` |
| 11/12/2026 | Aprendizado | Métricas iniciais da HellCAT: 63 sessões, ATC 9,5%, 2 checkouts, 0 vendas, CPC ~US$0,20 | Inconsistência: Instagram fala "3 anéis por $39,90" e o site $29,90 | `06-MARCA/` (raio-x da HellCAT) |
| 10/12/2026 | Aprendizado | O imposto pesa mais que o frete. EUA: pedido de 3 anéis deixa ~US$2 | Ranking de margem: Japão > Austrália > Reino Unido > Canadá/UE > EUA | `F1-concorrentes-e-paises/frete-e-impostos-por-pais.md` |
| 10/12/2026 | Aprendizado | Concorrentes rodam EUA, UK, CA, AU, zona do euro; nenhum roda "mundo todo" | Recomendação: 5 países num conjunto; Japão como teste separado | `F1-concorrentes-e-paises/concorrentes-ad-library.md` |
| 10/12/2026 | Aprendizado | CPA de equilíbrio ~US$18,70 (sem imposto, custos hipotéticos); pedido de 5 anéis deixa US$32 x US$11 do de 3 | Alavanca de lucro é o ticket médio | `F0-fundamentos/aula-conta-do-negocio.md` |
| 10/12/2026 | Decisão | Plano em 8 fases (F0 a F7) | Aprender em ordem e virar playbook | `README.md` |
| 10/12/2026 | Decisão | Comprar até ~1 mil seguidores no Instagram, junto com conteúdo real | Prova social mínima para quem chega pelo anúncio | `F5-instagram/` |
| 10/12/2026 | Decisão | UGC "Worn by the pack" autorizado | Ângulo de criativo | `F3-criativos/` |
| 18/12/2026 | Decisão | Base "Referências" de lojas criada no Notion (página Dropshipping Global); 1ª: Maison Foufou | Guardar lojas que inspiram oferta, marca e loja | `referencias/lojas-referencia.md` |

## Testes planejados (ainda não rodaram)
| Teste | Hipótese | Métrica | Quando |
|---|---|---|---|
| Buy 2 Get 3 pré-selecionado na página de produto | Mais pedidos de 5 anéis sem cair a conversão. Passar de 35% para 50% de pedidos de 5 anéis leva a margem média de US$18,70 para ~US$21,80 | % de pedidos de 5 anéis e taxa de conversão | F4, quando houver vendas |
| Preço por região (ex.: €32,90 na Europa/UK) | Cobre o IVA sem derrubar a conversão | Conversão e margem por pedido nos dois preços | F2, depois de ter vendas |
| EUA só com pedido de 5 anéis | Nos EUA só o pedido de 5 anéis (~US$14 de margem) paga o anúncio | Margem por pedido EUA | Se os mentores mantiverem os EUA |
