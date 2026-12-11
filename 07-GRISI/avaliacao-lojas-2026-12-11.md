# Avaliação das lojas de referência · 11/12/2026

Escopo: 5 lojas enviadas pelo Guilherme (BR/EUA) + as 29 lojas não descartadas da lista do Grisi (Top 10, Reavaliação, Possibilidades, Reservas, Perfiladas). As 29 "descartadas" ficaram só como referência, sem nova leitura.

**Como foi coletado:** leitura da página inicial de cada loja em 11/12/2026 (algumas vieram de cópia em cache do mesmo dia). Os domínios das lojas são bloqueados na rede deste container, então `shopify_loja.py` (products.json, apps, % de preço riscado) **não rodou**; e sem token da Meta, **não há contagem de anúncios ativos** (o critério 50–100/50–200 do Grisi/BaseX fica em aberto). Por isso toda nota abaixo tem **confiança baixa** e é triagem, não veredito. Período de Black Friday/Natal: as ofertas vistas podem ser sazonais.

Regras usadas: [[../ferramentas/minerador/contexto/criterios-loja]] e [[../00-MANUAL/12-mineracao-propria]]. Economia: produto+frete ≤ 35% do ticket do pedido (regra BaseX, ver planilha `precificacao/calculadora-precificacao-basex.xlsx`).

## 1. Resumo: o que a lista ensina
1. **Joias dominam o Top 10** (Omega, Artemis, Project Oblivion, Bailey, Vielring, HeWear = 6 de 10). O segundo grupo é **óculos de sol** (Phantom, BLANK, Ceryon, e a Blox no Brasil). Isso confirma a direção do projeto [[../06-MARCA/projetos/gotico-romantico/brief]].
2. **BOGO é o padrão**, e as melhores lojas fazem **escada**: Omega (compra 2 paga 1, 4 paga 2, 6 paga 3), Ignovys (1+1 e 2+3), HellCat (1→2 grátis, 2→3 grátis). Desconto aplicado **automático no carrinho**, "mix & match".
3. **Ticket €39–89** por item, dentro do preço mediano 49–79 do filtro.
4. **Confiança padrão:** selo de nota com contagem (4,7–4,8 de 700–2.300 avaliações), garantia de 30 dias, garantia vitalícia em joia, frete grátis mundial.
5. **Saturação no nosso nicho:** Artemis Jewels já vende **anéis góticos "Buy 1 Get 3 Free" a US$49,90** e a HellCat faz 1→2 a US$29,90. O ângulo "romântico" do brief é obrigatório para diferenciar.
6. **Riscos repetidos (UE):** contador que reinicia (Satyn), "low stock/ending soon" (Bailey), preço riscado sem histórico de 30 dias (Omnibus), alegações de saúde (Excellent21, Orykas, Vitalba, Ceryon), "hipoalergênico/à prova d'água" em joia sem laudo. Ver skill `compliance-ue`.

## 2. Melhores candidatas (para raio-X)
| # | Loja | Por quê | Próximo passo |
|---|---|---|---|
| 1 | **Artemis Jewels** (artemis-jewels.com) | Concorrente direto: anéis góticos, ~97 produtos, 1→3 grátis a US$49,90, 6 idiomas. Sem nota visível. | Raio-X completo e mapa de diferenciação contra o brief |
| 2 | **Omega Amsterdam** (omega-amsterdam.com) | Melhor modelo de escada de oferta; aço 316L; ~281 produtos; 4,8/200+; €49–59 | Raio-X; estudar escada 2/4/6 e material 316L (menos devolução) |
| 3 | **Project Oblivion** (projectoblivion.com) | Joia de aço "statement/futurista", compra 2 leva 2, ~124 peças, 4,8 de 1.500+ | Raio-X; estética vizinha do sombrio |
| 4 | Phantom Eyewear / BLANK | Óculos BOGO €47–87 e €69, 2.327 e 1.408 avaliações | Reserva se quisermos 2º nicho |
| 5 | Ignovys | Pulseiras Apple Watch 1+1 e 2+3, custo unitário baixo | Reserva (nicho diferente, ótima economia) |

Regra do curso: máx. 10 lojas → 3 vão ao raio-X. As 3 sugeridas são 1, 2 e 3.

## 3. Tabela por loja
Legenda: nota 0–10 (triagem, confiança baixa em todas). Custo máx. = 35% do menor ticket do pedido ÷ unidades.

### Lojas enviadas pelo Guilherme
| Loja | Nicho | Oferta | Preço | Confiança/marca | Nota | Leitura |
|---|---|---|---|---|---|---|
| HellCat Jewels (EUA) | Anéis góticos | 1→2 grátis, 2→3 grátis, auto no carrinho | US$29,90/anel | 41 anéis, 5 coleções, frete grátis, 30 dias, ajustável; sem nota | 7 | Já estudada em [[../06-MARCA/referencias/hellcatjewels/raio-x]]. Custo máx. ≈ US$3,49/anel com frete: apertado |
| Milano Cupertino (BR) | Joia masculina prata 925/ouro 18k | Brinde por faixa de carrinho (R$500/1.000/1.500/2.000), preço riscado | R$300–8.247 | Garantia vitalícia, "feito à mão" | — | Marca premium, não é drop. Referência de **escada de brinde por valor** e posicionamento |
| Blox (BR) | Óculos de sol/grau | "2º óculos por R$12", cashback 20%, combos casal | R$179 (de R$299) | 500 mil óculos, 6 anos, troca 7 dias | — | Prova de que BOGO de óculos funciona no Brasil. Referência de oferta |
| Vista Marini (BR) | Calçado couro/camurça | "O par + 3 presentes" (Natal) | não exibido | CNPJ, apps iOS/Android | — | Marca; referência de **brinde em vez de desconto** e storytelling (Amalfi) |
| Halo (BR) | Anel/pulseira inteligente | Nenhuma (só garantia estendida R$27) | não exibido | Logos de mídia (um link marcado "patrocinado"), 21 mi noites | — | Marca tech; referência de branding minimalista, não de oferta |

### Top 10 do Grisi
| Loja | Nicho | Oferta | Preço | Confiança | Nota | Leitura |
|---|---|---|---|---|---|---|
| Omega Amsterdam | Joia aço 316L unissex | BOGO + escada 2/4/6 paga metade, brinde | €49–59 (de €69–89) | 4,8/200+, vitalícia, devolução grátis, ~281 produtos | 8 | Top candidata. Custo máx. ≈ €8,6/peça |
| HeWear | Pulseira masculina | "1+1" em 2 coleções (não explicado) | €49,95–69,99 | 4,7/700+, 14 dias, KvK, ~20 produtos, NL/BE | 7 | Nicho estreito bem feito. Oferta mal explicada |
| Artemis Jewelry | Anéis góticos/fantasia | 1→3 grátis; "75% off set de 4" | US$49,90 (de US$70) | ~97 produtos, 6 idiomas, sem nota | 8 | Concorrente direto. Custo máx. ≈ US$4,37/anel |
| Ignovys | Pulseira Apple Watch e acessórios | 1+1, 2+3, mix & match | US$7,95–79,99 | 30 dias, notas por produto | 7 | Economia ótima; nicho fora do nosso |
| Satyn (FR) | Gorro/boné forrado de cetim | Até -70%, brinde no carrinho | €29–89 | "100 mil clientes", 177 reviews no carro-chefe | 5 | **Contador reinicia de hora em hora** (urgência falsa) |
| Project Oblivion (AU) | Joia aço statement | Compra 2 leva 2, auto | A$39–77 | 4,8/1.500+, ~124 peças | 8 | Top candidata. Alegação "inquebrável" |
| Bailey Amsterdam | Joia feminina à prova d'água | BOGO, até -70%, bundles | €39–79 | 4,7/2.129, 30 dias, vitalícia | 7 | "Low stock/ending soon" e claims de água: risco UE |
| Get2Pack (ES) | Sacos a vácuo de viagem | Brinde de Natal, add-ons | ~€29,90 add-on | Trustpilot 4,9/383, 100 dias | 6 | 3 produtos: loja de produto, não de coleção |
| Notes from the Villa | Camisetas/moletons | Compra 2 leva 1 (mais barato grátis) | não exibido | "4,8 de 50 mil" (não verificado), 14 dias | 5 | Imagens de review geradas por IA (rotuladas); envio de fora da UE com IVA na entrega |
| Vielring (DE) | Anéis anti-stress | "3 für 2", mystery box | €5,90–69,90 | 4,89, 30 dias, ~138 produtos | 7 | Bom exemplo DE; claim "anti-stress/hipoalergênico" |

### Em reavaliação
| Loja | Nicho | Oferta | Preço | Nota | Leitura |
|---|---|---|---|---|---|
| Rogue + Wolf (UK) | Botas/roupa bruxa-gótica | BOGO em calçado | £135–145 bota | 6 | Público gótico grande; calçado tem devolução alta e ticket alto |
| Dahlia beauty (NL) | Modeladora 45+ | 1+2 grátis, 5 leva paga 2 | €39,95–79,90 | 6 | Oferta forte, só ~9 produtos (falha ≥20) |
| Sylelsa (SE) | Sutiã/saco de lavanderia | Compra 3 leva 3 "só esta semana" | 89 kr | 3 | Catálogo mínimo, urgência textual |
| Rullat (SE) | Utensílios de cozinha | Promoção simples, doação 10% | 99–499 kr | 4 | "4,9 de 24.642" sem pack: não é oferta |
| Bellutia (FR) | Roupa masculina | Packs de 6, brinde por quantidade | €12,64–119,90 | 4 | Contador zerado, "1 em 20 reembolsado" sem explicação |

### Possibilidades
| Loja | Nicho | Oferta | Preço | Nota | Leitura |
|---|---|---|---|---|---|
| Excellent21 (NL) | Legging anticelulite/beleza | 1+1, 2+2 + brinde | €24,98–99,95 | 4 | 4,2/292; claims de celulite: risco |
| Ceryon (ES) | Óculos luz azul | 2x1, packs | €89/par | 5 | Claims de sono; contador em pop-up |
| Accent Culture (EUA) | Joia madrinha/daminha | BOGO | US$12,99–29,99 | 5 | Ticket baixo demais para pack com anúncio |
| Phantom Eyewear (NL) | Óculos de sol | BOGO até 12 pares, brinde | €47–87 | 7 | 4,7/2.327, ~70 produtos. Custo máx. ≈ €8,2/par |
| Oliwiko (PL) | ? | ? | ? | — | Site não respondeu à leitura |
| BLANK. Sunglasses | Óculos de sol | Originals 1+1, Premium até -60% | €69 / €99 | 7 | Trustpilot 4,7/1.408 |
| Nordisk Filt (SE) | Mantas e tricô | "Dubbelt upp på köpet" | 599–899 kr | 5 | Nicho casa/inverno; sazonal |

### Reservas e perfiladas
| Loja | Nicho | Oferta | Preço | Nota | Leitura |
|---|---|---|---|---|---|
| MyArt | Kits de artesanato (EUA) | 40% na 1ª compra | US$27,90+ | 5 | 4,9/2.697; sem pack |
| Beaumont Voss | Vestido/conjunto/base | Só contador 24h | não exibido | 2 | 3 produtos, contador sem oferta |
| Beltisse (DE) | Cinto feminino sem furo | 2+1, 3+2, até -55% | €44,95 | 6 | Nicho estreito, 180 reviews, "Nº1 da DE" não verificado |
| Vitalba (ES) | Escalfador de ovo (1 produto) | 2x1, -50%, contador 24h | €24,90 | 2 | Claim de colesterol, logos de imprensa não verificados |
| Dezizo (NL) | Gadgets gerais | Até -50% | €39,95–59,95 | 2 | Loja genérica |
| Orykas (FR) | Cueca de incontinência | 2+2, contador meia-noite | €29,90–49,90 | 4 | "Sem toxinas" absoluto |
| Revine PT | Loja geral (520 itens), COD | Só % | €9,99–31,99 | 2 | Loja genérica, sem oferta pack |

## 4. Lacunas e o que um humano deve olhar
1. **Contagem de anúncios ativos** de Artemis, Omega e Project Oblivion na Meta Ad Library (filtro 50–100/50–200). Precisa do token (`meta_adlib.py`) ou olhar manual no Mac.
2. **Preço efetivo no carrinho** das 3 candidatas (adicionar 2–4 itens e ver o total), e rodar `shopify_loja.py` no Mac para preço mediano, apps e nº real de produtos.
3. **Artemis × nosso brief:** confirmar se o ângulo romântico (rosa, renda, mariposa, luto) já está ocupado por ela; se sim, ajustar o brief antes de cotar fornecedor.

Inferências marcadas: "loja de produto vs coleção", "marca vs drop", sazonalidade da oferta e todas as notas são leituras nossas, não dados.
