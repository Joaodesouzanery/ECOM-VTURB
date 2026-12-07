#!/usr/bin/env python3
"""Lê métricas da SUA conta de anúncios (Marketing API, endpoint insights). Token só em variável de ambiente/.env local.
Uso: python ferramentas/minerador/meta_insights.py act_1234567890 [--dias 7] [--nivel campaign|adset|ad]"""
import argparse, json, os, urllib.parse, urllib.request

def carrega_env():
    p = os.path.join(os.path.dirname(__file__), '..', '..', '.env')
    if os.path.exists(p):
        for l in open(p, encoding='utf-8'):
            if '=' in l and not l.startswith('#'):
                k, v = l.strip().split('=', 1); os.environ.setdefault(k, v)

carrega_env()
ap = argparse.ArgumentParser(); ap.add_argument('conta'); ap.add_argument('--dias', type=int, default=7)
ap.add_argument('--nivel', default='campaign'); a = ap.parse_args()
tok = os.environ.get('META_ACCESS_TOKEN')
if not tok: raise SystemExit('Defina META_ACCESS_TOKEN no arquivo .env (nunca no chat nem no GitHub).')
ver = os.environ.get('META_API_VERSION', 'v27.0')
q = {'access_token': tok, 'level': a.nivel, 'date_preset': f'last_{a.dias}d' if a.dias in (3, 7, 14, 28, 30, 90) else 'last_7d',
     'fields': 'campaign_name,adset_name,ad_name,spend,impressions,clicks,cpm,ctr,cpc,actions,cost_per_action_type', 'limit': 200}
url = f'https://graph.facebook.com/{ver}/{a.conta}/insights?' + urllib.parse.urlencode(q)
while url:
    with urllib.request.urlopen(url, timeout=30) as r: d = json.load(r)
    for x in d.get('data', []):
        act = {i['action_type']: float(i['value']) for i in x.get('actions', [])}
        gasto = float(x.get('spend', 0)); compras = act.get('purchase') or act.get('omni_purchase') or 0
        print(f"{x.get('campaign_name') or x.get('adset_name') or x.get('ad_name')}: gasto {gasto:.2f} | CPM {x.get('cpm','-')} | CTR {x.get('ctr','-')} | ATC {act.get('add_to_cart',0):.0f} | compras {compras:.0f} | CPA {gasto/compras if compras else '-'}")
    url = d.get('paging', {}).get('next')
