#!/usr/bin/env python3
"""Painel da Hellcat: lê 08-OPERACAO/hellcat/{premissas.json,vendas.csv,anuncios.csv} e escreve painel.md.
Uso: python ferramentas/hellcat_painel.py            (imprime e grava 08-OPERACAO/hellcat/painel.md)
Para atualizar: some uma linha em vendas.csv (cada pedido) e em anuncios.csv (cada dia ou período), e rode de novo."""
import csv, json, os

PASTA = os.path.join(os.path.dirname(__file__), '..', '08-OPERACAO', 'hellcat')
P = json.load(open(os.path.join(PASTA, 'premissas.json'), encoding='utf-8'))
R = P['cambio_brl_por_usd']

def num(x):
    try: return float(str(x).replace(',', '.'))
    except ValueError: return None

def ler(nome):
    with open(os.path.join(PASTA, nome), encoding='utf-8') as f: return list(csv.DictReader(f))

def taxas(v): return v * P['taxa_gateway_pct'] + P['taxa_fixa_por_pedido_usd']
def custo(aneis): return aneis * P['custo_por_anel_usd'] + P['frete_por_pedido_usd']
def brl(v): return f"R$ {v * R:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
def rs(v): return f"R$ {v:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
def faixa(a, b): return f"{rs(a)} a {rs(b)}"
def sinal(v, lo, hi): return '🟢' if v <= hi else ('🟡' if v <= hi * 1.5 else '🔴')

vendas, ads = ler('vendas.csv'), ler('anuncios.csv')
L = ['# Painel Hellcat (gerado por ferramentas/hellcat_painel.py; não edite à mão)', '']
pend = ', '.join(P.get('estimativas_pendentes', []))
if pend: L += [f'> ⚠️ Estimativas pendentes em premissas.json: **{pend}**. Os resultados mudam quando entrarem os números reais.', '']

# 1. CPAs por oferta
lo, hi = P['cpa_ideal_pct_do_ticket']
L += ['## CPA por oferta', f'CPA ideal = {lo:.0%}–{hi:.0%} do ticket. CPA máximo = empate (ticket − anéis − frete − taxas). Câmbio R$ {R:.2f}.', '',
      '| Oferta | Ticket | Custo (anéis+frete) | Taxas | CPA ideal | CPA máximo |', '|---|---|---|---|---|---|']
for o in P['ofertas']:
    t = o['preco_usd']; c = custo(o['aneis']); tx = taxas(t); mx = t - c - tx
    L.append(f"| {o['nome']} | US$ {t:.2f} | US$ {c:.2f} | US$ {tx:.2f} | {faixa(t*lo*R, t*hi*R)} | {brl(mx)} |")

# 2. Resultado
fat = sum(num(v['valor_usd']) for v in vendas); fat_ads = sum(num(v['valor_usd']) for v in vendas if v['origem'] == 'anuncio')
def sobra(vs): return sum(num(v['valor_usd']) - taxas(num(v['valor_usd'])) - custo(int(v['aneis'])) for v in vs)
s_all = sobra(vendas); s_ads = sobra([v for v in vendas if v['origem'] == 'anuncio'])
gasto = sum(num(a['gasto_brl']) or 0 for a in ads)
n_ads = sum(1 for v in vendas if v['origem'] == 'anuncio')
ic = sum(num(a['ic']) or 0 for a in ads); atc = sum(num(a['atc']) or 0 for a in ads); cliques = sum(num(a['cliques']) or 0 for a in ads)
L += ['', '## Resultado acumulado', '',
      f'- Pedidos: **{len(vendas)}** ({n_ads} do anúncio) · faturamento **US$ {fat:.2f}** · taxas US$ {sum(taxas(num(v["valor_usd"])) for v in vendas):.2f}',
      f'- Sobra depois de anéis, frete e taxas: US$ {s_all:.2f} = **{brl(s_all)}**',
      f'- Gasto em anúncio: **{rs(gasto)}** → lucro total **{rs(s_all*R - gasto)}**',
      f'- Só as vendas do anúncio: {brl(s_ads)} − {rs(gasto)} = **{rs(s_ads*R - gasto)}**']

# 3. Funil vs régua
ticket_medio = fat_ads / n_ads if n_ads else (sum(o['preco_usd'] for o in P['ofertas'][1:]) / 2)
ideal_lo, ideal_hi = ticket_medio * lo * R, ticket_medio * hi * R
L += ['', '## Funil contra a régua (Maximeta/Grisi)', f'CPA ideal de referência: ticket médio do anúncio US$ {ticket_medio:.2f} → {faixa(ideal_lo, ideal_hi)}.', '',
      '| Métrica | Atual | Meta | Situação |', '|---|---|---|---|']
if n_ads:
    cpa = gasto / n_ads; L.append(f'| CPA (vendas do anúncio) | {rs(cpa)} | até {rs(ideal_hi)} | {sinal(cpa, ideal_lo, ideal_hi)} |')
if ic:
    a, b = P['ic_pct_do_cpa_ideal']; v = gasto / ic
    L.append(f'| Custo por checkout iniciado | {rs(v)} | {faixa(ideal_lo*a, ideal_hi*b)} | {sinal(v, ideal_lo*a, ideal_hi*b)} |')
    conv = n_ads / ic; m = P['conversao_checkout_minima']
    L.append(f'| Conversão do checkout | {conv:.1%} ({n_ads}/{ic:.0f}) | ≥ {m:.0%} | {"🟢" if conv >= m else "🔴"} |')
if atc:
    a, b = P['atc_pct_do_cpa_ideal']; v = gasto / atc
    L.append(f'| Custo por carrinho | {rs(v)} | {faixa(ideal_lo*a, ideal_hi*b)} | {sinal(v, ideal_lo*a, ideal_hi*b)} |')
if cliques: L.append(f'| Custo por clique | {rs(gasto/cliques)} | até R$ 2,00 | {"🟢" if gasto/cliques <= 2 else "🟡"} |')
L += ['', f'Fontes: {len(ads)} linha(s) em anuncios.csv (última: {ads[-1]["data_fim"]}, {ads[-1]["fonte"]}) e {len(vendas)} em vendas.csv.' if ads else '']

out = '\n'.join(L) + '\n'
open(os.path.join(PASTA, 'painel.md'), 'w', encoding='utf-8').write(out)
print(out)
