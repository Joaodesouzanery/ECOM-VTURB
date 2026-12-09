#!/usr/bin/env python3
"""Simula o impacto de devoluções na margem. Tudo parametrizável; valores em €.
Uso: python3 ferramentas/simula_devolucoes.py --pedidos 500 --ticket 50 --devolucao 0.06
Premissas padrão (equação BaseX): anúncio 30%, taxas 10%, custo 32% do ticket.
"""
import argparse

def cenario(a, nome, reembolso, recupera_custo, recupera_taxa, frete_volta, produto_volta=0.0):
    n = a.pedidos
    d = round(n * a.devolucao)
    kept = n - d
    ad, taxa, custo = a.ticket*a.anuncio, a.ticket*a.taxas, a.ticket*a.custo
    # Receita e custos de pedidos mantidos
    lucro_ok = kept*(a.ticket - ad - taxa - custo - a.outros)
    # Devolvidos: o anúncio gasto não volta; custo do produto só volta se recuperar; taxa depende do gateway
    por_dev = (a.ticket*(1-reembolso)            # receita retida (reembolso parcial)
               - ad - custo*(1-recupera_custo) - taxa*(1-recupera_taxa)
               - frete_volta - a.outros + produto_volta)
    lucro = lucro_ok + d*por_dev
    rec = kept*a.ticket + d*a.ticket*(1-reembolso)
    return nome, d, por_dev, lucro, (lucro/(n*a.ticket))*100

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--pedidos', type=int, default=500)
    p.add_argument('--ticket', type=float, default=50)
    p.add_argument('--devolucao', type=float, default=0.06)
    p.add_argument('--anuncio', type=float, default=0.30)
    p.add_argument('--taxas', type=float, default=0.10)
    p.add_argument('--custo', type=float, default=0.32)
    p.add_argument('--outros', type=float, default=0.0, help='€ por pedido (suporte, app etc.)')
    p.add_argument('--frete-volta', type=float, default=6.0, help='€ por devolução física')
    a = p.parse_args()
    base_pedido = a.ticket*(1-a.anuncio-a.taxas-a.custo) - a.outros
    print(f"Sem devolução: lucro/pedido €{base_pedido:.2f} → €{base_pedido*a.pedidos:,.0f} em {a.pedidos} pedidos "
          f"({base_pedido/a.ticket*100:.0f}% do ticket)")
    print(f"Devolução {a.devolucao*100:.0f}% = {round(a.pedidos*a.devolucao)} pedidos\n")
    rows = [
      cenario(a,"A. Reembolso total, produto perdido, gateway não devolve taxa", 1.0, 0, 0, 0),
      cenario(a,"B. A + fornecedor devolve o custo do produto", 1.0, 1.0, 0, 0),
      cenario(a,"C. Reembolso total, devolução física (frete de volta, produto revendável sem custo)", 1.0, 1.0, 0, a.frete_volta),
      cenario(a,"D. Reembolso parcial 50% e cliente fica com produto (só se ele aceitar)", 0.5, 0, 0, 0),
      cenario(a,"E. Gateway devolve a taxa + fornecedor devolve custo (melhor caso)", 1.0, 1.0, 1.0, 0),
    ]
    print(f"{'Cenário':<88}{'perda/dev':>10}{'lucro €':>10}{'margem':>8}")
    for nome,d,pd,l,m in rows:
        print(f"{nome:<88}{pd:>10.2f}{l:>10,.0f}{m:>7.1f}%")
    print("\nSensibilidade (cenário A, lucro €):")
    for r in (0.03,0.06,0.09,0.12):
        x = cenario(a,"",1.0,0,0,0) if False else None
        b=argparse.Namespace(**vars(a)); b.devolucao=r
        print(f"  {r*100:>4.0f}% → €{cenario(b,'',1.0,0,0,0)[3]:,.0f}")
    # ponto de equilíbrio: devoluções (cenário A) que zeram o lucro
    perda = -cenario(a,'',1.0,0,0,0)[2]
    print(f"\nCada devolução no cenário A custa €{perda:.2f} (mais o lucro que o pedido daria, €{base_pedido:.2f}).")
    print(f"Break-even: ~{base_pedido*a.pedidos/(perda+base_pedido):.0f} devoluções ({base_pedido*a.pedidos/(perda+base_pedido)/a.pedidos*100:.1f}%) zeram o lucro.")

if __name__ == '__main__':
    main()
