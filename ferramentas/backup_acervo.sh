#!/usr/bin/env bash
# Backup datado do Acervo de Nichos da BaseX (rodar no Mac, na raiz do repo; precisa de Node e internet).
# Uso: bash ferramentas/backup_acervo.sh
set -e
export NODE_USE_ENV_PROXY=1  # necessário onde há proxy (ex.: nuvem); inofensivo no Mac
export NODE_NO_WARNINGS=1
RAIZ="$(pwd)"
LER="$RAIZ/02-BASEX/sistema/SistemaBaseX/_engine/acervo-nichos/ler-acervo.mjs"
DATA="$(date +%Y-%m-%d)"
OUT="$RAIZ/02-BASEX/acervo-nichos-backup/$DATA"
mkdir -p "$OUT/lojas" "$OUT/dossies"
cd "$(dirname "$LER")"
node ler-acervo.mjs nichos --atualizar --json > "$OUT/nichos.json"
curl -sL https://basex-di3.pages.dev/nichos/ -o "$OUT/pagina-bruta.html" || true
node ler-acervo.mjs prompts --json > "$OUT/prompts.json" || true
for slug in $(python3 -c "import json;d=json.load(open('$OUT/nichos.json'));d=d.get('nichos',d) if isinstance(d,dict) else d;print(' '.join((x.get('slug') or x.get('id')) for x in d if isinstance(x,dict)))"); do
  echo "→ $slug"
  node ler-acervo.mjs lojas "$slug" --top 5000 --json > "$OUT/lojas/$slug.json" || true
  node ler-acervo.mjs dossies "$slug" --json > "$OUT/dossies/$slug.json" || true
done
node "$RAIZ/ferramentas/extrair_acervo.mjs" "$OUT/pagina-bruta.html" "$OUT/completo"  # DB (lojas), DBR (dossiês), ED, PROMPTS: copia COMPLETA
echo "Backup salvo em $OUT"
echo "Agora: git add -A && git commit -m 'Backup acervo $DATA' && git push"
