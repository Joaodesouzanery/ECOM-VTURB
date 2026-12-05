---
name: operacao-consulta
description: Responde QUALQUER dúvida da operação de dropshipping/e-commerce (nicho, produto, fornecedor, preço, criativos, hooks, copy, edição, Meta Ads, métricas, escala, suporte, custos, riscos) lendo o mínimo possível do repositório. Use primeiro, antes das outras skills de conhecimento.
---
Objetivo: resposta correta, com fonte, gastando poucos tokens (modo RAG).

1. Se `.rag/chunks.jsonl` não existe: `python ferramentas/construir_indice.py` (leva segundos).
2. Busque: `python .rag/busca.py "<pergunta com termos-chave>" -k 6` (filtre com `--pasta 00-MANUAL`, `--pasta 02-BASEX`, `--pasta 01-VTURB`, `--pasta 03-ECOM`). Rode 2–3 buscas com termos diferentes se preciso.
3. Se faltar contexto, abra só o arquivo citado (consulte `00-MANUAL/MAPA-DO-CONHECIMENTO.md` para saber qual).
4. Prioridade de fontes: `00-MANUAL/` (consolidado) > `02-BASEX/` (curso/sistema) > `03-ECOM/` > `01-VTURB/` (vídeos) > `04-MARKETING/`. Transcrições brutas só com Grep.
5. Responda citando o arquivo de cada afirmação. Separe: (a) o que as fontes dizem, (b) contradições (veja `00-MANUAL/06`), (c) o que NÃO está coberto — diga isso; nunca invente número, preço ou lei.
6. Não recomende práticas enganosas (seguidor/review falso, urgência falsa, publicidade oculta); aponte a alternativa segura.
