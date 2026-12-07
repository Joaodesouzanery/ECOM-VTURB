# Segundo cérebro VTURB / BaseX: o que temos (inventário)

Repositório privado (GitHub `Joaodesouzanery/ECOM-VTURB`), pensado para abrir como cofre no **Obsidian** e para consulta por **Claude**. Tudo em Markdown, com `[[links]]` que formam o grafo. Atualizado em 07/12/2026.

## Em uma frase
Um método completo de **dropshipping de marca para a Europa** (curso BaseX) + a base de conhecimento de **177 vídeos da VTURB** + um **manual da operação** que costura tudo em fases, custos, fórmulas, riscos, fluxogramas, skills e ferramentas.

## O que há, por pasta
| Pasta | Conteúdo | Tamanho |
|---|---|---|
| `00-MANUAL/` | Manual da operação 01–13: visão geral, repositório/Obsidian, fases e tarefas, custos e prazos (3 cenários), fórmulas e métricas, riscos e contradições, produtos/nicho, fornecedores, criativos/copy/vídeo, fluxograma mestre, skills, mineração, ferramentas; `guias/` por assunto; `lacunas/` (IVA/OSS, capital de giro, trocar de fornecedor, custo de creators, APIs da Meta); `fontes/`; `MAPA-DO-CONHECIMENTO`, `COBERTURA-GERAL` | ~67 mil palavras |
| `01-VTURB/` | **177 vídeos** do canal (2023–2026): transcrição + descrição + resumo cada; 15 páginas de tema (Nutra, VSL, Escala, Criativos, Copy, IA, Dropshipping…); 158 páginas de convidados; INDEX; glossário; `sinteses/` (criativos/hooks, copy, tráfego, escala, edição) | 177 vídeos |
| `02-BASEX/` | Curso BaseX: 17 PDFs/aulas, 3 playbooks (Suporte 71 p., Instagram Europa 47 p., Primeira Venda), Bid Cap, 5 temas Shopify prontos; **SistemaBaseX** (cofre Obsidian com ~340 notas, 45 skills, 26 motores/ferramentas, regras); **44 mapas mentais de Meta Ads** transcritos e analisados; **23 prints do minerador BaseX 360°** transcritos; **backup completo do Acervo de Nichos** (15 nichos, ~2,5 mil lojas, 701 dossiês, 06/12/2026) | — |
| `03-ECOM/` | Export do Notion ECOM (87 páginas, ~20 mil palavras) sem anotações pessoais; conferência página a página; imagens | — |
| `04-MARKETING/` | Marketing com IA: caso Anthropic (Growth Marketing com Claude) e playbook de anúncios com IA | — |
| `04-MINERACAO/` | Saídas do minerador próprio | — |
| `ferramentas/` | baixar transcrições, indexar, RAG (BM25), backup do acervo, minerador próprio (Shopify + Meta Ad Library), gerar zip | — |
| `.claude/skills/` | 11 skills nossas: consulta RAG, conhecimento BaseX/VTURB/Marketing, métricas Meta, compliance UE, suporte, pesquisa de produto, cotação de fornecedor… | 11 |

## O que o método ensina (resumo)
1. **Modelo:** anúncio → loja Shopify → fornecedor que despacha; vende-se marca/oferta em nichos "commodity" com preço um degrau abaixo das marcas.
2. **Preço:** custo ÷ (1 − 30% anúncio − 10% taxas − margem 25–30%) ≈ custo × 2,86–3,33; CPA ideal = 30% do ticket; caixa de teste = CPA × 12 + fixos.
3. **Pesquisa:** produto primeiro, nicho depois; gap de preço/demanda; teste dos 30 s; matriz Moscow; ~6 produtos com papéis.
4. **Operação:** cotação com ≥3 fornecedores (DDP), 14 dias de arrependimento na UE, suporte por e-mail (9 templates).
5. **Marketing:** Instagram com 24 posts, conta aquecida 10 dias, "campanhas gaveta", Hook–Desenvolvimento–CTA, 12 formatos × 4 ganchos.
6. **Escala:** só com funil 100% (conversão 1–2%, ATC 10–20%) e CPA abaixo do máximo; +20% 3×/semana; bid cap.
7. **Custo para começar:** ≈ R$ 2 mil (enxuto) a R$ 5,4–6,8 mil (recomendado) + reserva; 6–8 semanas até a primeira escala.

## Como usar
- **Obsidian:** abrir a pasta como cofre; grafo já colorido (`.obsidian/graph.json`); plugin *Obsidian Git* para sincronizar.
- **Claude:** abrir a pasta no Claude Code; skill `operacao-consulta` → `python3 ferramentas/construir_indice.py` e `python3 .rag/busca.py "pergunta"` (busca em ~23 mil trechos, devolve só os relevantes, com fonte).
- **Ferramentas:** `00-MANUAL/13-ferramentas.md` (comandos e requisitos).

## Avisos honestos
- Há **material de terceiros** (curso BaseX, acervo, vídeos da VTURB): uso pessoal/estudo; não republicar.
- O método descreve práticas que **não recomendamos** (seguidores/reviews falsos, urgência falsa, publicidade oculta) e riscos legais na UE: ver `00-MANUAL/06`.
- Preços de ferramentas e números de IVA/Shopify/Meta foram lidos de fontes oficiais em 06/12/2026 quando possível; o que não foi verificado está marcado `[não verificado]`. Confirmar com contador/advogado.
- Lacunas: `MIRO DESING.pdf` e `doc-instagram.html` pendentes; 4 vídeos sem legenda; vídeos de aula do curso só existem como slides/PDF.
