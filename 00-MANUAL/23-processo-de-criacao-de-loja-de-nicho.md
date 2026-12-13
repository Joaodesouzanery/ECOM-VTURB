# 23 · Processo de criação de loja de nicho (sequência única)

Junta tudo o que analisamos (BaseX, ECOM, Grisi, HellCat, marca, minerador, métricas) em uma sequência. Cada etapa: entrada → ferramenta/prompt → saída → gate humano. Não duplica: aponta para o arquivo-fonte. Revisão humana em toda etapa: `ferramentas/minerador/contexto/prompts/05-revisao-humana-checklist.md`.

| # | Etapa | Entrada | Ferramenta / prompt | Saída | Gate (humano) | Fonte |
|---|---|---|---|---|---|---|
| 0 | Premissas e mercado | meta, país, moeda, caixa | manual 03/04, equação do ticket | decisão de mercado (EUA/US$ ou UE) | você + contador (empresa, impostos) | [[03-fases-e-tarefas]], [[17-organograma-e-roteiro-mestre]] |
| 1 | Minerar OFERTAS | termos de oferta multilíngues | `meta_adlib.py --termos-oferta --min-ads 50 --max-ads 200` (precisa token) | lojas candidatas | anúncios reais na Ad Library | [[12-mineracao-propria]], [[19-oferta-validada]] |
| 2 | Raio-x da loja e da oferta | URL/prints | `shopify_loja.py`; prompts 01 e 04; skills BaseX 136/137/82 | relatório + linha no catálogo | preço efetivo no carrinho | `07-GRISI/ofertas-catalogo.md` |
| 3 | Decodificar o padrão do site (ver [[25-secoes-essenciais]]) | home, produto, carrinho | prompt 02 | ficha (seções, copy, imagens, oferta) | o que não foi visto está marcado | `06-MARCA/referencias/hellcatjewels/site-anatomia.md` |
| 4 | Viabilidade da oferta | ticket, custo, devolução | `simula_devolucoes.py`; equação 30/10/30–35/25–30; caixa = CPA × 12 | custo máx. do pack, CPA, caixa | cotação real do fornecedor | [[05-formulas-e-metricas]], [[18-devolucoes-e-reembolsos]], [[20-como-criar-marca-de-nicho-estilo-hellcat]] |
| 5 | Tribo, marca e nome | brief | `15-marca-forte`, projeto em `06-MARCA/projetos/` | 3 finalistas, identidade | domínio, marca (USPTO/EUIPO), Instagram, à mão | [[15-marca-forte]] |
| 6 | Adaptar o molde | ficha + brief | prompt 03; skill `padrao-de-loja` | copy, imagens, peças, coleções | nada copiado de terceiros | [[22-padrao-de-loja-de-nicho]] |
| 7 | Fornecedor, amostra, conformidade | peças | skill `cotacao-fornecedor` | amostra aprovada, custo | material (níquel/chumbo), prazo | [[07-produtos]] |
| 8 | Loja e páginas | molde + produtos | tema BaseX, skills 110/19, QA 71 | loja com oferta aplicada no carrinho | compra de teste ponta a ponta | [[13-ferramentas]] |
| 9 | Criativos e Instagram | marca + oferta | skills 108/43, guias VTURB, Magnific | grade, artes, anúncios | imagens fiéis ao produto | `01-VTURB/guias`, [[16-funis]] |
| 10 | Compliance | tudo público | skill `compliance-ue`; FTC/UE para "grátis" | ajustes | você/contador | [[06-riscos-e-contradicoes]] |
| 11 | Teste e métricas | campanha | `meta_insights.py` (token), skill `analista-metricas-meta` | decisão cortar/manter/escalar | amostra suficiente (≥ CPA × 12) | [[05-formulas-e-metricas]], `metricas-2026-12-11.md` |
| 12 | Escala e suporte | vencedor | [[14-plano-30-dias]], [[16-funis]], skill `suporte-cliente` | escala, CRM, devoluções | gates do manual 10 | [[10-fluxograma-geral]] |

Regras fixas: sempre olhar a oferta; "grátis" com preço efetivo claro; só estudar lojas de terceiros; relatório da IA nunca decide sozinho; afirmações sem evidência vão em "não verificado".
