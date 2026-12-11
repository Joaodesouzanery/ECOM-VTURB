# Critérios para avaliar loja/oferta (pacote de contexto para o Claude)

Fontes: BaseX (skills 136, 137, 82, 86), ECOM, mentoria Grisi (relato), manual 05/10/18. Valores do manual; o que veio da mentoria está marcado **(Grisi)**.

## 1. Sinal de demanda
- Anúncios ativos: **50–100 (Grisi) e 50–200 (BaseX 136) = faixa de loja; >500 = sinal de nicho consolidado**. Também: preço mediano 49–79, coleção ≥20 produtos, oferta com contexto. Registrar a contagem e a data.
- Dias no ar do anúncio mais antigo (quanto mais, mais provável que dê lucro). Nº de criativos diferentes.
- Países alcançados (a Ad Library só mostra o que alcançou a UE/UK sem token especial; ver `00-MANUAL/lacunas/meta-apis.md`).

## 2. Oferta (minerar oferta, não produto)
- Mecânica: pack (3 por preço único), buy X get Y, bundle, tamanho único, brinde.
- Preço do pack e preço implícito por unidade.
- Saturação: quantas lojas usam a mesma mecânica? Se muitas, diferenciar (mecânica, garantia, embalagem, marca).
- Honestidade: "free" só se o preço total estiver claro. Sem urgência falsa.

## 3. Economia (checar sempre)
- Ticket × 30% anúncio (CPA ideal 25–30%) + taxas + custo (≤35%) + margem ≥25%. Frete embutido no custo.
- Taxa do gateway: usar 10% até confirmar em fonte oficial (a mentoria cita 6% + US$0,30, não verificado).
- Devolução: estimar 5–6% e rodar `ferramentas/simula_devolucoes.py`.

## 4. Site e funil
- Tema/loja: velocidade, mobile, páginas de confiança (reviews, returns, shipping, tamanho), checkout, apps detectados.
- Funil esperado: ATC 10–30% das sessões; initiate checkout 30–60% do ATC **(Grisi)**.

## 5. Marca
- Marca de nicho com identidade própria? Nome, símbolo, paleta, tom. Instagram: seguidores e posts como vitrine, destaques (Reviews, Returns, Shipping).
- É cópia de outra? Marcar risco de marca registrada/direitos de imagem.

## 6. Riscos
- Claims proibidos, reviews falsos, urgência falsa, material protegido, restrições do produto (joias: liga/níquel/chumbo), alfândega/IVA (UE, EUA), devolução.
