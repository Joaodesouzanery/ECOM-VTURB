#!/usr/bin/env python3
"""Lucro estimado por anúncio, dia a dia (versão mínima do que a Track Hunter faz).
Entrada: JSON de insights da Meta no nível 'ad' com time_increment=1 (lista 'data'),
ou --fixture. Premissas em argumentos (ticket, custo, taxas, reembolso).
Uso:
  python3 lucro_por_anuncio.py --fixture
  python3 lucro_por_anuncio.py --arquivo insights.json --ticket 29.90 --custo 10.47
Para baixar o JSON real: meta_insights.py com --nivel ad (e time_increment=1, ver LEIA-ME).
"""
import argparse, json, os
from collections import defaultdict
from urllib.parse import urlparse, parse_qs

def pedidos_por_anuncio(arquivo, custo_item, frete):
    """Lê pedidos da Shopify (JSON {'orders': [...]} da Admin API ou export equivalente) e soma por
    (dia, anúncio) usando utm_content em landing_site. Devolve {(dia, anuncio): dict(compras, receita, custo, reemb)}.
    O anúncio precisa ter UTM dinâmico: utm_content={{ad.name}} (ver 00-MANUAL/31)."""
    out = defaultdict(lambda: dict(compras=0, receita=0.0, custo=0.0, reemb=0.0))
    for o in json.load(open(arquivo)).get('orders', []):
        q = parse_qs(urlparse(o.get('landing_site') or '').query)
        ad = (q.get('utm_content') or [None])[0]
        if not ad: continue
        k = ((o.get('created_at') or '')[:10], ad)
        itens = sum(int(i.get('quantity', 1)) for i in o.get('line_items', []))
        out[k]['compras'] += 1
        out[k]['receita'] += float(o.get('total_price', 0))
        out[k]['custo'] += itens * custo_item + frete
        out[k]['reemb'] += sum(float(t.get('amount', 0)) for r in o.get('refunds', []) for t in r.get('transactions', []))
    return out

def acao(lista, tipos):
    for a in lista or []:
        if a.get('action_type') in tipos: return float(a.get('value', 0))
    return 0.0

def calcula(linhas, ticket, custo, taxa_pct, taxa_fixa, reemb, reais=None):
    por_ad = defaultdict(list)
    for l in linhas:
        imp = float(l.get('impressions', 0)); gasto = float(l.get('spend', 0))
        compras = acao(l.get('actions'), ('purchase', 'offsite_conversion.fb_pixel_purchase', 'omni_purchase'))
        receita = acao(l.get('action_values'), ('purchase', 'offsite_conversion.fb_pixel_purchase', 'omni_purchase')) or compras * ticket
        v3 = acao(l.get('actions'), ('video_view',))
        clicks = float(l.get('inline_link_clicks', l.get('clicks', 0)))
        liquido = receita * (1 - reemb) - compras * (custo + taxa_fixa) - receita * taxa_pct
        if reais is not None:  # pedidos reais da Shopify (por utm_content) substituem a estimativa da Meta
            r = reais.get((l.get('date_start'), l.get('ad_name', l.get('ad_id', '?'))))
            if r:
                compras, receita = r['compras'], r['receita']
                liquido = receita - r['reemb'] - r['custo'] - receita * taxa_pct - compras * taxa_fixa
            else:
                compras = receita = liquido = 0.0
        por_ad[l.get('ad_name', l.get('ad_id', '?'))].append(dict(
            dia=l.get('date_start'), gasto=gasto, imp=imp, compras=compras, receita=receita,
            lucro=liquido - gasto, ctr=clicks / imp if imp else 0, hook=v3 / imp if imp else 0,
            freq=float(l.get('frequency', 0))))
    out = []
    for ad, dias in por_ad.items():
        dias.sort(key=lambda d: d['dia'] or '')
        t = {k: sum(d[k] for d in dias) for k in ('gasto', 'imp', 'compras', 'receita', 'lucro')}
        seguidos = 0
        for d in reversed(dias):
            if d['lucro'] > 0: seguidos += 1
            else: break
        fadiga = 'alta' if len(dias) >= 3 and dias[-1]['ctr'] < dias[-3]['ctr'] * 0.8 and dias[-1]['freq'] > dias[-3]['freq'] else 'ok'
        teto = max((d['gasto'] for d in dias if d['lucro'] > 0), default=0)
        out.append(dict(anuncio=ad, dias=len(dias), gasto=t['gasto'], compras=t['compras'],
                        cpa=t['gasto'] / t['compras'] if t['compras'] else None, lucro=t['lucro'],
                        hook=sum(d['hook'] * d['imp'] for d in dias) / t['imp'] if t['imp'] else 0,
                        ctr=sum(d['ctr'] * d['imp'] for d in dias) / t['imp'] if t['imp'] else 0,
                        dias_no_lucro=seguidos, fadiga=fadiga, teto_gasto_dia_lucrativo=teto))
    out.sort(key=lambda r: r['lucro'], reverse=True)
    vencedores = [r for r in out if r['lucro'] > 0]
    return out, (len(vencedores) / len(out) if out else 0)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--arquivo'); ap.add_argument('--fixture', action='store_true')
    ap.add_argument('--ticket', type=float, default=29.90); ap.add_argument('--custo', type=float, default=10.47)
    ap.add_argument('--taxa-pct', type=float, default=0.054); ap.add_argument('--taxa-fixa', type=float, default=0.30)
    ap.add_argument('--reembolso', type=float, default=0.05)
    ap.add_argument('--pedidos', help='JSON de pedidos da Shopify (orders) com utm_content = nome do anúncio')
    ap.add_argument('--custo-item', type=float, default=3.50); ap.add_argument('--frete', type=float, default=5.00)
    a = ap.parse_args()
    f = os.path.join(os.path.dirname(__file__), 'fixtures', 'insights_ads.json') if a.fixture else a.arquivo
    linhas = json.load(open(f))['data']
    reais = None
    if a.pedidos:
        reais = pedidos_por_anuncio(a.pedidos, a.custo_item, a.frete)
    out, acerto = calcula(linhas, a.ticket, a.custo, a.taxa_pct, a.taxa_fixa, a.reembolso, reais)
    print('| Anúncio | Dias | Gasto | Compras | CPA | Lucro est. | Hook | CTR | Dias seguidos no lucro | Fadiga | Teto/dia lucrativo |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for r in out:
        cpa = f"{r['cpa']:.2f}" if r['cpa'] else '—'
        print(f"| {r['anuncio']} | {r['dias']} | {r['gasto']:.2f} | {r['compras']:.0f} | {cpa} | {r['lucro']:.2f} | {r['hook']:.1%} | {r['ctr']:.2%} | {r['dias_no_lucro']} | {r['fadiga']} | {r['teto_gasto_dia_lucrativo']:.2f} |")
    print(f"\nTaxa de acerto (anúncios com lucro): {acerto:.0%}. Premissas: ticket {a.ticket}, custo {a.custo}, taxa {a.taxa_pct:.1%}+{a.taxa_fixa}, reembolso {a.reembolso:.0%}.")

if __name__ == '__main__': main()
