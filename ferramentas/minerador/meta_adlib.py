"""Meta Ad Library API (ads_archive). Token em variável de ambiente META_TOKEN (nunca no repo).
Cobertura e campos: confira 00-MANUAL/lacunas/meta-apis.md (fonte oficial)."""
import json, os, urllib.parse, urllib.request, datetime

VERSAO = os.environ.get('META_API_VERSION', 'v21.0')
CAMPOS = 'id,page_id,page_name,ad_creation_time,ad_delivery_start_time,ad_delivery_stop_time,ad_creative_bodies,ad_creative_link_titles,publisher_platforms,ad_snapshot_url'

def busca(termo=None, page_ids=None, paises=('GB',), ativos='ACTIVE', limite=200, token=None):
    token = token or os.environ.get('META_TOKEN')
    if not token: raise SystemExit('Defina META_TOKEN no ambiente (veja 00-MANUAL/lacunas/meta-apis.md).')
    q = {'access_token': token, 'fields': CAMPOS, 'ad_reached_countries': json.dumps(list(paises)),
         'ad_active_status': ativos, 'limit': 100}
    if termo: q['search_terms'] = termo
    if page_ids: q['search_page_ids'] = ','.join(map(str, page_ids))
    url = f'https://graph.facebook.com/{VERSAO}/ads_archive?' + urllib.parse.urlencode(q)
    out = []
    while url and len(out) < limite:
        with urllib.request.urlopen(url, timeout=30) as r: d = json.load(r)
        out += d.get('data', []); url = d.get('paging', {}).get('next')
    return out[:limite]

def resume(ads):
    hoje = datetime.date.today(); dias = []
    for a in ads:
        ini = a.get('ad_delivery_start_time')
        if ini:
            try: dias.append((hoje - datetime.date.fromisoformat(ini[:10])).days)
            except Exception: pass
    return {'anuncios': len(ads), 'dias_no_ar_max': max(dias, default=None),
            'dias_no_ar_mediana': sorted(dias)[len(dias)//2] if dias else None,
            'plataformas': sorted({p for a in ads for p in a.get('publisher_platforms', [])})}


# ---- Mineração de OFERTAS (mentoria Grisi; ver 00-MANUAL/21) ----
TERMOS_OFERTA = {
    'en': ['buy 1 get 2', 'buy 1 get 1', 'buy 2 get 1', 'buy 2 get 3', 'buy 2 get 5', 'buy 3 get 1', 'bogo',
           '3 for', 'pack of 3', 'free gift', '2+1', '2+2', 'buy one get two free'],
    'pt': ['compre 1 leve 2', 'compre 2 leve 3', 'compre 2 leve 5', 'leve 3 pague 2', 'compre 1 ganhe 1'],
    'de': ['3 für 2', '2 für 1', 'kaufe 1 erhalte 2', '2+1 gratis'],
    'nl': ['2+1 gratis', 'koop 1 krijg 2', '3 voor 2'],
    'fr': ['1 acheté 1 offert', '2 achetés 1 offert', '3 pour 2'],
    'es': ['2x1', '3x2', 'compra 1 llévate 2', 'compra 2 llévate 3'],
    'it': ['2x1', '3x2', 'compra 1 prendi 2'],
    'sv': ['köp 1 få 2', '3 för 2'], 'pl': ['kup 1 drugi gratis', '2+1 gratis'],
}

def termos_oferta(idiomas=None):
    idiomas = idiomas or list(TERMOS_OFERTA)
    seen, out = set(), []
    for i in idiomas:
        for t in TERMOS_OFERTA.get(i, []):
            if t not in seen: seen.add(t); out.append(t)
    return out

def agrupa_por_loja(ads):
    """Agrupa anúncios por page_id/page_name e resume cada loja."""
    g = {}
    for a in ads:
        k = a.get('page_id') or a.get('page_name')
        g.setdefault(k, {'page_id': a.get('page_id'), 'page_name': a.get('page_name'), 'ads': {}})
        g[k]['ads'][a['id']] = a
    lojas = []
    for v in g.values():
        lst = list(v['ads'].values())
        r = resume(lst)
        links = sorted({l for a in lst for l in a.get('ad_creative_link_titles', [])})[:5]
        lojas.append({'page_id': v['page_id'], 'page_name': v['page_name'], **r, 'titulos': links})
    return sorted(lojas, key=lambda x: -x['anuncios'])

def filtra_lojas(lojas, min_ads=50, max_ads=100):
    return [l for l in lojas if min_ads <= l['anuncios'] <= max_ads]

def minera_ofertas(termos, paises=('US',), idiomas=None, arquivo=None, min_ads=50, max_ads=100, limite=300):
    """Se `arquivo` (JSON com lista de anúncios) é dado, não chama a API (teste/fixture)."""
    ads = []
    if arquivo:
        ads = json.load(open(arquivo))
    else:
        for t in (termos or termos_oferta(idiomas)):
            ads += busca(termo=t, paises=paises, limite=limite)
    lojas = agrupa_por_loja(ads)
    return lojas, filtra_lojas(lojas, min_ads, max_ads)

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(description='Mineração de ofertas na Ad Library')
    p.add_argument('--termos-oferta', action='store_true', help='usa a lista multilíngue embutida')
    p.add_argument('--termo', action='append', help='termo extra (repetível)')
    p.add_argument('--idiomas', default='', help='ex.: en,de,nl (vazio = todos)')
    p.add_argument('--paises', default='US', help='ex.: US,DE,NL (ISO)')
    p.add_argument('--min-ads', type=int, default=50); p.add_argument('--max-ads', type=int, default=100)
    p.add_argument('--arquivo', help='JSON de anúncios (modo offline/fixture)')
    p.add_argument('--listar-termos', action='store_true')
    a = p.parse_args()
    idi = [x for x in a.idiomas.split(',') if x] or None
    if a.listar_termos:
        print('\n'.join(termos_oferta(idi))); raise SystemExit
    termos = (a.termo or []) + (termos_oferta(idi) if a.termos_oferta else [])
    todas, fil = minera_ofertas(termos, a.paises.split(','), idi, a.arquivo, a.min_ads, a.max_ads)
    print(f'{len(todas)} lojas encontradas; {len(fil)} na faixa {a.min_ads}-{a.max_ads} anúncios\n')
    for l in (fil or todas)[:30]:
        print(f"{l['anuncios']:>4} anúncios | {l['dias_no_ar_max']} dias máx | {l['page_name']} | {l['titulos'][:2]}")
