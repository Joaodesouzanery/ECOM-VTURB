# Fase 1: ler, alertar e registrar (só leitura)

Começa assim que o Nery aprovar. Custo baixo, sem mexer em campanha nem falar com cliente. Dados: planilha "Operação HellCAT" ([README](README.md)). Scripts já existentes: `ferramentas/minerador/lucro_por_anuncio.py`, `meta_insights.py`, `shopify_loja.py`, `meta_adlib.py`, `ferramentas/ponto_equilibrio.py`.

---
## N1 · Relatório diário (Meta + Shopify)
- **Etapas:** 10 (testes), 11 (escala), 13 (rotina) · **Dono:** A · **Origem:** padrão agenda + Sheets + Slack (templates r, w) e "agente das 6h" (`04-MARKETING/casos`).
- **O que é:** todo dia cedo, um relatório pronto com gasto, CPA, funil e lucro por anúncio, separando venda do anúncio de venda orgânica.
- **Como será feito:** (1) agenda diária; (2) busca os insights por anúncio na Meta (token `ads_read`, só leitura) de ontem e dos últimos 3 e 7 dias; (3) busca os pedidos da Shopify do período; (4) casa pedido e anúncio pelo `utm_content`; (5) calcula lucro, hook, CTR, frequência, fadiga e CPA contra o CPA máximo do país (script `lucro_por_anuncio.py` e `ponto_equilibrio.py`); (6) grava nas abas `Acompanhamento` e `Anuncios`; (7) posta o resumo no canal (melhor e pior criativo, decisão sugerida).
- **Como ajuda:** A deixa de montar o número; o diário de 15 min já começa com a pauta. Mostra a taxa de acerto dos criativos e quando um vencedor cansa.
- **Cuidados:** só leitura; dados recentes da Meta podem ser ajustados nos dias seguintes **[verificar]**; sem UTM o pedido não casa com o anúncio (ver `00-MANUAL/31`).
- **Pronto quando:** o relatório bate com o Gerenciador e a Shopify em 3 dias seguidos de conferência manual.

## N2 · Alertas de regra
- **Etapas:** 9, 10, 11 · **Dono:** A · **Origem:** alertas de atraso e erro (templates p, t).
- **O que é:** aviso no canal quando uma regra da aba `Regras` dispara. Não age, só avisa.
- **Como será feito:** roda depois do N1 e a cada poucas horas. Regras iniciais: criativo que gastou o limite sem venda; CPA acima do máximo do país ou do pack; CTR caindo com frequência subindo (3 dias); gasto concentrado em um anúncio; anúncio reprovado ou conta com restrição/limite de cobrança (estado do anúncio pela API da Meta **[verificar campo]**); pixel sem eventos nas últimas 24 h. A mensagem traz o anúncio, o número e a ação sugerida (ex.: "cortar, gastou X sem venda").
- **Como ajuda:** evita descobrir tarde que a conta travou ou que a verba está num criativo ruim; apoia as regras do cap. 26.
- **Cuidados:** limites iniciais são hipótese (ex.: gasto de teste ≈ 1,5–2× o CPA ideal); decidir com 3–7 dias somados, exceto corte de gasto sem sinal. Nunca desliga campanha.
- **Pronto quando:** 1 semana sem alerta falso e sem alerta perdido (conferência manual).

## N3 · Pedido novo no canal (e alerta de valor alto)
- **Etapas:** 10, 12 · **Dono:** C · **Origem:** templates h (bot de pedidos), d, T (VIP).
- **O que é:** cada pedido aparece no canal com país, itens, valor, anúncio de origem e "orgânico/anúncio".
- **Como será feito:** gatilho `orders/create` da Shopify; normaliza campos; busca o anúncio de origem pelo UTM; posta no canal. Se o valor passa do limite (aba `Regras`), marca como alto valor e destaca. Opcional: comando `/pedidos` lista os abertos.
- **Como ajuda:** o time vê a venda na hora (motivação e controle) e separa venda do anúncio da orgânica, o que muda o CPA real (caso das 3 vendas, ver `00-MANUAL/32`).
- **Cuidados:** dados de cliente só no canal privado; minimizar (país, itens, valor) em vez de endereço completo.
- **Pronto quando:** todo pedido de teste aparece no canal em menos de 1 min.

## N4 · Livro de pedidos + mapa de produtos
- **Etapas:** 3, 4, 12 · **Dono:** C · **Origem:** lógica das integrações Shopify ↔ Odoo (l, m, n, U) trocando o ERP por planilha; templates p, t.
- **O que é:** a "memória" da operação: uma linha por pedido com custo real e margem, e uma tabela que liga SKU da loja ao SKU da Ella e ao ID no DSers.
- **Como será feito:** `orders/create`, `orders/updated` e `fulfillments` gravam/atualizam a aba `Pedidos` (chave = id do pedido, sem duplicar). Colunas: país, SKUs, total, taxa estimada (6% + US$0,30, ajustar com a real), custo (do mapa), margem do pedido, anúncio de origem, nº no fornecedor, rastreio, status, prazo prometido. Nº no fornecedor e rastreio: manual no começo; depois, via integração da fornecedora **[verificar o que a Ella/DSers entregam]**. O `mapa de produtos` é a aba `Produtos`.
- **Como ajuda:** dá o lucro real por pedido e por anúncio (N1), a base do WISMO (N6), do reembolso (N7), do fiscal (N12) e do break-even (cap. 32). Resolve "quanto custa cada pack" sem achismo.
- **Cuidados:** planilha com dados de cliente: acesso restrito; não vai para o repositório.
- **Pronto quando:** os 3 primeiros pedidos reais aparecem corretos (custo e margem batem com a conta à mão do cap. 32).

## N5 · Alerta de erro e batimento
- **Etapas:** 0, 13 · **Dono:** A · **Origem:** templates q, t (workflow de erro).
- **O que é:** se qualquer automação falha, ou se o relatório não saiu até a hora combinada, o canal avisa.
- **Como será feito:** workflow de erro global do n8n posta no canal com o fluxo, o passo e o link da execução; um segundo fluxo confere se N1 rodou até 08:00 e avisa se não.
- **Como ajuda:** evita decidir com número velho sem saber.
- **Pronto quando:** um erro provocado de propósito gera aviso.

## N13 · Monitor de ofertas de concorrentes
- **Etapas:** 1, 3 · **Dono:** B (apoio A) · **Origem:** adaptação do template g (raspagem) para **dados públicos permitidos**, mais a regra do projeto "sempre olhar as ofertas".
- **O que é:** toda semana, um retrato das lojas de referência: oferta, preço, nº de produtos e anúncios novos.
- **Como será feito:** agenda semanal; para cada loja da lista (aba `Ofertas`): `shopify_loja.py` (lê `/products.json`: preço mediano, nº de produtos, coleções) e `meta_adlib.py` (API oficial da Ad Library: anúncios ativos, dias no ar, textos com termos de oferta multilíngues); compara com a semana anterior; grava snapshot; destaca "nova oferta", "novo anúncio com 30+ dias". Resumo no canal.
- **Como ajuda:** alimenta o catálogo de ofertas (`07-GRISI/ofertas-catalogo.md`), o filtro 50–200 anúncios e a escolha de oferta/preço (etapas 1 e 3).
- **Cuidados:** só dados públicos e API oficial; conferir termos de uso de cada site **[verificar]**; é estudo, nunca cópia de nome, texto, imagem ou logo. Precisa de rede liberada e do token da Ad Library.
- **Pronto quando:** rodou 2 semanas e o comparativo semana a semana está correto em 3 lojas.
