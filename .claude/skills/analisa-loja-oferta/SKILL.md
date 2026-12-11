---
name: analisa-loja-oferta
description: Analisa uma loja/oferta candidata (dropshipping) com o pacote de contexto do repositório e gera relatório padronizado para revisão humana. Use ao minerar ofertas, avaliar lojas da lista do Grisi ou decidir entrar num nicho.
---
1. Leia `ferramentas/minerador/contexto/criterios-loja.md` e `formato-relatorio.md`.
2. Rode `python3 ferramentas/minerador/shopify_loja.py` na loja (ou use os dados fornecidos) e, se houver token, `meta_adlib.py`.
3. Escreva o relatório no formato padrão, com evidência e link por afirmação; marque o que é inferência.
4. Termine com "o que um humano deve olhar".
Skills BaseX de apoio: 136, 137, 82 (`02-BASEX/sistema/SistemaBaseX/03. Skills/`).

## Prompts
Use `ferramentas/minerador/contexto/prompts/01–05` e o molde `00-MANUAL/22-padrao-de-loja-de-nicho.md`.
