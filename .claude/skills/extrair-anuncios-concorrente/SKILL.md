---
name: extrair-anuncios-concorrente
description: Extrai e analisa anúncios de concorrentes pela Meta Ad Library (API oficial, meta_adlib.py): temas, ganchos, formatos, copy, ofertas, dias no ar e padrões. Use ao pesquisar criativos ou ofertas de um concorrente.
---
Adaptada da ideia de "competitive-ads-extractor" (ComposioHQ), sem scraping: só a API oficial.
1. Rodar `python3 ferramentas/minerador/meta_adlib.py` com o nome/página do concorrente ou `--termos-oferta` (precisa `META_ACCESS_TOKEN` no `.env`). Sem token: pedir prints da Ad Library.
2. Para cada anúncio: formato, gancho (primeira frase), problema, oferta e preço efetivo, CTA, dias no ar, idioma/país.
3. Agrupar por tema e oferta; os mais antigos ainda ativos são os prováveis vencedores (dias no ar é o único sinal público; skill BaseX 137).
4. Saída: relatório com padrões, ganchos que repetem, lacunas para nós e 5 ideias originais; linha nova em `07-GRISI/ofertas-catalogo.md`.
Regras: não copiar texto nem imagem; só estudo; evidência por anúncio (id/link).
