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
