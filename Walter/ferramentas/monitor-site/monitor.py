#!/usr/bin/env python3
"""Monitor diário da loja HellCAT (hellcatjewels.com).

Tira uma "foto" do site (produtos, preços, fotos, textos, cores, tema) e compara
com a foto anterior. Imprime as mudanças em português curto.

Uso:
  python3 monitor.py snapshot   -> salva snapshots/AAAA-MM-DD.json e imprime as mudanças
  python3 monitor.py diff A.json B.json -> só compara dois arquivos

Só lê páginas públicas. Não usa senha nem token.
"""
import datetime, glob, html, json, os, re, sys, urllib.request

SITE = "https://hellcatjewels.com"
AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, "snapshots")
UA = {"User-Agent": "Mozilla/5.0 (monitor HellCAT)"}


def get(path):
    req = urllib.request.Request(SITE + path, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def texto(h):
    h = re.sub(r"(?s)<(script|style|noscript|svg|template)[^>]*>.*?</\1>", " ", h or "")
    h = re.sub(r"<[^>]+>", "\n", h)
    h = html.unescape(h)
    linhas, vistas = [], set()
    for l in h.split("\n"):
        l = re.sub(r"\s+", " ", l).strip()
        if l and l not in vistas:
            vistas.add(l)
            linhas.append(l)
    return linhas


def carrinho(variantes):
    """Testa a oferta de verdade: põe 1, 3 e 5 anéis num carrinho novo e lê o total."""
    import http.cookiejar
    res = {}
    for n in (1, 3, 5):
        jar = http.cookiejar.CookieJar()
        op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
        for v in variantes[:n]:
            req = urllib.request.Request(SITE + "/cart/add.js", data=json.dumps({"id": v, "quantity": 1}).encode(),
                                         headers={**UA, "Content-Type": "application/json"})
            op.open(req, timeout=40).read()
        c = json.loads(op.open(urllib.request.Request(SITE + "/cart.js", headers=UA), timeout=40).read())
        nomes = sorted({d.get("discount_application", {}).get("title") or d.get("title") or ""
                        for i in c["items"] for d in i.get("line_level_discount_allocations", [])} |
                       {d.get("title") or "" for d in c.get("cart_level_discount_applications", [])})
        res[str(n)] = {"total": c["total_price"] / 100, "sem_desconto": c["original_total_price"] / 100,
                       "ofertas": [x for x in nomes if x]}
    return res


def arquivo_img(src):
    return src.split("?")[0].split("/")[-1]


def snapshot():
    prods = json.loads(get("/products.json?limit=250"))["products"]
    produtos = {}
    for p in prods:
        produtos[p["handle"]] = {
            "titulo": p["title"],
            "tipo": p.get("product_type", ""),
            "tags": sorted(p.get("tags", [])),
            "texto": " ".join(texto(p.get("body_html"))),
            "variantes": {v["title"]: {"preco": v["price"], "de": v.get("compare_at_price"),
                                       "disponivel": v.get("available")} for v in p["variants"]},
            "fotos": [arquivo_img(i["src"]) for i in p.get("images", [])],
        }
    cols = json.loads(get("/collections.json?limit=250"))["collections"]
    colecoes = {c["handle"]: {"titulo": c["title"], "qtd": c.get("products_count"),
                              "texto": " ".join(texto(c.get("description")))} for c in cols}
    home = get("/")
    tema = re.search(r"Shopify\.theme = (\{[^}]*\})", home)
    desc = re.search(r'name="description" content="([^"]*)"', home)
    tit = re.search(r"<title>\s*([^<]*)", home)
    cores = sorted(set(re.findall(r"(--color-[a-z-]+): ?([0-9, ]+);", home)))
    imgs = sorted(set(arquivo_img(s) for s in re.findall(r'//hellcatjewels\.com/cdn/shop/files/[^"\s,]+', home)))
    pag = {"inicio": {
        "titulo": html.unescape(tit.group(1).strip()) if tit else "",
        "descricao": html.unescape(desc.group(1)) if desc else "",
        "tema": json.loads(tema.group(1)).get("name") if tema else "",
        "textos": texto(home),
        "fotos": imgs,
        "cores": [f"{a}: {b}" for a, b in cores],
    }}
    for nome, path in [("frete", "/policies/shipping-policy"), ("devolucao", "/policies/refund-policy")]:
        try:
            pag[nome] = {"textos": texto(re.sub(r"(?s).*?<main", "<main", get(path), count=1))}
        except Exception as e:
            pag[nome] = {"erro": str(e)}
    try:
        oferta = carrinho([p["variants"][0]["id"] for p in prods if p["variants"][0].get("available")])
    except Exception as e:
        oferta = {"erro": str(e)}
    return {"oferta_carrinho": oferta, "data": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
            "produtos": produtos, "colecoes": colecoes, "paginas": pag}


def usd(v):
    return "sem preço" if v in (None, "") else "US$" + f"{float(v):.2f}".replace(".", ",")


def diff(a, b):
    m = []
    pa, pb = a["produtos"], b["produtos"]
    for h in sorted(set(pb) - set(pa)):
        p = pb[h]
        preco = next(iter(p["variantes"].values()), {}).get("preco")
        m.append(f"Produto novo: {p['titulo']} ({usd(preco)})")
    for h in sorted(set(pa) - set(pb)):
        m.append(f"Produto saiu do site: {pa[h]['titulo']}")
    for h in sorted(set(pa) & set(pb)):
        x, y = pa[h], pb[h]
        nome = y["titulo"]
        if x["titulo"] != y["titulo"]:
            m.append(f"Nome mudou: \"{x['titulo']}\" virou \"{y['titulo']}\"")
        for vt in sorted(set(x["variantes"]) | set(y["variantes"])):
            vx, vy = x["variantes"].get(vt), y["variantes"].get(vt)
            rot = nome if vt == "Default Title" else f"{nome} ({vt})"
            if vx and not vy:
                m.append(f"Opção removida: {rot}"); continue
            if vy and not vx:
                m.append(f"Opção nova: {rot} {usd(vy['preco'])}"); continue
            if vx["preco"] != vy["preco"]:
                m.append(f"Preço do {rot}: {usd(vx['preco'])} para {usd(vy['preco'])}")
            if (vx["de"] or None) != (vy["de"] or None):
                m.append(f"Preço riscado (\"de\") do {rot}: {usd(vx['de'])} para {usd(vy['de'])}")
            if vx["disponivel"] != vy["disponivel"]:
                m.append(f"{rot}: {'voltou ao estoque' if vy['disponivel'] else 'ficou esgotado'}")
        if x["fotos"] != y["fotos"]:
            add = [f for f in y["fotos"] if f not in x["fotos"]]
            rem = [f for f in x["fotos"] if f not in y["fotos"]]
            if add or rem:
                m.append(f"Fotos do {nome}: {len(x['fotos'])} para {len(y['fotos'])} ({len(add)} nova(s), {len(rem)} removida(s))")
            else:
                m.append(f"Fotos do {nome}: mudou a ordem (a 1ª foto agora é {y['fotos'][0]})")
        if x["texto"] != y["texto"]:
            m.append(f"Descrição do {nome} foi reescrita")
        if x["tags"] != y["tags"] or x["tipo"] != y["tipo"]:
            m.append(f"Tags/categoria do {nome} mudaram")
    ca, cb = a["colecoes"], b["colecoes"]
    for h in sorted(set(cb) - set(ca)):
        m.append(f"Coleção nova: {cb[h]['titulo']}")
    for h in sorted(set(ca) - set(cb)):
        m.append(f"Coleção removida: {ca[h]['titulo']}")
    for h in sorted(set(ca) & set(cb)):
        if ca[h]["titulo"] != cb[h]["titulo"]:
            m.append(f"Coleção renomeada: {ca[h]['titulo']} para {cb[h]['titulo']}")
        elif ca[h]["qtd"] != cb[h]["qtd"]:
            m.append(f"Coleção {cb[h]['titulo']}: {ca[h]['qtd']} para {cb[h]['qtd']} produtos")
        if ca[h]["texto"] != cb[h]["texto"]:
            m.append(f"Texto da coleção {cb[h]['titulo']} mudou")
    oa, ob = a.get("oferta_carrinho", {}), b.get("oferta_carrinho", {})
    for n in ("1", "3", "5"):
        x, y = oa.get(n), ob.get(n)
        if x and y and (x["total"] != y["total"] or x["ofertas"] != y["ofertas"]):
            m.append(f"Oferta no carrinho, {n} anel(éis): {usd(x['total'])} para {usd(y['total'])}"
                     + (f" ({', '.join(y['ofertas'])})" if y["ofertas"] else ""))
    if "erro" in ob and "erro" not in oa:
        m.append("Não consegui testar o carrinho hoje")
    ia, ib = a["paginas"]["inicio"], b["paginas"]["inicio"]
    if ia["titulo"] != ib["titulo"]:
        m.append(f"Título do site: \"{ia['titulo']}\" para \"{ib['titulo']}\"")
    if ia["descricao"] != ib["descricao"]:
        m.append(f"Descrição do Google mudou para: \"{ib['descricao']}\"")
    if ia["tema"] != ib["tema"]:
        m.append(f"Tema da loja trocado: {ia['tema']} para {ib['tema']}")
    if ia["cores"] != ib["cores"]:
        m.append("Cores do site (branding) mudaram")
    fa, fb = set(ia["fotos"]), set(ib["fotos"])
    if fa != fb:
        novas, saiu = sorted(fb - fa), sorted(fa - fb)
        m.append("Imagens da página inicial: " + ", ".join(
            ([f"novas: {', '.join(novas[:4])}"] if novas else []) + ([f"saíram: {', '.join(saiu[:4])}"] if saiu else [])))
    for nome, rot in [("inicio", "página inicial"), ("frete", "política de frete"), ("devolucao", "política de devolução")]:
        ta, tb = a["paginas"].get(nome, {}).get("textos", []), b["paginas"].get(nome, {}).get("textos", [])
        novos = [t for t in tb if t not in ta and not re.fullmatch(r"[\d$.,\s A-Z]{1,12}", t)]
        sairam = [t for t in ta if t not in tb and not re.fullmatch(r"[\d$.,\s A-Z]{1,12}", t)]
        for t in novos[:5]:
            m.append(f"Texto novo na {rot}: \"{t[:120]}\"")
        for t in sairam[:5]:
            m.append(f"Texto removido da {rot}: \"{t[:120]}\"")
        if len(novos) > 5 or len(sairam) > 5:
            m.append(f"(e mais {max(len(novos)-5,0)+max(len(sairam)-5,0)} mudança(s) de texto na {rot})")
    return m


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "diff":
        a, b = (json.load(open(f)) for f in sys.argv[2:4])
        print("\n".join(diff(a, b)) or "Nada mudou.")
        return
    os.makedirs(PASTA, exist_ok=True)
    antes = sorted(glob.glob(os.path.join(PASTA, "*.json")))
    s = snapshot()
    hoje = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    destino = os.path.join(PASTA, hoje + ".json")
    antes = [f for f in antes if f != destino]
    json.dump(s, open(destino, "w"), ensure_ascii=False, indent=1, sort_keys=True)
    if not antes:
        print(f"Primeira foto salva ({len(s['produtos'])} produtos). Sem comparação ainda.")
        return
    mud = diff(json.load(open(antes[-1])), s)
    print(f"Comparado com {os.path.basename(antes[-1])[:10]}:")
    print("\n".join(mud) or "Nada mudou.")


if __name__ == "__main__":
    main()
