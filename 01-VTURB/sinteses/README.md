---
tags: [sintese, vturb, indice]
---
# Sínteses de conteúdo dos vídeos da VTURB

Cada arquivo resume **o que os convidados dizem** (princípios, números e regras, exemplos, contradições) e **como isso se relaciona com o método BaseX** ([[09-criativos-copy-e-video]] e [[05-formulas-e-metricas]]). Não são listas de links: as páginas de tema em [[Criativos e creators|temas]] continuam sendo o índice de vídeos.

| Síntese | Tema(s) de origem | Foco |
|---|---|---|
| [[criativos-e-hooks]] | [[Criativos e creators]] (+ Copy, Tráfego, Escala) | Achar, montar, testar e multiplicar criativos e ganchos |
| [[copy]] | [[Copy]] (+ VSL e vídeo de vendas, Tráfego) | Pesquisa, mecanismo, lead, oferta, processos de VSL e anúncio |
| [[trafego-pago]] | [[Tráfego pago]] (+ 2 resumos de Escala) | Meta, YouTube/Google, TikTok, Native; estruturas e regras de corte |
| [[escala]] | [[Escala e faturamento]] (amostra) | Máquina de produção, equipe, economia unitária, Europa, dropshipping |
| [[edicao-e-producao-de-video]] | [[VSL e vídeo de vendas]] (+ edição DR e resumos de criativos) | Produção de anúncio e VSL, ferramentas, produtividade, player |

## Regras usadas
- **Só o que está nos resumos** (`*-resumo.md` de `01-VTURB/transcricoes/`). Onde o resumo avisa que a legenda está confusa ou o número é incerto, o texto repete a ressalva.
- Tudo que é leitura minha, comparação com o BaseX ou sugestão vem marcado como **(inferência)**.
- Números de faturamento e conversão são **autodeclarados** pelos convidados; não substituem teste próprio.
- A maioria dos convidados vende **Nutra e infoproduto** com VSL; o BaseX é dropshipping/e-commerce na Europa. Transferir é hipótese (o Manual 09 §9.9 item 7 diz o mesmo).
- Cada arquivo termina com uma **tabela de fontes** (convidado, data, link wikilink para o resumo e o que foi usado).

## Cobertura e limites
- Os resumos foram lidos por seções (tese, pontos-chave, números, frameworks); em alguns, o corte de caracteres deixou o fim das seções de fora. Não se afirma o que não foi lido.
- **Escala e faturamento** tem 159 vídeos; a síntese usa ~30 escolhidos por tratarem de escala da operação. Os demais (afiliados, lançamento, perpétuo, high ticket, e-mail, Pinterest etc.) **não** foram sintetizados aqui.
- Os blocos de curso BaseX listados nas páginas de tema (por exemplo "Bloco 09 - Aula 2 - Setup do Meta Ads") **não** foram lidos nesta etapa; as comparações usam só [[09-criativos-copy-e-video]] e [[05-formulas-e-metricas]].
- Para checar uma afirmação: abrir o resumo da tabela de fontes e, se precisar, buscar na transcrição com `python .rag/busca.py "termo" --pasta 01-VTURB -k 8` (rodar antes `python ferramentas/construir_indice.py` se `.rag/chunks.jsonl` não existir).
