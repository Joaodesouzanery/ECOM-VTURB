# 30 · Plano de criativos com IA

Pipeline: **oferta → ângulos → roteiros → produção → teste → leitura por anúncio**. Só depois que o funil estiver ok (diagnóstico HellCat).

## 1. Insumos (antes de gerar qualquer coisa)
Oferta e preço efetivo ([[28-criacao-de-ofertas]]), guia de estilo (skill `guia-de-estilo`), **fotos reais das amostras** (mão com anéis, embalagem), vocabulário da tribo, 5 concorrentes minerados (skill `extrair-anuncios-concorrente`).

## 2. Ângulos para joia de nicho com pack
Tribo/identidade ("para corações sombrios") · oferta ("um anel nunca chega", 3 pelo preço de 1) · presente · autoexpressão/estilo (stack de anéis) · prova (clientes reais) · objeção (tamanho ajustável, 30 dias).

## 3. Formatos e ferramenta
| Formato | Como | Ferramenta |
|---|---|---|
| Arte tipográfica da oferta | fundo escuro, mecânica grande, preço | Claude (copy) + design |
| Mão com anéis | foto real das amostras; IA só para fundo/luz | fotos + Magnific (realce) |
| Carrossel por coleção | 1 coleção por carrossel | fotos + design |
| Vídeo curto UGC | creator real abrindo a caixa e montando o stack | Billo / Insense |
| Vídeo de atmosfera | cenas góticas (velas, renda, gato) sem mostrar produto inventado | Higgsfield |
| Voz/lip sync | narração em vários idiomas | ElevenLabs + sync.so (motor BaseX `voz-lipsync`) |

## 4. Roteiro: Hook / Body / CTA
10 ganchos por ângulo (Claude), corpo de 10–20 s, CTA com a oferta. Referências: guias de criativos da VTURB (`01-VTURB/guias/`), skills BaseX 43 e 108, os 50 formatos do Gustavo (`05-GUSTAVO/`).

## 5. Volume
Com taxa de acerto ~1/3 e vida útil ~20 dias (números de exemplo da Track Hunter, não verdade), manter 2–3 vencedores ativos pede ~6–9 criativos novos a cada 3 semanas; no teste inicial, 10–15 criativos em 3–5 ângulos.

## 6. Nome e leitura
`ADS###-OFERTA-ANGULO-FORMATO` (ex.: `ADS004-BUY1GET2-TRIBO-UGC`) para ler por anúncio no [[29-lucro-por-anuncio]].

## 7. Regras
Produto mostrado = produto real (render só se fiel); sem depoimento inventado; parceria paga declarada; rotular conteúdo de IA quando a plataforma exigir; "grátis" com preço efetivo. Preços das ferramentas: [verificar nos sites oficiais antes de assinar].

## Real × IA (decisão de 17/12)
Em aula do mentor: num nicho em que todos usam só IA/render, o criativo **real** (ensaio de fotos, pessoas de verdade, depoimento real) disputa o mesmo leilão com menos concorrência de gente real e **dá relevância à marca**. Regra da casa:
- **IA** para volume de teste, atmosfera e variações rápidas (clima gótico, fundos, vozes).
- **Real** para o que decide a compra: mão/pessoa usando o anel, unboxing, prova social. Meta: trazer peças físicas para produzir conteúdo próprio.
- Como conseguir conteúdo real barato: amostras do fornecedor + creators (Billo/Insense) + permuta: [[33-parcerias-de-conteudo]].
- Medir: CPA do criativo real × criativo de IA no painel [[31-painel-proprio-shopify-meta]].
