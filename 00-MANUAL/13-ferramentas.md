# 13. Ferramentas (motores) do repositório e como rodar

## 13.1 Nossas (`ferramentas/`, Python/Node, na raiz do repo)
| Arquivo | Para quê | Comando |
|---|---|---|
| `baixar.py` | transcrições + descrições dos vídeos da VTURB (yt-dlp) | `python ferramentas/baixar.py --descricoes --cookies-from-browser chrome` |
| `indexar.py` | INDEX, temas, convidados, conhecimento por ano | `python ferramentas/indexar.py` |
| `construir_indice.py` + `.rag/busca.py` | RAG local (BM25) | `python ferramentas/construir_indice.py` → `python .rag/busca.py "pergunta" -k 6` |
| `backup_acervo.sh` + `extrair_acervo.mjs` | snapshot completo do Acervo BaseX (JSON + HTML) | `bash ferramentas/backup_acervo.sh` (Node 22; em nuvem usa `NODE_USE_ENV_PROXY=1`, já no script) |

## 13.2 Motores da BaseX (`02-BASEX/sistema/SistemaBaseX/_engine/`, Node; cada um com README)
| Motor | O que faz | Skill |
|---|---|---|
| acervo-nichos | lê o Repositório de Nichos (nichos, lojas, dossiês) | 113 |
| concorrente | minerar concorrentes, raio-X, apresentação da nova marca | 136, 137, 138 |
| minerar-criativos-fb | lê a Biblioteca de Anúncios da Meta (criativos do concorrente) | 43 |
| briefing-criativos | prepara criativos minerados para briefing | briefing-criativos |
| analisar-operacao | placar/score da operação a partir de planilha | 75 |
| criar-tema-clonado, refatorar-section, theme-sections | tema Shopify (clonar, seções editáveis) | 110, 19 |
| shopify-worldwide-setup | mercados, frete, moeda (sem volta; usar `--dry-run`) | 04 |
| qa-loja, qa-funcional-compra | conferências e smoke-test de compra (10 países × 7 checks) | 71 |
| otimizar-produtos-merchant | catálogo para Google Merchant | 47 |
| marca-vetorial, baixar-assets-visuais-site | logo/monograma/favicon; baixar assets de site | 115, 49 |
| voz-lipsync | ElevenLabs + sync.so + legenda (chaves do próprio usuário; Node 22 + ffmpeg) | 141 |
| setup-avaliacao-manual | avaliações manuais | 58 |
Regras do ambiente: `02-BASEX/sistema/SistemaBaseX/.claude/rules/` (tema seguro, idioma, mercados, acesso à loja: nunca guardar token em arquivo).

## 13.3 Observações
- **Rede em nuvem:** o Node 22 só usa o proxy se `NODE_USE_ENV_PROXY=1`. Sem isso, `fetch failed` mesmo com a rede liberada.
- **Segredos:** nunca em arquivo versionado (`.env` local, gitignored). Shopify CLI guarda o acesso na máquina.
- **Minerador próprio:** ver [12](12-mineracao-propria.md) e `ferramentas/minerador/`.
- Ferramentas usadas na criação: [[24-ferramentas-usadas-na-criacao]]
