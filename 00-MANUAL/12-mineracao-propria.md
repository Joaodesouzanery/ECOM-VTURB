# 12. Mineração: o que existe, como usar hoje, backup e como fazer a nossa

Detalhe visual: [`../02-BASEX/repositorio-mineracao/analise.md`](../02-BASEX/repositorio-mineracao/analise.md) (23 prints transcritos).

## 12.1 Três peças que já estão nos arquivos
| Peça | O que é | Onde |
|---|---|---|
| Repositório de Mineração BaseX 360° | Site da BaseX com 15 nichos, ~2.532 lojas, 692 dossiês (levantamento de 10/11/2026), anúncios Meta/Google, apps detectados, prints ao vivo | `basex-di3.pages.dev/nichos` (dados **da BaseX**; nós só lemos) |
| Leitor local (skill 113, `/acervo-nichos`) | Node: baixa a página, extrai as constantes JS `DB`, `ED`, `DBR`, `PROMPTS`, guarda cópia 24 h; comandos `nichos`, `nicho`, `lojas`, `dossies`, `dossie`, `buscar`, `prompts`, `--json`, `--atualizar` | `02-BASEX/sistema/SistemaBaseX/_engine/acervo-nichos/` |
| Mineração de criativos/concorrentes | `_engine/minerar-criativos-fb` (Chrome local na Biblioteca da Meta; score = variações×0,5 + dias/90×30 + placements/5×20), skills 136 (minerar concorrentes), 137 (raio-X), 43 | `.../_engine/minerar-criativos-fb/`, `03. Skills/` |

## 12.2 Dá para usar do jeito que está?
**Sim, para consulta**: precisa de Node 18+, internet (no Mac; este container da nuvem **não alcança** o site: testado, `fetch failed`) e a pasta com permissão de escrita (`.cache/`). Riscos: (1) dependência total da BaseX — página pode mudar (o leitor falha com erro claro e o conserto é ajustar o nome da constante), sair do ar ou restringir acesso; (2) dados são de terceiros; (3) dossiê nomeia lojas: só estudo.

## 12.3 Backup (feito por nós)
- `bash ferramentas/backup_acervo.sh` (no Mac, raiz do repo) grava em `02-BASEX/acervo-nichos-backup/AAAA-MM-DD/`: `nichos.json`, `lojas/<nicho>.json`, `dossies/<nicho>.json`, `prompts.json` e `pagina-bruta.html`. Depois `git add -A && git commit && git push`. Repetir todo mês (o acervo é atualizado com frequência).
- O HTML bruto é o seguro máximo: contém todos os dados embutidos, mesmo se o site cair.
- Comparar snapshots (lojas novas, anúncios que subiram) = tendência que o site não mostra.

## 12.4 Como fazer o nosso (otimizado para o nosso caso)
Fluxo copiado do BaseX e melhorado:
1. **Entrada:** nicho/palavra-chave nativa (EN/FR/DE/ES) + países-alvo da operação (UE/UK).
2. **Coleta:** Meta Ad Library (API oficial `ads_archive` com token, ou Chrome local como o `minerar-criativos-fb`; ritmo baixo para não ser bloqueado) + Google Ads Transparency (conferência manual) + detecção de Shopify (`/products.json`, tema) e apps (scripts no HTML).
3. **Métricas por loja:** nº de anúncios ativos, dias no ar de cada criativo, formato (vídeo/estática/catálogo), oferta e motivo, produto mais vendido (`/products.json`), preço mediano, % com preço riscado, apps, drop × marca própria — as **5 perguntas**.
4. **Filtros do curso:** 50–200 anúncios (loja), preço mediano €49–79, loja de coleção ≥20 produtos, oferta com contexto; máx. 10 lojas → 3 vão ao raio-X.
5. **Melhorias nossas:** (a) histórico diário/semanal para tendência real (dias no ar, entrada/saída de criativos); (b) coluna de **margem estimada** (equação 30/10/30–35/25–30 do manual) e do multiplicador 2,86–3,33; (c) **matriz Moscow** automática; (d) sinalizar urgência falsa/risco de claim como alerta; (e) ligar cada loja ao raio-X e ao briefing de criativo; (f) saída em Markdown no repo → entra no RAG.
6. **Cuidados:** respeitar termos de uso da Meta/Google; sem scraping agressivo; não copiar marca/textos/fotos (risco *lookalike* na Europa); lembrar que muito anúncio ≠ lucro.
Status: **especificação** (este arquivo); protótipo só depois de validar com 1 nicho real.

## 12.5 Onde os vídeos da VTURB ajudam
Como minerar e ler criativos/ofertas, quantos dias no ar indicam vencedor, ângulos e formatos: `01-VTURB/temas/Criativos e creators.md`, `Copy.md`, `Tráfego pago.md`, `Escala e faturamento.md`, `Inteligência artificial.md`, `Dropshipping e e-commerce.md`. Leitura de números dos vídeos × BaseX: ver `09` (dias no ar 5–15 candidato, 90 prova — inferência marcada).


## Mineração de ofertas (atualização)
`meta_adlib.py --termos-oferta` busca termos de oferta multilíngues, agrupa por loja e filtra a faixa de anúncios. Contexto e fluxo: [[21-contexto-para-mineracao-com-ia]]. Testado só com fixture.
