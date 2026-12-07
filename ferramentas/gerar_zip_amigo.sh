#!/usr/bin/env bash
# Gera o zip para compartilhar: tudo do repo MENOS dados pessoais do ECOM (pendências, contatos, e-mail institucional,
# telefone, links de afiliado). Uso (raiz do repo): bash ferramentas/gerar_zip_amigo.sh
set -e
RAIZ="$(pwd)"; TMP="$(mktemp -d)"; DEST="$TMP/VTURB-segundo-cerebro"; OUT="$RAIZ/_entregas/VTURB-segundo-cerebro.zip"
mkdir -p "$DEST" "$RAIZ/_entregas"
tar -C "$RAIZ" --exclude='./.git' --exclude='./.rag/chunks.jsonl' --exclude='__pycache__' --exclude='./.env' --exclude='./_entregas' \
  --exclude='.cache' --exclude='node_modules' --exclude='./04-MINERACAO/*/*.csv' --exclude='./.obsidian/workspace*' -cf - . | tar -C "$DEST" -xf -
python3 - "$DEST/03-ECOM/ecom.md" <<'PY'
import re, sys
p = sys.argv[1]; L = open(p, encoding='utf-8').read().split('\n'); out = []; pular = False
for l in L:
    if 'Contrato Johnatan' in l: pular = True
    if pular:
        if 'Instituto de Regulação, Inovação e Sustentabilidade]' in l: pular = False; out.append('[trecho pessoal removido para compartilhamento]')
        continue
    if re.search(r'\b\d{2} 9?\d{4}-\d{4}\b', l): continue                  # telefone
    l = re.sub(r'\?aff=[0-9a-f-]+', '', l)                                  # afiliado
    out.append(l)
open(p, 'w', encoding='utf-8').write('\n'.join(out))
PY
rm -f "$DEST/03-ECOM/ECOM.pdf"   # o PDF original tem as anotações pessoais; o texto limpo está em ecom.md
sed -i 's/aff=c2c9170a-e9a3-4593-a82a-326b48488192//' "$DEST/03-ECOM/ecom.md" "$DEST/03-ECOM/conferencia-completa.md" 2>/dev/null || true
if grep -rIl -E "Johnatan|Zigurate|Maiara|98263|Turqueto|aff=c2c9" "$DEST" --exclude-dir=acervo-nichos-backup --exclude=gerar_zip_amigo.sh >/dev/null; then echo "ERRO: dado pessoal restante:"; grep -rIl -E "Johnatan|Zigurate|Maiara|98263|Turqueto|aff=c2c9" "$DEST" --exclude-dir=acervo-nichos-backup --exclude=gerar_zip_amigo.sh; exit 1; fi
cat > "$DEST/LEIA-ME.md" <<'LM'
# Segundo cérebro VTURB / BaseX
1. Abra esta pasta como cofre no Obsidian (Open folder as vault).
2. Comece por `00-MANUAL/README.md` e `00-MANUAL/INVENTARIO-PARA-COMPARTILHAR.md`.
3. Para consulta rápida: `python3 ferramentas/construir_indice.py` e `python3 .rag/busca.py "pergunta"`.
Observação: contém material de terceiros (curso, acervo BaseX, vídeos VTURB). Use só para estudo pessoal.
LM
(cd "$TMP" && zip -qr "$OUT" VTURB-segundo-cerebro)
ls -lh "$OUT"; echo "ok"
