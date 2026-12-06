"""Leitura pública de uma loja Shopify: catálogo, preços, preço riscado, coleções e apps detectados."""
import json, re, statistics, urllib.request

UA = {'User-Agent': 'Mozilla/5.0 (pesquisa de mercado; contato: dono da operação)'}
APPS = {  # assinatura no HTML -> nome do app
    'klaviyo': 'Klaviyo', 'judge.me': 'Judge.me', 'okendo': 'Okendo', 'kaching': 'Kaching Bundles',
    'loox': 'Loox', 'stamped': 'Stamped', 'yotpo': 'Yotpo', 'simprosys': 'Simprosys Feed',
    'gorgias': 'Gorgias', 'reamaze': 'Reamaze', 'parcelpanel': 'ParcelPanel', 'aftership': 'AfterShip',
    'returnly': 'Returns', 'bundler': 'Bundler', 'zipify': 'Zipify', 'pagefly': 'PageFly', 'gempages': 'GemPages',
    'privy': 'Privy', 'smsbump': 'SMSBump', 'postscript': 'Postscript', 'upsell': 'Upsell', 'reconvert': 'ReConvert',
    'tidio': 'Tidio', 'fbq(': 'Meta Pixel', 'googletagmanager': 'GTM', 'tiktok': 'TikTok Pixel',
}

def pega(url, fixture_dir=None, timeout=20):
    if fixture_dir:
        import os
        nome = re.sub(r'[^a-z0-9]+', '_', url.lower().split('//', 1)[-1]).strip('_')
        c = os.path.join(fixture_dir, nome)
        return open(c, encoding='utf-8').read() if os.path.exists(c) else ''
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode('utf-8', 'replace')

def catalogo(dominio, fixture_dir=None, max_paginas=8):
    prods = []
    for p in range(1, max_paginas + 1):
        try: txt = pega(f'https://{dominio}/products.json?limit=250&page={p}', fixture_dir)
        except Exception: break
        if not txt: break
        try: lote = json.loads(txt).get('products', [])
        except Exception: break
        prods += lote
        if len(lote) < 250: break  # a API corta em 250 sem avisar: continua enquanto vier cheio
    return prods

def analisa(dominio, fixture_dir=None):
    prods = catalogo(dominio, fixture_dir)
    precos, riscados, variantes = [], 0, 0
    for p in prods:
        vs = p.get('variants', []); variantes += len(vs)
        if not vs: continue
        v = vs[0]
        try: pr = float(v.get('price') or 0)
        except Exception: continue
        if pr: precos.append(pr)
        try: ca = float(v.get('compare_at_price') or 0)
        except Exception: ca = 0
        if ca and ca > pr: riscados += 1
    try: html = pega(f'https://{dominio}/', fixture_dir)
    except Exception: html = ''
    low = html.lower()
    apps = sorted({n for k, n in APPS.items() if k in low})
    vend = {p.get('vendor') for p in prods if p.get('vendor')}
    return {
        'dominio': dominio, 'produtos': len(prods), 'variantes': variantes,
        'preco_mediano': round(statistics.median(precos), 2) if precos else None,
        'pct_com_preco_riscado': round(100 * riscados / len(prods), 1) if prods else None,
        'vendors': sorted(vend)[:5], 'apps': apps,
        'drop_ou_marca': 'marca própria (vendor único = nome da loja)' if len(vend) == 1 else 'drop/multimarca (vários vendors)' if len(vend) > 1 else 'indefinido',
        'mais_variantes': max(prods, key=lambda p: len(p.get('variants', [])), default={}).get('title'),
    }
