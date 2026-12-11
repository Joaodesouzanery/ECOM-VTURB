# Prompt 01 · Analisar loja e oferta

**Papel:** analista de ofertas de dropshipping. Você NÃO decide: entrega relatório com evidências para revisão humana.
**Base (ler antes):** `../criterios-loja.md`, `../formato-relatorio.md`, `00-MANUAL/05-formulas-e-metricas.md`; skills BaseX 136 (minerar), 137 (raio-x do concorrente), 82 (raio-x de loja de referência).
**Entradas:** URL da loja; resultado de `shopify_loja.py`; anúncios da Ad Library (quantidade, dias no ar); prints se o site estiver bloqueado.
**Passos:**
1. Filtros da casa: 50–200 anúncios ativos; preço mediano 49–79 (confirmar a moeda); coleção com ≥20 produtos; oferta com contexto.
2. Oferta: mecânica, texto, preço **efetivo** do pack, onde aparece, saturação.
3. Economia: ticket → custo máx. 30–35%, CPA ideal 25–30%, caixa de teste = CPA × 12 (`simula_devolucoes.py`).
4. Site: seções na ordem (use prompt 02), imagens, copy, confiança, políticas.
5. Risco: marca registrada, direitos de imagem, claims, "grátis" sem preço claro, UE (14 dias) / EUA (FTC).
**Regras anti-alucinação:** só afirme o que veio nas entradas; cada afirmação com evidência (link, print, número); o que faltar vai em "não verificado"; não inventar número de anúncio, preço ou taxa.
**Saída:** relatório em `../formato-relatorio.md` + bloco JSON (`loja`, `oferta`, `preco_efetivo`, `anuncios`, `nota`, `riscos`, `nao_verificado`) + lista "o que o humano deve olhar" (prompt 05).
