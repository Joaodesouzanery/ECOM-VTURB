#!/usr/bin/env python3
"""Ponto de equilíbrio da operação (dropshipping com pack): contribuição por pedido,
CPA máximo (empate), CPA ideal (25-30% do ticket) e quantas vendas pagam um custo fixo.
Padrões = média dos 3 primeiros pedidos da HellCat (16-17/12/2026): ticket 63,33; 13 anéis a US$3,50;
frete US$5/pedido; taxa Shopify 6% + US$0,30; câmbio 5,75 (R$674 / US$117,20).
Uso:
  python3 ponto_equilibrio.py
  python3 ponto_equilibrio.py --ticket 40 --aneis 3 --cpa-reais 80 --fixo-reais 1500
"""
import argparse

ap = argparse.ArgumentParser()
ap.add_argument('--ticket', type=float, default=190/3, help='ticket médio por pedido (US$)')
ap.add_argument('--aneis', type=float, default=13/3, help='itens por pedido')
ap.add_argument('--custo-item', type=float, default=3.50)
ap.add_argument('--frete', type=float, default=5.00, help='frete do fornecedor por pedido (US$)')
ap.add_argument('--taxa-pct', type=float, default=0.06)
ap.add_argument('--taxa-fixa', type=float, default=0.30)
ap.add_argument('--reembolso', type=float, default=0.0, help='fração reembolsada (0.05 = 5%%)')
ap.add_argument('--cambio', type=float, default=5.75, help='R$ por US$')
ap.add_argument('--cpa-reais', type=float, default=None, help='CPA real ou meta (R$)')
ap.add_argument('--fixo-reais', type=float, default=0.0, help='custo fixo a pagar (R$): serviço, ferramenta, investimento')
a = ap.parse_args()

taxa = a.ticket * a.taxa_pct + a.taxa_fixa
custo = a.aneis * a.custo_item + a.frete
contrib = a.ticket * (1 - a.reembolso) - custo - taxa
contrib_r = contrib * a.cambio
print(f'Ticket US${a.ticket:.2f} (R${a.ticket*a.cambio:.0f}) | custo produto+frete US${custo:.2f} | taxa US${taxa:.2f}')
print(f'Contribuição por pedido (antes do anúncio): US${contrib:.2f} = R${contrib_r:.0f}  ({contrib/a.ticket:.0%} do ticket)')
print(f'CPA máximo (empate): R${contrib_r:.0f}')
print(f'CPA ideal (25-30% do ticket): R${a.ticket*a.cambio*0.25:.0f} a R${a.ticket*a.cambio*0.30:.0f}')
if a.cpa_reais is not None:
    sobra = contrib_r - a.cpa_reais
    print(f'Com CPA R${a.cpa_reais:.0f}: lucro por pedido R${sobra:.0f} ({sobra/(a.ticket*a.cambio):.0%} do ticket)')
    if a.fixo_reais:
        if sobra > 0:
            print(f'Para pagar R${a.fixo_reais:.0f} de custo fixo: {a.fixo_reais/sobra:.1f} vendas (arredonde para cima)')
        else:
            print('Com esse CPA cada venda dá prejuízo: o custo fixo nunca é pago.')
