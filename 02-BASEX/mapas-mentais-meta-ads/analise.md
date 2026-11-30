# Mapas mentais de Meta Ads – análise tática

Resumo operacional do que a aula ensina, com as regras numéricas e as árvores de decisão. Fonte: [transcricao.md](transcricao.md) (44 prints). Complementa [[Bid Cap Sem Mistério (Copy)]], [[Bloco 09 - Aula 1 - Funil de Vendas]] e [[Bloco 09 - Aula 2 - Setup do Meta Ads]].

## Visão em uma frase
**Primeiro monta e aquece a conta, depois testa criativos em "campanhas gaveta", só então otimiza o funil e, quando o funil está 100%, escala** (conservadora, agressiva, bid cap ou cost cap), sempre medindo contra o **CPA máximo** (o ponto de empate).

```mermaid
flowchart TD
    A[Estrutura: Perfil → BM → Página + Instagram → Conta de anúncios<br/>fuso Europa · BRL · pixel individual por loja] --> B[Aquecimento 10 dias<br/>R$ ≈150 · 7 dias sem vendas]
    B --> C[Testes: campanhas gaveta<br/>imagens CBO 1-1-5 R$100/4 dias · vídeos ABO 1-3-1 R$20]
    C --> D{Vendeu?}
    D -- Não --> E[Pausa conjunto · mata anúncio ruim · nova estrutura de criativos]
    D -- Sim, ≥3 vendas com margem --> F[Aumenta 20 em 20%<br/>≥5 vendas: duplica 3×]
    E --> G[Otimiza o funil CRO: conversão 1–2% · ATC 10–20% · 5 checkouts a cada 15 carrinhos]
    G --> C
    F --> H{Funil 100%?}
    H -- Não --> G
    H -- Sim --> I[Escala: conservadora · agressiva · CBO · duplicação ABO · bid cap · cost cap]
    I --> J[Lateraliza: países EN → FR/ES/DE · lojas · ofertas · criativos]
```

## 1. Aquecimento (tabela de orçamento)
| Item | Regra |
|---|---|
| Duração | 10 dias (7 sem campanha de vendas) |
| Reconhecimento | ABO 1-1-5, 5 imagens estilo Instagram, sem CTA/preço/destino; R$10 (dias 1–3), R$6 (dias 4–10) |
| Tráfego | ABO 1-1-5, 3 imagens + 2 vídeos, destino home page, sem preço; R$15 (dias 4–7), R$6 (dias 8–10) |
| Custo total | ≈ **R$ 150** |
| Objetivo | mostrar Instagram/site ao Meta, "bom pagador", métricas por país, baixar o **CPM** |

## 2. Números que decidem (metas e alarmes)
| Métrica | Meta / regra |
|---|---|
| Taxa de conversão do site | **1–2%** |
| Add to cart | **10–20%** (média 15%) |
| Checkouts | ≥ **5** a cada **15** carrinhos (senão o problema é o carrinho) |
| Vendas | 10–20 carrinhos → 5–8 checkouts → **1–2 vendas** (senão o problema é o checkout) |
| CPA ideal | **30–35% do ticket** (≈ 30% de lucro) |
| CPA máximo | o valor do **empate** (ver Bid Cap e Precificação) |
| CPM | CPM "na lua" (250+) → conferir aquecimento; se o aquecimento foi 100%, trocar BM/CA/pixel |
| CPC dos vídeos | matar criativo com CPC **> R$5** |
| Teste de imagens | R$100 CBO, 4 dias, matando só o que gasta muito com métrica ruim |

## 3. Árvores de decisão
### Campanha teste
```mermaid
flowchart LR
    T[Campanha teste] --> V[Vendeu]
    T --> N[Não vendeu]
    V --> V1[+20% em 20% · duplicar 3–5× a ½ CPA ideal · países semelhantes · isolar países]
    V1 --> V2[Vendeu de novo: aumentar · duplicar melhores 7 dias em CBO · novos criativos · lateralizar idiomas]
    V1 --> V3[Não vendeu: diminuir · novos criativos]
    N --> N1[Diminuir/matar conjunto · otimizar funil · novos criativos]
    N1 --> N2[Vendeu: manter orçamento + novos criativos]
    N1 --> N3[Não vendeu: diminuir e matar]
```

### Escala conservadora × agressiva
| Cenário | Ação |
|---|---|
| CPA 7 dias < CPA máx | lucro → **+20% até 3× por semana** |
| CPA 7 dias > CPA máx | prejuízo → **−10% até 3× por semana** |
| Vendeu ≥3, CPA bem abaixo do máx | +50% ou dobrar (se piorar 2–3 dias, voltar) |
| Vendeu >10 | duplicar conjunto numa campanha de duplicação (3×/5×/10×) |
| Melhores da semana | CBO 1-5-X com **R$500** |
| CPA abaixo/próximo do máx | esperar 2–3 dias → +20% da verba; estourou → voltar |
| CPA muito acima do máx | provavelmente é a estrutura |
| Sempre | testar novos anúncios toda semana; analisar **3, 7 e 14 dias** |

### Tipos de campanha de escala
| Tipo | Como |
|---|---|
| **CBO escala** | 1-1-X com todos os criativos validados; orçamento maior que o CPA (ex.: R$1–2k); lucro → +2×; prejuízo → desliga anúncios fracos |
| **Duplicação ABO** | conjuntos com >5 vendas no lucro → duplicar em ABO a **50–100% do CPA ideal**; +20% em 20%; a cada 5–10 vendas duplicar de novo; prejuízo → matar |
| **Bid cap** | orçamento alto (ex. 50k); limite = CPA máx −20% / CPA máx / CPA máx +20%; muitos criativos, 4–10 anúncios por conjunto; ajustar BID R$10–20 |
| **Cost cap** | orçamento menor que o bid (ex. 5k); meta = CPA ideal + 10/20% |

## 4. Lateralização (escala horizontal)
- **Criativos/formatos/idiomas:** validou em inglês → criar o mesmo anúncio em alemão, francês, espanhol (e a página no idioma, buscando conversão).
- **Ofertas:** mesmo produto (outras páginas, dores, personas) e produtos novos.
- **Países:** isolar e testar semelhantes (EUA, Canadá, Austrália, Nova Zelândia); worldwide e excluir países ruins.
- **Lojas diferentes.**

## 5. "Mexer o doce" (CRO) – checklist
UX sem bugs e rápido · home/coleções/PDP/carrinho/checkout organizados · meios de pagamento e logística · redes sociais em dia · gatilhos (urgência, escassez, prova social, autoridade, reciprocidade, segurança, pertencimento) · ofertas (lançamento, cupom, desconto progressivo 20/30/40%, sazonal, frete grátis, brinde) · ferramentas (Clarity, Koala Spector, Brandsearch, Upsell/ReConvert, Upcart/Katching Cart/Bundle).

## 6. Onde o curso diz para usar o Claude
- Calcular **CPA ideal/máx, AddToCart e Checkout ideais e máximos** ("use essa skill do Claude").
- **Consultor do negócio**: analisar métricas e decidir ajustes.
- **Skill para criar descrições** de anúncio; análise com Clarity/Claude.

## 7. Dúvidas e lacunas
- O **Fluxograma de otimização** completo está no Miro (link no mapa) e no arquivo pendente `MIRO DESING.pdf`.
- O "estudo de caso de aluno" (Google Docs) não está disponível aqui.
- Alguns valores do mapa de escala estão em R$, mas o curso opera em € (conferir câmbio de referência 1 € = R$ 6,20 do Bid Cap).
- A lista "próximos passos escala" cita 3 criativos "em espanhol" para a Alemanha (provavelmente erro de digitação: alemão).
