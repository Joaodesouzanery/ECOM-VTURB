# 35 · Molde de criativo a partir de print

Objetivo: pegar o print (ou vídeo) de um anúncio de referência, tirar **a estrutura** (não a arte) e refazer com a nossa marca, no Claude Design. Faz parte da etapa 3 da [trilha](34-trilha-criativos-por-etapa.md). Só estudo: nunca reutilizar imagem, texto, nome ou logo do concorrente.

## Entrada (por referência)
Pasta `06-MARCA/referencias/anuncios/<loja>/` (estudo privado) com: `print-01.png`…, vídeo ou captura de tela (se houver), link do anúncio na Biblioteca, data de início, países, e o `ID` do anúncio. Se o anúncio é de UE/UK, o `ad_snapshot_url` da API ajuda a reabrir o mesmo anúncio.

## Passo 1 · Ficha do molde (o Claude preenche lendo o print)
| Campo | O que registrar |
|---|---|
| Formato e proporção | 1:1, 4:5, 9:16, carrossel (nº de cards), vídeo (duração) |
| Gancho (3 s ou primeira linha) | texto exato do print e **tipo**: dor, número, pergunta, demonstração, prova, oferta |
| Hierarquia visual | 1º, 2º e 3º elemento que o olho lê (produto? oferta? selo? rosto?) |
| Oferta | mecânica, preço efetivo por peça, onde aparece (selo, faixa, título) |
| Prova | nota, nº de clientes, selo de garantia, "como visto em", depoimento |
| CTA | texto e posição |
| Imagem | tipo (produto em fundo limpo, uso real, antes/depois, UGC, arte tipográfica), enquadramento, luz |
| Cores e tipografia | só a **função** de cada cor (fundo, destaque, selo), não o HEX copiado |
| Copy | estrutura da frase (ex.: "[dor] + [prova] + [oferta]"), idioma, tom |
| Risco | alegação de saúde, urgência falsa, marca registrada, "grátis" sem preço efetivo |
| Por que funciona (hipótese) | 1 frase, marcada como hipótese |

## Passo 2 · Molde (a estrutura abstrata)
Reescrever a ficha com **variáveis**: `[PRODUTO]`, `[DOR]`, `[OFERTA]`, `[PREÇO POR PEÇA]`, `[PROVA REAL]`, `[CTA]`, `[SELO]`. Exemplo de molde (estrutura, não arte): 4:5, linha 1 = benefício em maiúsculas, produto à direita em fundo claro, selo da oferta no canto superior esquerdo, faixa inferior com prova e garantia.

## Passo 3 · Aplicar a identidade (Claude Design)
1. Carregar o guia de estilo da marca (skill `guia-de-estilo`; no Teste 1: Twirl & Co, rosé/creme/dourado, Fraunces + Inter).
2. Pedir 3 a 5 variações do molde em 1080×1350 e 1080×1920, com **fotos nossas** (amostra real; se for IA, fiel ao produto).
3. Copy própria nos idiomas dos países de teste, com preço efetivo da nossa oferta (conta no [cap. 32](32-ponto-de-equilibrio.md)).
4. Exportar em PNG, nomear `ADS###-OFERTA-ANGULO-FORMATO`, registrar no catálogo.

## Passo 4 · Revisão humana (checklist do cap. 34)
Produto real, preço efetivo correto, sem claim de saúde, sem urgência falsa, nada copiado, alinhado com os mentores antes de subir.

## Vídeo
Mesma ficha, com roteiro por segundos: 0–3 s gancho, 3–12 s demonstração ou prova, 12–20 s oferta e CTA. Quadros-chave do vídeo de referência (um a cada 2 s) viram os "prints". Geração do vídeo em Higgsfield/Billo/Insense, com voz em ElevenLabs.

## Limites
- Não há extração automática de mídia de anúncio pela API oficial; print e download são manuais ou pelo `ad_snapshot_url` (UE/UK).
- O Claude Design produz rascunho; acabamento fino e exportação final pedem revisão.
- Hipóteses sobre "por que funciona" só viram regra depois do nosso próprio dado (CPA e hook rate por anúncio).
