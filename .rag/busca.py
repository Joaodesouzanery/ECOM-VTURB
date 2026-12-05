#!/usr/bin/env python3
"""Busca BM25 nos trechos. Uso: python .rag/busca.py "pergunta" [-k 6] [--pasta 00-MANUAL] [--tam 600]"""
import json, math, re, sys, unicodedata, os, argparse
def tok(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return [w for w in re.findall(r'[a-z0-9]{2,}', s)]
ap = argparse.ArgumentParser(); ap.add_argument('q'); ap.add_argument('-k', type=int, default=6)
ap.add_argument('--pasta', default=''); ap.add_argument('--tam', type=int, default=600); a = ap.parse_args()
aqui = os.path.dirname(os.path.abspath(__file__))
docs = [json.loads(l) for l in open(os.path.join(aqui, 'chunks.jsonl'), encoding='utf-8')]
if a.pasta: docs = [d for d in docs if d['f'].startswith(a.pasta)]
T = [tok(d['t'] + ' ' + d['t'] + ' ' + d['f'] + ' ' + d['x']) for d in docs]
N = len(T); avg = sum(map(len, T)) / max(N, 1); df = {}
for t in T:
    for w in set(t): df[w] = df.get(w, 0) + 1
q = tok(a.q); res = []
for i, t in enumerate(T):
    tf = {}
    for w in t: tf[w] = tf.get(w, 0) + 1
    s = 0
    for w in q:
        if w in tf:
            idf = math.log(1 + (N - df[w] + .5) / (df[w] + .5)); s += idf * tf[w] * 2.2 / (tf[w] + 1.2 * (.25 + .75 * len(t) / avg))
    if s: res.append((s, i))
res.sort(reverse=True)
for s, i in res[:a.k]:
    d = docs[i]; print(f"--- {d['f']} › {d['t']}  (score {s:.1f})\n{d['x'][:a.tam]}...\n")
if not res: print('Sem resultado: o repositório não cobre isso (ou reformule).')
