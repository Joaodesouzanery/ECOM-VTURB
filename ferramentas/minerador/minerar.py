#!/usr/bin/env python3
"""Minerador próprio: lojas (lista de domínios) -> CSV + Markdown com as 5 perguntas, sinal e margem.
Uso: python ferramentas/minerador/minerar.py dominios.txt --nicho joias --pais GB [--meta] [--fixture pasta]
Sem --meta não chama a Ad Library (só lê a loja). Saída em 04-MINERACAO/AAAA-MM-DD/."""
import argparse, csv, datetime, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shopify_loja import analisa

def sinal(n):
    if n is None: return 'sem dado de anúncios'
    if n > 500: return 'rodando forte (>500 anúncios): verba real, não é teste'
    if n >= 50: return 'escala média (50–500): vale raio-X'
    return 'escala baixa (<50): teste ou loja pequena'

def margem(preco):
    """Equação do curso: 30% ads + 10% taxas + custo 30–35% + margem 25–30%. Custo máx. = 35% do ticket."""
    if not preco: return {}
    return {'custo_max_35pct': round(preco * .35, 2), 'custo_alvo_30pct': round(preco * .30, 2), 'cpa_ideal_30pct': round(preco * .30, 2)}

ap = argparse.ArgumentParser(); ap.add_argument('arquivo'); ap.add_argument('--nicho', default='nicho')
ap.add_argument('--pais', default='GB'); ap.add_argument('--meta', action='store_true'); ap.add_argument('--fixture')
a = ap.parse_args()
doms = [l.strip() for l in open(a.arquivo) if l.strip() and not l.startswith('#')]
if a.meta:
    from meta_adlib import busca, resume
linhas = []
for d in doms:
    r = analisa(d, a.fixture)
    if a.meta:
        r.update(resume(busca(termo=d.split('.')[0], paises=(a.pais,))))
    r['sinal'] = sinal(r.get('anuncios')); r.update(margem(r.get('preco_mediano')))
    linhas.append(r); print('ok', d)
pasta = os.path.join(os.path.dirname(__file__), '..', '..', '04-MINERACAO', datetime.date.today().isoformat())
os.makedirs(pasta, exist_ok=True)
cols = sorted({k for l in linhas for k in l})
with open(os.path.join(pasta, f'{a.nicho}.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, cols); w.writeheader(); [w.writerow({k: ', '.join(v) if isinstance(v, list) else v for k, v in l.items()}) for l in linhas]
with open(os.path.join(pasta, f'{a.nicho}.md'), 'w', encoding='utf-8') as f:
    f.write(f'# Mineração {a.nicho} ({datetime.date.today()}) — país {a.pais}\n\n')
    for l in linhas:
        f.write(f"## {l['dominio']}\n1. Está anunciando? {l.get('anuncios','(use --meta)')} anúncios · {l['sinal']}\n2. Como anuncia? (formato: ver raio-X; plataformas: {l.get('plataformas','-')})\n3. Oferta e motivo: preço riscado em {l['pct_com_preco_riscado']}% dos produtos\n4. Preço mediano: {l['preco_mediano']} · mais variantes: {l['mais_variantes']}\n5. {l['drop_ou_marca']} · vendors: {', '.join(l['vendors'])}\nApps: {', '.join(l['apps']) or '-'} · custo máx. (35% do ticket): {l.get('custo_max_35pct','-')} · CPA ideal: {l.get('cpa_ideal_30pct','-')}\n\n")
print('saída em', os.path.normpath(pasta))
