# Processos, papéis e skills do time de 3 (versão 2, 18/12/2026)

**Conclusão primeiro:** a versão 1 (`divisao-de-tarefas-time-de-3.md`) tinha 3 papéis com poucas etapas e deixava as tarefas "lentas" (imposto, legal, contador) acumuladas numa pessoa só. Esta versão (1) lista **todas as etapas da operação com a frequência de cada uma**, (2) distribui as tarefas lentas em partes iguais, uma "pasta lenta" por pessoa, (3) mostra **qual skill já cobre cada etapa e qual skill falta criar**, e (4) detalha **Meta Ads** (o que fazer, o que analisar, quais métricas, como decidir). É proposta para você aprovar. Onde uso número de curso, a fonte está indicada; o que não é do repositório fica marcado **[verificar]**.

## 1. Como eu li o que já fazemos
Hoje o repositório cobre: pesquisa de oferta e concorrente (`07-GRISI`, minerador), marca e loja (`06-MARCA`, molde, seções), criativos com IA (cap. 30), números (caps. 5, 26, 29, 32), fornecedor (`cotacao-fornecedor`), suporte (`suporte-cliente`, cap. 18), compliance (`compliance-ue`) e erros (`registro-de-erros`). O que **ainda não tem rotina escrita** (e por isso o time de 3 parecia ter poucos processos): leitura diária de Meta, relatório e alertas, operação diária de pedidos/rastreio, conciliação financeira e imposto, checagem de saúde da conta/pagamento, banco de criativos com ciclo de vida, calendário de conteúdo e a revisão semanal. As etapas abaixo preenchem esses buracos.

## 2. Frequência das etapas (a chave para equilibrar)
- **D** diária (≤ 30 min cada) · **S** semanal · **M** mensal · **E** por evento (acontece quando algo dispara) · **U** setup único.
- Ninguém deve ter mais de ~3 etapas **D**. Etapas **S/M/E/U** entram num calendário rotativo (seção 6) para que a carga não pese no mesmo dia nem na mesma pessoa.

## 3. Papéis rebalanceados
| Papel | Em uma frase | Carga diária | "Pasta lenta" (tarefas não diárias) |
|---|---|---|---|
| **A. Tráfego e dados** | Lê o número e diz o que cortar, manter ou escalar | Meta Ads, funil, relatório | **Financeiro e impostos**: DRE, conciliação de repasses, break-even, contador (IVA/OSS, imposto por país, LLC) |
| **B. Criativos, oferta e marca** | Produz o que sobe e mede o que funciona | Criativos, oferta, Instagram | **Compliance de conteúdo e propriedade**: claims, direitos de imagem, avaliações reais, políticas de anúncios, termos e políticas da loja (texto) |
| **C. Operação e cliente** | Pedido sai, cliente é atendido, fornecedor entrega | Pedidos, rastreio, suporte, checkout | **Fornecedores, logística e contas**: Ella e cotações, alfândega/DDP, gateway e Shopify Payments, Meta Business/domínio, backups |
Assim, cada pessoa tem uma pasta lenta de tamanho parecido, ligada ao que já faz no dia a dia (dados → dinheiro; conteúdo → legal do conteúdo; operação → fornecedor e contas). Imposto e legal **deixam de ser de uma pessoa só**.

## 4. Etapas por pessoa (com skill existente e skill sugerida)
Legenda de skill: ✅ existe (`.claude/skills/`) · 🆕 sugerida (criar só após aprovar) · ➕ existe mas precisa ser ampliada.

### Papel A: Tráfego e dados
| # | Etapa | Freq. | Como fazer (resumo) | Entrega | Skill |
|---|---|---|---|---|---|
| A1 | **Meta Ads: leitura e decisão diária** | D | Seção 5 deste arquivo | Relatório do dia + decisão (cortar/manter/escalar) | ✅ `analista-metricas-meta` ➕ + 🆕 `meta-ads-diario` |
| A2 | Funil e saúde do site | D | Sessões → carrinho → checkout → compra por país e dispositivo; compra de teste semanal | Linha no relatório | ➕ `analista-metricas-meta`; 🆕 `auditoria-funil` (checklist do diagnóstico da HellCAT) |
| A3 | Atribuição (UTM, pixel, CAPI) | U + S | `utm_content={{ad.name}}` em todo anúncio; conferir eventos e deduplicação | Anúncios com UTM, eventos ok | 🆕 `rastreio-pixel-capi` |
| A4 | **Lucro por anúncio** | D/S | `lucro_por_anuncio.py` com insights + pedidos | Tabela lucro/hook/fadiga/teto | ✅ cap. 29/31 (script); 🆕 skill `lucro-por-anuncio` (rodar e interpretar) |
| A5 | Teste de países e formato de campanha | S | Comparar CPA real × CPA máximo por país; acompanhar o formato novo do Grisi | Ranking de países | 🆕 `teste-de-paises` |
| A6 | Break-even e caixa | S | `ponto_equilibrio.py`; mix 3 × 5 anéis | Planilha atualizada | ✅ cap. 32 (script); ➕ `operacao-consulta` |
| A7 | Alinhamento com os mentores (campanha) | S/E | Levar a proposta de corte/escala; nunca mexer sem alinhar | Decisão registrada | — |
| A8 | **Financeiro e impostos** (pasta lenta) | M/E | DRE mensal; conciliar Shopify Payments × banco; imposto por país com o contador | DRE, pendências do contador | 🆕 `financeiro-dre` |
| A9 | Revisão semanal 80/20 (condução) | S | Ler `registro-de-erros`, ver o 20% que causa 80% | Lista de ações | ✅ `registro-de-erros` |

### Papel B: Criativos, oferta e marca
| # | Etapa | Freq. | Como fazer (resumo) | Entrega | Skill |
|---|---|---|---|---|---|
| B1 | **Planejar o lote de criativos** | S | Ângulos, 10 ganchos por ângulo, Hook/Body/CTA (cap. 30) | Briefing do lote | ✅ `criativos-ia` |
| B2 | Produzir (imagem/vídeo/voz) | D | Claude + Magnific; validar fidelidade do produto; nome `ADS###-OFERTA-ANGULO-FORMATO` | Criativos prontos | ✅ `criativos-ia`, `guia-de-estilo` |
| B3 | **Subir e organizar** | S | Subir em teste (1-1-10 CBO hoje), registrar no banco de criativos | Linha por criativo | 🆕 `banco-de-criativos` (ciclo de vida: teste → vencedor → fadiga → aposentado) |
| B4 | Aprender com o vencedor | S | Variações do que vendeu (ângulo, gancho, formato) | Novo lote derivado | ➕ `criativos-ia` |
| B5 | Pesquisa de concorrente e oferta | S | Ad Library, catálogo de ofertas, raio-x | Ofertas novas no catálogo | ✅ `extrair-anuncios-concorrente`, `analisa-loja-oferta`, `ofertas`, `grisi-conhecimento` |
| B6 | Oferta e preço (teste) | E/S | Buy 1 Get 2 × Buy 2 Get 3 pré-selecionado; preço efetivo claro | Hipótese + métrica | ✅ `ofertas` |
| B7 | Página e copy da loja | S/E | Seções, hero, selo de card, faixa de confiança | Mudanças em rascunho de tema | ✅ `padrao-de-loja`; 🆕 `copy-de-pagina` |
| B8 | Instagram | D/S | Calendário, grade, destaques, UGC "Worn by the pack" | Posts agendados | 🆕 `instagram-calendario` |
| B9 | **Compliance de conteúdo** (pasta lenta) | S/E | Claims, direitos de imagem, avaliações **reais**, rótulo de IA, parceria paga; revisão de cada lote antes de subir | Checklist aprovado | ✅ `compliance-ue` ➕ (incluir FTC/EUA) + 🆕 `direitos-e-avaliacoes` |
| B10 | Parcerias de conteúdo real | M/E | Só depois de validar imagem (`00-MANUAL/33`) | Piloto opcional | — |

### Papel C: Operação e cliente
| # | Etapa | Freq. | Como fazer (resumo) | Entrega | Skill |
|---|---|---|---|---|---|
| C1 | **Pedidos: processar e pagar no fornecedor** | D | Pelo app da Ella (ou DSers); conferir endereço, variante, preço | Pedido enviado e anotado | 🆕 `pedidos-e-rastreio` |
| C2 | **Rastreio e prazo** | D | Rastreio no pedido; alerta aos 4 e 8 dias; prazo informado 9–14 dias corridos | Livro de pedidos em dia | 🆕 `pedidos-e-rastreio` |
| C3 | **Suporte e WISMO** | D | Responder em até 24 h (promessa da loja); 9 templates; escada de reembolso | Caixa zerada | ✅ `suporte-cliente` ➕ + 🆕 `wismo-e-reembolso` |
| C4 | Saúde de checkout e pagamento | S | Compra de teste por país; gateway; meios de pagamento; velocidade | Checklist ok | 🆕 `checkout-saude` |
| C5 | Devolução e chargeback | E | Reembolso sem devolução quando o frete de volta compensa (cap. 18); montar prova de entrega | Disputa respondida | ✅ `suporte-cliente`; 🆕 `chargeback-defesa` |
| C6 | **Fornecedor e cotação** (pasta lenta) | M/E | Cotar Ella × outros agentes; amostra; desconto (US$4/US$6); frete por país | Tabela de cotações | ✅ `cotacao-fornecedor` ➕ |
| C7 | Alfândega, DDP e prazo por país | E | Quem paga imposto na entrega; risco de retenção; texto do prazo | Regra por país | 🆕 `alfandega-ddp` (sempre com contador/fonte oficial) |
| C8 | Contas e pagamentos | S/E | Shopify Payments, LLC, Meta Business, domínio, e-mail, backups, acessos | Lista de contas e donos | 🆕 `contas-e-acessos` |
| C9 | Catálogo (produto novo/atualizado) | E | Planilha da Ella → Shopify; regra "produto pronto" (nome, descrição, preço, foto) | Produto publicado | ✅ `padrao-de-loja`, `pesquisa-produto-nicho` |

### Compartilhado (todos)
| Etapa | Freq. | Dono da condução | Skill |
|---|---|---|---|
| Diário de 15 min | D | A | — |
| Revisão semanal 80/20 + `registro-de-erros` | S | A (rodízio) | ✅ `registro-de-erros` |
| Decisões e aprendizados (`decisoes-e-aprendizados.md`) | E | quem decidiu | — |
| Perguntas para mentores | S | C | — |
| Consulta geral ao repositório | D | todos | ✅ `operacao-consulta`, `basex-conhecimento`, `vturb-conhecimento`, `marketing-conhecimento`, `gustavo-conhecimento` |
| Playbook (F7) | M | rodízio | ✅ `processo-de-criacao` |

## 5. Meta Ads: tudo que precisa fazer e analisar (Papel A)
Fontes: `00-MANUAL/05-formulas-e-metricas`, `26-quando-as-vendas-param`, skill `analista-metricas-meta`, F6. Os limites do BaseX vêm em R$/€ e de lojas de outro mercado: **usar como ponto de partida e reajustar com os nossos números em USD**.

### 5.1 Estrutura e regras de convivência
- Hoje: **1 campanha, 1 conjunto, 10 anúncios em CBO** (relato do Grisi). Próximo: formato novo para separar grupos de países.
- Os mentores cuidam da campanha. Nós **lemos, analisamos, propomos e registramos**; só mexemos com alinhamento.
- Mudar pouco e uma coisa por vez: mudança grande de orçamento/público/evento reinicia o aprendizado (BaseX Manutenção).
- Decidir com **3 a 7 dias somados**, nunca um dia (F6). Exceção: corte de criativo que gastou o limite sem sinal.

### 5.2 Rotina diária (≈ 20–30 min)
1. **Conta saudável?** Anúncio reprovado, restrição, limite de cobrança, pagamento recusado (trava entrega).
2. **Gasto:** gasto do dia × orçamento; algum anúncio concentrando verba?
3. **Funil do dia e dos últimos 3–7 dias:** CPM → CTR de link → CPC → cliques × sessões → carrinho → checkout → compra.
4. **Por criativo:** gasto, compras, CPA vs CPA máximo e vs ideal, CTR, hook (3 s), frequência.
5. **Por país:** CPA real × CPA máximo do país (`F1-concorrentes-e-paises/frete-e-impostos-por-pais.md`).
6. **Mix de pedidos:** 3 × 5 anéis (muda o CPA máximo; desconto da fornecedora sobe a margem).
7. **Venda do anúncio × orgânica** (UTM): não misturar ao calcular CPA.
8. **Decisão e registro:** cortar / manter / escalar / pedir novo criativo, com o motivo; anotar no relatório e em `decisoes-e-aprendizados.md` se for decisão relevante.

### 5.3 Métricas e como ler (o que acompanhar)
| Métrica | O que diz | Referência do repositório (ajustar a USD) | O que fazer se ruim |
|---|---|---|---|
| **CPM** | Custo para ser visto; saturação, público, qualidade da conta | alarme em 250+ (BaseX, em R$) | Girar criativo/público; ver conta e aquecimento |
| **CTR de link** | O criativo chama o clique? | ≥ 1% (BaseX; depende do CPM) | Gancho e criativo novos |
| **CPC** | Custo do clique | BaseX: matar vídeo com CPC > R$ 5. HellCAT: ~US$0,20 (11/12) | Se alto: criativo; se baixo e sem venda: página/oferta |
| **Hook rate (3 s)** | O vídeo prende nos primeiros segundos? | hold 3 s ≥ 25% (BaseX, para vídeo) | Trocar o início do vídeo |
| **Frequência** | Fadiga | máx 2,5 em 7 dias | Novo criativo; ampliar público |
| **Cliques × sessões (connect rate)** | Perda entre anúncio e site | ≈ 80%; quebra de PageView × clique até 30% | Velocidade, link, pixel |
| **Add to cart** | A página e a oferta convencem? | 10–20% (BaseX); 10–30% (Grisi) | Preço efetivo, prova, foto, "grátis" visível |
| **Checkout iniciado** | Frete/preço final e confiança | ≥ 5 a cada 15 carrinhos; 30–60% do carrinho (Grisi) | Mostrar preço final cedo; confiança |
| **Conversão do checkout** | Pagamento funciona? | > 25% (referência) | Gateway, meios de pagamento por país, erros |
| **Conversão do site** | Resultado do funil | 1–3% (meta 1–2%); alvo da HellCAT ≈ 2,2% com CPC US$0,20 | Seguir a árvore do cap. 26 |
| **CPA real** | Quanto custa uma venda do anúncio | Ideal 25–30% do ticket; máximo = empate (cap. 32) | Acima do máximo: cortar ou corrigir funil |
| **ROAS de equilíbrio** | Retorno mínimo | 1 ÷ (1 − custo variável − margem alvo) (cap. 5) | — |
| **Lucro por anúncio** | O que realmente sobrou | cap. 29/31 | Cortar o que não paga |
| **Taxa de acerto e vida útil** | Quantos criativos vencem e por quantos dias | referência da Track Hunter (≈ 1 em 3; ≈ 20 dias): **não é verdade nossa** | Manter lote semanal |

### 5.4 Regras de decisão (resumo do que está no repositório)
- Só escalar com **funil 100% e CPA abaixo do máximo**; escala de ~20% por vez, no máximo 3 vezes por semana (skill `analista-metricas-meta`).
- Deixar gastar **até o CPA máximo** se carrinho e checkout estiverem bons (Grisi, relato).
- Cortar quem já gastou o "valor de testado" sem venda; hoje o Grisi corta e concentra verba nos que venderam.
- Árvore de diagnóstico quando as vendas não vêm (cap. 26): criativo → página → oferta → frete → pagamento → fadiga.
- Pergunta antes de cortar: "foi amostra pequena?" (1 venda com US$1,50 de gasto não prova ROAS).

### 5.5 Relatório diário (modelo)
`Data · Gasto · Compras (anúncio/orgânica) · CPA · CPA máx · Funil (sessões/ATC/IC/compras) · Melhor/pior criativo · País destaque · Decisão · Pendência para o mentor`.
Lançar na aba **Acompanhamento** da planilha. Quando a automação N1 existir, ela preenche e você só valida (`ferramentas/automacoes-n8n-proposta.md`).

## 6. Calendário rotativo (para equilibrar o que não é diário)
| Dia | Papel A | Papel B | Papel C |
|---|---|---|---|
| Seg | Planejar a semana (diário + metas) | Briefing do lote | Cotações e fornecedor |
| Ter | Funil e checkout (A2) | Subir lote (B3) | Checkout/pagamento (C4) |
| Qua | Países e break-even (A5/A6) | Aprender com vencedor (B4) | Contas e acessos (C8) |
| Qui | Atribuição/UTM (A3) | Compliance do lote (B9) | Alfândega/DDP (C7) |
| Sex | **Revisão 80/20** (todos) + financeiro semanal (A8) | Instagram da semana | Devoluções/disputas (C5) |
Mensal (1ª semana): A fecha DRE e imposto; B revisa políticas e avaliações; C revisa fornecedor, contas, backups. Etapas **E** (evento) entram no dia em que acontecem; avisar no diário.

## 7. Skills: resumo
**Já existem (✅):** `analista-metricas-meta`, `operacao-consulta`, `basex-conhecimento`, `vturb-conhecimento`, `marketing-conhecimento`, `grisi-conhecimento`, `gustavo-conhecimento`, `criativos-ia`, `ofertas`, `guia-de-estilo`, `padrao-de-loja`, `analisa-loja-oferta`, `extrair-anuncios-concorrente`, `pesquisa-produto-nicho`, `cotacao-fornecedor`, `suporte-cliente`, `compliance-ue`, `registro-de-erros`, `processo-de-criacao`, `vturb-baixar-transcricoes`, `vturb-resumir-video`.
**Sugeridas (🆕), em ordem de prioridade:** 1 `meta-ads-diario` · 2 `pedidos-e-rastreio` · 3 `wismo-e-reembolso` · 4 `banco-de-criativos` · 5 `rastreio-pixel-capi` · 6 `auditoria-funil` / `checkout-saude` · 7 `financeiro-dre` · 8 `direitos-e-avaliacoes` · 9 `contas-e-acessos` · 10 `alfandega-ddp` · 11 `chargeback-defesa` · 12 `teste-de-paises` · 13 `copy-de-pagina` · 14 `instagram-calendario` · 15 `lucro-por-anuncio`.
Nota (corrigida em 18/12): o projeto é do **Nery**, então o que ele aprovar aqui já vai para a `main` e eu posso criar as skills direto em `.claude/skills/`. A regra de PR (`REGRAS.md`) vale para os **outros** membros do time, que abrem PR no repositório.

## 8. Riscos desta divisão
- Poucas pessoas e muitas etapas: se o volume for baixo, **juntar A e C na primeira semana** e separar quando os pedidos subirem.
- Papel A depende de dados do C (pedidos) e do B (nomes dos criativos): o diário de 15 min cobre.
- Decisões de dinheiro (reembolso grande, escala de verba) ficam com o grupo e os mentores.

## 9. O que preciso que você aprove
1. Os três papéis e as pastas lentas (A financeiro/impostos, B conteúdo/legal, C fornecedor/contas)?
2. Quem assume cada papel?
3. Quais skills sugeridas criar primeiro (sugestão: `meta-ads-diario`, `pedidos-e-rastreio`, `wismo-e-reembolso`)?
4. Quer o calendário rotativo da seção 6 como padrão?
