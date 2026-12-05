#!/usr/bin/env python3
"""Gera .rag/chunks.jsonl: trechos (~350 palavras) de todos os .md do repo, para busca barata em tokens.
Uso (na raiz): python ferramentas/construir_indice.py"""
import json, os, re, sys, unicodedata
RAIZ = os.getcwd()
IGNORAR = {'.git', '.rag', 'node_modules', '__pycache__', 'imagens', '.obsidian'}
MAXP, SOBRE = 350, 40

def norm(s): return unicodedata.normalize('NFC', s)

def blocos(texto):
    """divide por títulos; cada bloco -> (titulo, texto)"""
    atual, tit, out = [], '', []
    for l in texto.split('\n'):
        if re.match(r'^#{1,4} ', l):
            if atual: out.append((tit, '\n'.join(atual)))
            tit, atual = l.lstrip('# ').strip(), [l]
        else: atual.append(l)
    if atual: out.append((tit, '\n'.join(atual)))
    return out

def pedacos(txt):
    p = txt.split()
    if len(p) <= MAXP: yield ' '.join(p); return
    i = 0
    while i < len(p):
        yield ' '.join(p[i:i+MAXP]); i += MAXP - SOBRE

n = 0
os.makedirs('.rag', exist_ok=True)
with open('.rag/chunks.jsonl', 'w', encoding='utf-8') as f:
    for d, ds, fs in os.walk(RAIZ):
        ds[:] = [x for x in ds if x not in IGNORAR]
        for nome in fs:
            if not nome.endswith('.md'): continue
            if 'transcricoes' in d and not nome.endswith('-resumo.md'): continue  # transcrição bruta fica fora (use Grep)
            c = os.path.join(d, nome); rel = norm(os.path.relpath(c, RAIZ))
            try: t = open(c, encoding='utf-8').read()
            except Exception: continue
            for tit, b in blocos(t):
                if len(b.split()) < 12: continue
                for pc in pedacos(b):
                    f.write(json.dumps({'f': rel, 't': tit, 'x': pc}, ensure_ascii=False) + '\n'); n += 1
print(f'{n} trechos em .rag/chunks.jsonl')
