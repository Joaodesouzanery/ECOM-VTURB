#!/usr/bin/env python3
"""Mapa dos anúncios da HellCAT, SÓ LEITURA (ads_read, apenas GET).

Lê a API da Meta e reescreve dados-automaticos.md: o que foi ligado, desligado
e mudado de orçamento, e o placar de cada anúncio e região.
Uso: python3 mapa.py [arquivo-de-saida]
O token vem do ambiente (o proxy injeta) ou da variável META_TOKEN. Nunca grave token aqui.
"""
import datetime as dt
import json
import re
import os
import subprocess
import sys
import urllib.parse as up
from collections import OrderedDict, defaultdict
from pathlib import Path

CONTA = "act_1056633547374279"
INICIO = "2026-12-10"  # início da HellCAT
API = "https://graph.facebook.com/v23.0/"
SP = dt.timezone(dt.timedelta(hours=-3))


def curto(campanha):
    """Nome curto da campanha: 'Ads 01', 'Ads 02'..."""
    achado = re.search(r"Ads \d+", campanha)
    return achado.group(0) if achado else campanha


def ler(caminho, **params):
    url = API + CONTA + "/" + caminho + "?" + up.urlencode(params)
    linhas = []
    while url:
        cmd = ["curl", "-sS", "-g", url]
        if os.environ.get("META_TOKEN"):
            cmd += ["-H", "Authorization: Bearer " + os.environ["META_TOKEN"]]
        r = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
        if "error" in r:
            sys.exit("Meta respondeu com erro: " + r["error"].get("message", "?"))
        linhas += r["data"]
        url = r.get("paging", {}).get("next")
    return linhas


def acao(linha, tipo):
    return int(sum(float(x["value"]) for x in linha.get("actions", []) if x["action_type"] == tipo))


def nome(n):
    return n.replace(" — Cópia", "").replace("-STORYS", "")


def reais(v):
    return f"R${v:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def linha_placar(r):
    g = float(r["spend"])
    c = acao(r, "omni_purchase")
    return (f"{reais(g)} | {acao(r, 'omni_add_to_cart')} | {acao(r, 'omni_initiated_checkout')} | {c} | "
            f"{reais(g / c) if c else '—'} | {reais(float(r['cpm'])) if r.get('cpm') else '—'}")


def main():
    hoje = dt.datetime.now(SP)
    periodo = json.dumps({"since": INICIO, "until": hoje.strftime("%Y-%m-%d")})
    campos = "spend,cpm,actions"
    ads = {a["id"]: a for a in ler("ads", fields="name,effective_status,adset{name},campaign{name}", limit=100)}
    conjuntos = {a["id"]: a for a in ler("adsets", fields="name,campaign{name}", limit=100)}
    ficha = lambda i: ads.get(i) or conjuntos.get(i) or {}
    atividades = ler("activities", fields="event_time,event_type,object_id,object_name,actor_name,extra_data",
                     since=INICIO, until=(hoje + dt.timedelta(days=1)).strftime("%Y-%m-%d"), limit=200)

    eventos = OrderedDict()
    desligado = {}
    for a in sorted(atividades, key=lambda x: x["event_time"]):
        if a.get("actor_name") == "Meta":
            continue
        quando = dt.datetime.strptime(a["event_time"], "%Y-%m-%dT%H:%M:%S%z").astimezone(SP)
        extra = json.loads(a["extra_data"]) if a.get("extra_data") else {}
        velho, novo, tipo, oid = extra.get("old_value"), extra.get("new_value"), a["event_type"], a["object_id"]
        if tipo in ("update_ad_run_status", "update_ad_set_run_status", "update_campaign_run_status"):
            if novo in ("Inativo", "Inativa"):
                feito = "Desligou"
                desligado[oid] = quando
            elif novo in ("Ativo", "Ativa") and desligado.get(oid):
                feito = "Religou"
                desligado.pop(oid)
            else:
                continue
        elif tipo == "update_campaign_budget":
            feito = f"Orçamento: {reais(velho['new_value'] / 100 if 'new_value' in velho else velho['old_value'] / 100)} → {reais(novo['new_value'] / 100)} por dia"
        elif tipo == "create_campaign_group":
            feito = f"Criou campanha com {reais(novo['new_value']['new_value'] / 100 if isinstance(novo['new_value'], dict) else novo['new_value'] / 100)} por dia"
        elif tipo == "create_ad":
            feito = "Criou anúncio"
        elif tipo == "update_ad_set_target_spec" and velho:
            feito = "Mudou público/países"
        else:
            continue
        if tipo.startswith(("create_ad", "update_ad")) and not ficha(oid):
            continue  # objeto já apagado (rascunho)
        dono = ficha(oid).get("campaign", {}).get("name", "")
        chave = (quando.strftime("%d/%m %H:%M"), feito, curto(dono) if dono else "")
        eventos.setdefault(chave, []).append(nome(a.get("object_name") or "?"))

    placar = ler("insights", level="ad", time_range=periodo, fields="ad_id,ad_name,adset_name,campaign_name," + campos, limit=200)
    regioes = ler("insights", level="adset", time_range=periodo, fields="adset_id,adset_name,campaign_name," + campos, limit=200)
    dias = ler("insights", level="ad", time_increment=1, time_range=periodo, fields="ad_id,spend", limit=200)
    no_ar = defaultdict(int)
    for d in dias:
        if float(d["spend"]) >= 1:
            no_ar[d["ad_id"]] += 1

    s = [f"# Mapa dos anúncios: dados automáticos", "",
         f"Gerado por `mapa.py` em {hoje:%d/%m/%Y %H:%M} (São Paulo). Só leitura. **Não edite à mão**: a próxima rodada reescreve. "
         "A explicação fica em [mapa-dos-anuncios.md](../../F6-dados-e-otimizacao/mapa-dos-anuncios.md).", "",
         "## O que os mentores fizeram, em ordem", "", "| Quando | O que | Campanha | Itens |", "|---|---|---|---|"]
    for (q, f, c), itens in eventos.items():
        unicos = list(OrderedDict.fromkeys(itens))
        s.append(f"| {q} | {f} | {c} | {', '.join(sorted(unicos))} |")
    cab = "Gasto | Carrinhos | Checkouts | Vendas | CPA | CPM |"
    s += ["", "## Placar por região/conjunto", "", "| Campanha | Conjunto | " + cab, "|---|---|---|---|---|---|---|---|"]
    for r in sorted(regioes, key=lambda r: (r["campaign_name"], -float(r["spend"]))):
        s.append(f"| {curto(r['campaign_name'])} | {r['adset_name'].replace(' [Aberto]', '')} | {linha_placar(r)} |")
    s += ["", "## Placar por anúncio", "", "Dias = dias com pelo menos R$1 de gasto.", "",
          "| Campanha | Anúncio | Conjunto | Situação | Dias | " + cab, "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(placar, key=lambda r: (r["campaign_name"], -float(r["spend"]))):
        st = "ligado" if ficha(r["ad_id"]).get("effective_status") == "ACTIVE" else "desligado"
        s.append(f"| {curto(r['campaign_name'])} | {nome(r['ad_name'])} | {r['adset_name'].replace(' [Aberto]', '')} | "
                 f"{st} | {no_ar[r['ad_id']]} | {linha_placar(r)} |")
    saida = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("dados-automaticos.md")
    saida.write_text("\n".join(s) + "\n", encoding="utf-8")
    print("ok:", saida, "|", len(eventos), "decisões,", len(placar), "anúncios")


if __name__ == "__main__":
    main()
