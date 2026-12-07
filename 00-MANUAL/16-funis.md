# 16. Funis para dropshipping de marca

> Não é parecer jurídico. **(inferência)** = leitura minha, não está nas fontes. **(fora do repo)** = prática geral de mercado que o repo não cobre. Custos e métricas só aparecem com número quando o repo os traz; do resto, dou faixas qualitativas e digo que são hipóteses a validar.

**Aviso de origem (leia antes de transferir qualquer coisa).** Os vídeos da VTURB (`01-VTURB/temas/*`, `01-VTURB/sinteses/*`) vêm majoritariamente de **Nutra, infoproduto, afiliados, low ticket e VSL longa**, com resultados **autodeclarados** pelos convidados (`01-VTURB/sinteses/README.md`; `00-MANUAL/09-criativos-copy-e-video.md` §9.9 item 7). O método BaseX/ECOM é **dropshipping de ticket único na Europa**, com meta de conversão de 1 a 2% e ROAS necessário de 2,86x a 4,00x (`00-MANUAL/05-formulas-e-metricas.md`). Os dois mundos usam as mesmas palavras (funil, VSL, upsell) para coisas diferentes. **Tudo o que é transferido da VTURB para a loja neste capítulo é hipótese a testar, e vem marcado.** O tema "Dropshipping e e-commerce" da VTURB tem só **1 vídeo** (Unfair Advantage, 2023) e o de "Recuperação de vendas" tem **1 vídeo** (Fernando Nogueira, 2023, infoproduto); a síntese de escala diz: "Não há regra de escala numérica pronta para dropshipping nos resumos" (`01-VTURB/sinteses/escala.md` §5).

**Abreviações:** `SBX` = `02-BASEX/sistema/SistemaBaseX`; `V-` = `01-VTURB/sinteses/`; `T-` = `01-VTURB/transcricoes/`.

---

## 0. A regra-mãe: primeiro a economia, depois o funil

O funil de loja tem 6 estágios e 5 avanços: **Impressão → Clique → Sessão → Carrinho → Checkout → Compra**. "O que decide a operação não é quanto você tem em cada estágio, é quanto você perde entre um estágio e o seguinte" (`02-BASEX/texto/Bloco 09 - Aula 1 - Funil de Vendas.md`). Cada avanço acusa um culpado:

| Avanço | Quem responde quando trava |
|---|---|
| Impressão → Clique | criativo, ângulo, público |
| Clique → Sessão | velocidade do site, rastreamento |
| Sessão → Carrinho | oferta, página de produto, preço, credibilidade, prova social |
| Carrinho → Checkout | frete, urgência, credibilidade do carrinho |
| Checkout → Compra | credibilidade, transparência, moeda, meios de pagamento |

Faixas da aula (Bloco 09): Sessão → Carrinho < 6% ruim, 8 a 12% bom, > 15% excelente; Carrinho → Checkout < 40% ruim, 45 a 60% bom; Checkout → Compra < 25% ruim, 35 a 50% bom; Sessão → Compra < 1% ruim, 1,5 a 2,5% bom, > 3% excelente. (Leitura do trecho extraído do PDF; o texto vem sem a coluna de cabeçalho. Confirme no PDF antes de decidir.)

**Conta que governa todos os funis abaixo** (`00-MANUAL/01-visao-geral.md` e `00-MANUAL/05`): ticket = anúncio (CPA alvo) 30% + taxas 10% + custo com frete 30 a 35% + margem 25 a 30%. CPA ideal = 30% do ticket; teste/dia = CPA x 3; caixa de teste = CPA x 12 + custos fixos. Se um funil novo aumenta o custo por pedido ou reduz a margem, ele só vale se aumentar o AOV/LTV o bastante. **Antes de montar qualquer funil novo, ele precisa passar nessa conta.** Regra do próprio repo: "Não vai ser subir campanha nova que vai salvar sua operação" (Bloco 09).

**Ordem de adoção sugerida (inferência):** 1) PDP e coleção padrão bem feitas; 2) carrinho abandonado e e-mail (Klaviyo); 3) bundle/orderbump/upsell; 4) UGC/influenciador; 5) vídeo curto na PDP; 6) advertorial; 7) quiz. Do 5º em diante só com produto/ticket que justifique.

---

## 1. Visão comparativa

| # | Funil | Melhor para | Custo de montar | Risco principal | Evidência no repo |
|---|---|---|---|---|---|
| 1 | PDP / coleção padrão | todo produto | baixo (tema + ajustes) | credibilidade fraca, promessas do tema não cumpridas | **Forte** (BaseX, skill 116, nota PDP) |
| 2 | Advertorial / pré-lander | produto com problema a explicar, ângulo educativo | médio (texto + design + tracking) | claims enganosos, UE, reprovação Meta | Fraca para loja; vem de afiliado/Native |
| 3 | Quiz | produto com variantes/perfis (tamanho, tipo de pele etc.) | médio a alto | fricção, conversão cai se for longo sem necessidade; coleta de dados (LGPD/GDPR) | Fraca para loja; vem de low ticket |
| 4 | Vídeo/VSL curta na PDP | produto que precisa de demonstração | baixo a médio (conteúdo) | vídeo falso/ator fingindo cliente | Indireta (criativos); VSL longa é de infoproduto |
| 5 | Bundle / upsell / orderbump | ticket único com margem folgada | baixo (apps/tema) | preço de referência falso, "juntar aleatório" | **Forte** (BaseX preço/AOV; VTURB upsell) |
| 6 | Carrinho abandonado e flows Klaviyo | toda loja com tráfego | baixo (Klaviyo free tier + tempo) | desconto que treina cliente, domínio mal autenticado | **Forte** (nota Klaviyo, skill 122) |
| 7 | Recompra / CRM | marca com consumível, coleção ou calendário | médio | LTV baixo em produto de compra única | Média (VTURB backend/CRM; BaseX nichagem) |
| 8 | Influenciador / UGC | marca com produto visual | médio a alto (produto, envio, comissão) | publicidade oculta, endosso simulado | Média (Manual 09 §9.7) |

Notas sobre as colunas **Custo** e **Risco**: o repo **não** traz custo de creator/influenciador (lacuna `00-MANUAL/lacunas/custo-de-creators.md`) nem custo de apps de funil. "Baixo/médio/alto" é minha estimativa **(inferência)**; confirme preços atuais (checklist `00-MANUAL/04-custos-e-prazos.md` §4.5).

---

## 2. PDP / coleção padrão (o funil base)

**O que é:** anúncio → coleção ou PDP → carrinho → checkout. É o "funil padrão" do BaseX.

**Quando usar:** sempre; é a base de todos os outros. Os demais funis só *alimentam* ou *complementam* a PDP.

**Estrutura (nota `SBX/02. Conhecimento/Loja & Tema/01. Anatomia da Página de Produto (PDP).md`):** foto (carrossel vertical) → banner de desconto → título → preço com riscado → estrelas → script de prova social → bullets de benefícios (3 a 4) → variações → bundle → botão de compra → selos de pagamento → descrição colapsada → cuidados → FAQ → reviews completas → footer com frete, segurança e atendimento. Princípio: "A copy só precisa ser extensa quando a operação é falha. Layout limpo + copy curta = sinal de marca forte." Exceção: high-ticket premium, com PDP minimalista.

**Coleção:** preços parecidos entre si na mesma coleção (skill 138, passo 6, item 6); a skill 138 sugere coleções de preços entre 49 e 79 **(da skill; confira para seu produto)**.

**Métricas (BaseX):** Sessão → Compra 1,5 a 2,5% bom; CTR de link ≥ 1%; checkout > 25% (`00-MANUAL/05` §5.2; Bloco 09). Chargeback < 2%, reembolso < 5%. Use Microsoft Clarity na primeira semana para ver onde o cliente trava: tamanho, frete, preço ou botão (`02-BASEX/texto/Aula 2 - Site - Passo a passo.md`).

**Custo:** tema BaseX/Dawn + apps necessários: pixel Facebook/Instagram, Translate & Adapt, Pandectes, Clarity, Klaviyo (`Aula 2`). Avaliações, kit com desconto e recomendador de tamanho vêm no tema sem mensalidade (mesmo texto). Preços de plano **não** estão fixos no repo; confirme.

**Riscos:** promessas de exemplo do tema (despacho em 48 h, devolução 30 dias, nota 4,8, 128 reviews) precisam ser conferidas (skill 116 passo 10); bandeiras de loja listadas na skill 82 (B1.1 a B6.5); desconto/prazo que muda entre anúncio, PDP e checkout (B2.2).

**Marca:** é aqui que a marca (cap. 15) aparece mais: logo, tom, "Our story", prova social real, política clara.

---

## 3. Advertorial / pré-lander

**O que é:** uma página de conteúdo (artigo/depoimento/"review editorial") entre o anúncio e a PDP, que educa e aquece antes de mandar para a compra. Na VTURB aparece como "pressel", "pré-lander" ou "lander", majoritariamente em afiliados e Native.

**O que a VTURB diz (e de onde vem):**
- Funil de afiliado/Google Ads fundo de funil: "montar pré-lander (cookies) e uma página de review" (Thiago Boeira, `T-2025/2025-02-04_...-resumo.md`, Frameworks e Ações práticas); tracker que enxerga "página, pré-lander, lander, checkout, conversão" (Linecker Nunes, `T-2025/2025-02-18_...-resumo.md`).
- Gabriel Covolan, "teoria dos inícios": o que sai no começo não chega ao checkout, e o início inclui headline e imagem da pressel (`V-copy.md` §1, item 4).
- Native: "criativo = imagem ao quadrado x headline" e otimização do funil todo (Marcelo Ornelas, Kaio Larroque; `V-trafego-pago.md` §1, item 6).
- Todos são fontes de afiliado/Native/infoproduto; **nenhuma é de loja de produto físico**.

**Quando usar em marca de dropshipping (inferência):** produto cujo valor depende de explicar um problema ou uma novidade (ex.: um objeto que muda um hábito), e quando o CPC está alto demais para jogar tráfego frio direto na PDP. Se o produto se explica em 5 s, advertorial é custo sem ganho.

**Métricas (o que acompanhar):** CTR da pré-lander para a PDP (clique no botão), Sessão → Carrinho da PDP vindo do advertorial *versus* vindo direto (a pergunta é se aumenta); custo por sessão qualificada; tempo na página. O repo não traz benchmarks de advertorial para loja **(lacuna)**.

**Custo:** texto + design + hospedagem/tracking. Médio **(inferência)**; ferramentas de página (Shopify page/Pagefly etc.) não estão no repo **(fora do repo)**.

**Risco (alto se mal feito):**
- O formato "notícia/depoimento" imita editorial; na UE, **publicidade que não se identifica como tal é prática desleal** (o repo registra "publicidade oculta" como risco em `00-MANUAL/09` §9.9 item 3 e `00-MANUAL/06` §6.1). Marque a página como publicidade/anúncio.
- Evite "causa raiz de doença", manchetes como "quase presa por emagrecer" (síntese de copy §6: dependem de claim de saúde/atributo pessoal e "o BaseX trata como reprovação Meta/risco UE").
- Depoimentos têm de ser de clientes reais e autorizados (cap. 15, seção 14).

**Como fazer honesto:** artigo de "guia do comprador" ou "como escolher [categoria]" assinado pela marca, com a marca visível desde o topo, mostrando o produto como uma das opções com critérios verificáveis. Teste A/B contra a PDP direta, um funil de cada vez ("escolher um funil principal e só abrir outro quando as métricas estiverem no verde", Rodrigo Krueger, `T-2026/2026-11-17_...-resumo.md`, Ações práticas; fonte de infoproduto).

---

## 4. Quiz

**O que é:** o anúncio leva a um teste/diagnóstico de várias perguntas e só no fim apresenta a oferta. Na VTURB é um funil típico de **low ticket** (produto digital de cerca de R$ 29,90), não de e-commerce físico.

**O que a VTURB diz:**
- Davi e Paulo (`T-2025/2025-08-26_...-resumo.md`, Tese central): "camuflam" a venda dentro de um quiz personalizado; "o anúncio vende o quiz (um teste, diagnóstico ou acesso restrito) e não o produto, o que mantém o CPC baixo"; a conversão vem de uma ideia/mecanismo coerente com o formato do quiz.
- Victor Xisto (`T-2026/2026-01-20_...-resumo.md`, Frameworks): estrutura do quiz: 1ª página com mecanismo congruente com o criativo, perguntas de conhecimento do lead (faixa etária etc.), perguntas de problemas e dores calibradas pelo estudo do público.
- Davi, Kauê e Slender (`T-2026/2026-06-09_...-resumo.md`, Pontos-chave): quiz longo (30, 40, 50 etapas) pode funcionar; "mede-se pela conversão final, não pelo engajamento"; padrão atual é quiz com 1 a 2 mini-VSLs, decidido por teste A/B do funil completo.

**Quando usar em marca de dropshipping (inferência):** só quando a decisão depende de **perfil do cliente** (qual tamanho, qual tipo de pele, qual presente, qual kit) e o quiz resolve a escolha, **não** quando é apenas truque para baixar o CPC. Bom para **bundle recomendado** ("monte seu kit") e **captura de e-mail** (Klaviyo) com consentimento.

**Métricas:** taxa de início, taxa de conclusão por pergunta, quiz → carrinho, quiz → compra, e-mails capturados, **CPA final** (a regra da VTURB: julgue pelo resultado final). Comparar com PDP direta no mesmo produto.

**Custo:** ferramenta de quiz (apps de Shopify; **(fora do repo)**), design de perguntas, ligação com a loja, 1 a 2 semanas **(inferência)**.

**Risco:** (1) fricção: cada pergunta perde gente; (2) **dados pessoais**: perguntas sobre saúde, corpo ou idade acionam GDPR/consentimento e Meta (atributo pessoal e saúde); (3) quiz que **finge diagnóstico** ("seu perfil indica...") para vender é enganoso; (4) "camuflar a venda" para baixar CPC pode violar políticas de publicidade **(inferência; valide)**. A Meta, no repo, reprova claims de saúde e atributo pessoal (§9.9 item 4).

---

## 5. Vídeo / VSL curta na PDP

**Esclarecimento essencial:** "VSL" na VTURB é, em geral, uma **carta de vendas em vídeo longa** (5 a 6 mil palavras, quase 1 hora) para infoproduto/Nutra, feita para vender por conta própria. Em loja, o análogo útil é um **vídeo curto de demonstração/explicação** na PDP, não uma VSL de 40 minutos.

**O que a VTURB diz (tamanho e estrutura):**
- Anúncios de Nutra: 300 a 500 palavras, 2,5 a 3 min (Paola Barbosa); VSL: ~6.000 palavras (Helena) ou quase 1 hora (Boaz e Kauê); mini-VSL de low ticket: 3 a 6 min (curso VTURB); Tafuri: lead de 600 a 1.000 palavras (`V-copy.md` §3).
- Estrutura: Todd Brown 75/25 (argumento do mecanismo nos primeiros 75%, oferta nos últimos 25%); "o início manda": otimize os primeiros segundos (`V-copy.md` §1).
- Conversão da VSL: 0,3% a 2% (Georgi, Derick, Gomes). **Não é comparável** com a conversão do site da loja (`V-copy.md` §6, "só a ordem de grandeza é comparável").
- Cobertura: li `V-copy.md`, `V-edicao-e-producao-de-video.md` (índice e ferramentas) e o índice do tema `VSL e vídeo de vendas.md` (19 vídeos); não li os 19 resumos individualmente.
- Há um vídeo VTURB em que a copy vem **ligada à loja**: Ana Neves, "1.500 vendas por dia no perpétuo" com "página estática" (`01-VTURB/conhecimento/2025.md`, trecho de transcrição, legenda confusa; não tratar como regra).

**O que o BaseX diz:** criativos em 4 tipos de impacto (UGC, Influencer, Institucional, Estático), com distribuição por fase (UGC 25% no teste, 40% otimização, 50% expansão; `00-MANUAL/09` §9.5), estrutura do criativo Hook-Dev-CTA (`SBX/02. Conhecimento/Criativos & Conteúdo/01. Anatomia do Criativo - Hook Dev CTA.md`), 12 formatos e 4 ganchos (skill 137). O vídeo de **demonstração do produto** é um dos formatos.

**Quando usar:** produto que precisa ser visto em uso (tamanho, textura, mecanismo, antes de comprar) ou que tem objeção de entendimento. **(inferência)** Se a PDP já converte 2% ou mais, o ganho marginal é incerto.

**Estrutura sugerida (vídeo de 30 a 90 s na PDP, inferência):** 0 a 3 s o problema ou o uso; 3 a 30 s demonstração real; 30 a 60 s detalhe/material/medida; fechamento com o que vem na caixa e a garantia real. Legenda sempre (muita gente vê sem som; **fora do repo**).

**Métricas:** play rate, % assistido, Sessão → Carrinho com vídeo vs sem vídeo (teste A/B), tempo na página. Em anúncio: hook rate (3 s), CTR link ≥ 1%.

**Custo:** produzir com unidade real em mãos (amostra), celular, edição 1 a 2 h. O repo **não** dá custo de creator (lacuna). IA: o repo tem pipelines (skills com ChatGPT/Gemini, lipsync **cobrado por uso**; `00-MANUAL/09` §9.9 item 6).

**Risco:** vídeo com ator "fingindo cliente" ou dono "fingindo cliente" (caso citado no repo como risco, §9.9 item 2); IA gerando "cliente" que não existe, apresentada como real; dublagem com nome de concorrente; claim não provado. Se usar IA/ator, não o apresente como cliente real e rotule quando exigido **(fora do repo; valide)**.

---

## 6. Bundle / upsell / orderbump

**Por que importa (BaseX):** em dropshipping de ticket único não há back-end como em infoproduto; o AOV é a alavanca. Regras do repo (`00-MANUAL/07-produtos.md` §7.8 e `00-MANUAL/03-fases-e-tarefas.md` Fase 3):

- Orderbump: 10 a 30% do ticket, margem 60 a 80%; cross-sell +10 a 20%; upsell pós-compra com 30 a 50% off.
- **Bundle 2x ≈ ticket x 1,7 a 1,8; bundle 3x ≈ ticket x 2,4 a 2,6.**
- Caso: cuecas de bambu, custo €25,29; a €59 reprova (custo 43% do ticket); a **€79,90 com bundle fecha (32%)**.
- Camisa tech: fornecedor $9 + CPA $15, venda $30; packs de 3 por $48 e 5 por $66 (`Doc Oferta e Precificação`).
- Cinco alavancas para sair da commodity: bundle **com lógica** ("itens que resolvem a mesma cena de uso... juntar produtos aleatórios só para inflar ticket o cliente percebe"), nicho de público, etc. (`SBX/02. Conhecimento/Produtos & Oferta/03. Produto Commodity vs Nao-Commodity.md`).
- Desconto progressivo da skill 138: 1 peça no preço da oferta, 2 peças +10% off, 3 peças +15%, 4 ou mais +20% (conferir se o desconto "-50%" tem preço de referência real; ver cap. 15 seção 15).
- Escada de produtos (padrão-ouro joias): isca, emocional, recorrência, uso diário premium, desejo, herói (`00-MANUAL/07` §7.8, final).

**O que a VTURB acrescenta (infoproduto):**
- Order bump: bump com preço de 20 a 100% do produto e título autoexplicativo; upsell que "parabeniza pela compra e explica o que foi comprado antes de oferecer" (`T-2024/2024-01-04_...-resumo.md`).
- Georgi: upsell 1 >= 20% de conversão (pode chegar a 50 a 60%), upsell 3 em torno de 5%. Tafuri: upsell 1 de R$ 597 convertendo 20 a 30% eleva o ticket médio ~40% (`V-copy.md` §3; `V-escala.md` §1 item 5). Fernando Brasão: "Triple Wire de 19 e Order bumps 27 e 37" foi a combinação "perfeita" (`01-VTURB/conhecimento/2024.md`, transcrição).
- "Quem depende de um único funil tem um funil, não uma empresa" (Braz Cardoso); "o lucro real vem do back-end".
- Atenção: **esses percentuais são de produto digital com checkout dedicado**, não de e-commerce físico. Use só o **conceito** (back-end paga a conta) **(inferência)**; a síntese diz que "em dropshipping o equivalente seria order bump/upsell na loja, que não está descrito em nenhum resumo lido" (`V-copy.md` §6).

**Quando usar:** produto cuja margem aguenta o desconto do pacote; o repo exige fechar a conta com o bundle (cuecas de bambu). **Sempre** que a margem do produto sozinho for < 25%.

**Métricas:** AOV (alvo: subir), % de pedidos com bundle/bump, margem por pedido (não só faturamento), taxa de reembolso por bundle. Referências de bump/upsell da VTURB são de outro modelo; **meça o seu**.

**Custo:** apps de bundle/upsell (o repo cita "Upsell/Katching Bundle" no checklist de preços `00-MANUAL/04` §4.5; confirme preço atual); no tema BaseX há "kit com desconto" nativo (`Aula 2`).

**Risco:** preço "de referência" inflado para o bundle parecer desconto; bundle com itens aleatórios; upsell pós-compra "forçado" que surpreende o cliente; mudar o valor do pedido depois do pagamento sem clareza. O desconto precisa ter **motivo declarado** e ser real (skill 138 passo 6).

---

## 7. Carrinho abandonado e flows de e-mail (Klaviyo)

**O que o repo traz (é o funil mais bem documentado):** skill `122. Configurar Klaviyo` e nota `SBX/02. Conhecimento/Automação & Bots/20. Klaviyo - Configurar do Zero.md` ("coisa medida, não manual do fabricante").

**Estrutura de 6 fluxos e 19 e-mails (skill 122, fase 6):**

| Fluxo | Gatilho | Sequência de envio |
|---|---|---|
| 01 Boas-vindas | lista | 5 min, 2 d, 5 d |
| 02 Carrinho | Added to Cart | 1 h, 24 h, 2 d, 3 d, 4 d |
| 03 Checkout | Checkout Started | 30 min, 24 h, 48 h, 3 d, 4 d |
| 04 Navegação | Viewed Product | 4 h, 28 h |
| 05 Pós-compra | Placed Order | 3 d, 21 d |
| 06 Reativação | Placed Order | 60 d, 90 d |

**Escada de desconto (nota Klaviyo):** toques 1 e 2 sem oferta; 3 com prova; 4 com 15% (`RECOVER15`); 5 com 20% (`RECOVER20`). "Desconto só depois de a informação ter sido tentada"; o 4º e-mail diz por que agora (**"não costumamos descontar"**; só diga isso se for verdade); cupons de uso único, "senão a escada ensina o cliente recorrente a abandonar de propósito". A nota também diz que os 30 minutos do checkout são "escolha nossa" (a doc do Klaviyo recomenda 2 a 4 h); teste de assunto: nome próprio no assunto sobe abertura de 10 a 14%, personalização por comportamento ~26% (referência citada pela nota).

**Gates obrigatórios (nota Klaviyo):**
1. **`Store URL` do Klaviyo = a loja atual** (`Integrations > Shopify`). Caso real: 19 e-mails montados numa conta integrada a outra loja.
2. **Gatilho com `integration.name == "Shopify"`** (métricas duplicadas por origem; fluxo apontado para a de origem API "nunca dispararia com cliente real").
3. **Domínio de envio autenticado** (5 registros DNS: 4 NS `send` + 1 TXT). Sem isso o Gmail "aceita e descarta em silêncio" e o Klaviyo ainda reporta 100% de entrega.
4. **Ligar de verdade**: `status: live` na API deixa as mensagens em `draft`; use `Review and turn on` e releia a definição.
5. **Lista**: `opt_in_process` double opt-in pode deixar o fluxo de boas-vindas sem fonte.
6. Pop-up: troque imagens stock do Klaviyo (vêm de outra empresa) e confira fontes (Cinzel e Jost não existem no editor).
7. **Carrinho abandonado só pelo Klaviyo; notificações com marca** (Aula 2, itens 16 e 17).

**O que a VTURB diz (infoproduto/lançamento, transferir só o conceito):**
- Laschuk (`T-2023/2023-12-07_...-resumo.md`): vender para quem já é cliente é mais barato; e-mail pode somar de 10 a 20% de receita sem custo de tráfego; só a automação de carrinho abandonado pode trazer "pelo menos cerca de 3% a mais de venda"; abertura média nos e-mails de carrinho abandonado das operações escaladas ~30%; taxa de abandono mundial citada 69%. **Autodeclarado.**
- Fernando Nogueira (`T-2023/2023-11-30_...-resumo.md`): 30% da receita de um produto vem de recuperação com e-mail e SMS, capturando "carrinho abandonado, boleto emitido, venda anulada e venda aprovada" e mandando funil de ofertas **de afiliado**. **Atenção:** envia 3 a 6 e-mails por dia "para limpar a lista" — isso **não** é aplicável nem recomendável a marca de loja (e na UE, e-mail comercial exige base legal/consentimento e descadastro simples **(fora do repo; valide)**).
- Morgana Kayser (WhatsApp, `01-VTURB/conhecimento/2023.md`): "o principal objetivo do carrinho abandonado é compreender o motivo que fez a pessoa não comprar". Ideia útil: **pergunte o motivo** em um dos e-mails.
- Alex Nosse (`T-2023/2023-11-16_...-resumo.md`): "8020 da recuperação": integrar plataforma de automação para recuperar carrinho/boleto/Pix, funil para quem comprou e para quem não comprou o upsell, recompra para quem já é cliente.
- Kyle Dana (`T-2025/2025-08-21_...-resumo.md`): sequência de boas-vindas pós-compra (parabéns, como usar, depoimento/prova social "reduz reembolso"). O e-mail pós-compra do BaseX (3 d, 21 d) está alinhado **(inferência)**.

**Métricas:** abertura, clique, **receita por destinatário**, taxa de recuperação (pedidos de flow / carrinhos abandonados), % de pedidos que vieram de flow, taxa de descadastro e reclamação de spam, entregabilidade (caixa principal x promoções x spam). O repo não traz benchmarks de recuperação para loja; o Laschuk dá números de infoproduto.

**Custo:** Klaviyo (plano conforme lista; **confirme preço**: o repo não fixa), domínio de envio (já tem), tempo de montagem (skill 122 automatiza via API; `PATCH` com cuidado).

**Risco:** e-mail de outra marca (Store URL errada); cupom que treina o cliente; e-mail sem consentimento; ligação falsa de urgência ("sua oferta expira em 1 h" com cupom que continua valendo); WhatsApp sem opt-in. **Alternativa honesta:** prazo real do cupom, e-mails úteis (como usar, medidas, prazos), prova social **real**.

---

## 8. Recompra e CRM

**Por que importa para marca:** é onde a marca vira ativo. A síntese de escala mostra a tese do back-end: "Back-end paga a conta" (`V-escala.md` §1, item 5) e a nota BaseX diz que "Loja com retenção (LTV alto, recompra)" favorece marca premium (`SBX/02. Conhecimento/Criativos & Conteúdo/02. Audiovisual Estrutural vs GTM.md`). O quadrante de nichagem avisa que "OneProduct" tem "sem LTV, sem recompra, mercado satura rápido" (`SBX/.../03. Graus de Nichagem - Quadrante.md`).

**O que a VTURB diz:**
- Laschuk: "cliente de verdade é quem compra duas vezes"; vender para quem já é cliente é mais fácil do que para um estranho (`T-2023/2023-12-07_...-resumo.md`).
- Matheus Matuta (`T-2024/2024-11-19_...-resumo.md`): "negócios amadores focam em aquisição; profissionais focam em monetizar o cliente que já têm" (ideia atribuída a Steve Larsen e Jay Abraham); backend e CRM (infoproduto/serviços). **Autodeclarado e de outro modelo.**
- Otávio Passos (`01-VTURB/conhecimento/2023.md`): o "produto de cápsula não tem tanta recompra assim" (Nutra). Em dropshipping, depende do produto.
- Unfair Advantage (`T-2023/2023-09-14_...BiCbQg8BGyk...-resumo.md`): "a marca e o remarketing sustentam escala e LTV; a aquisição continua sendo anúncio com ROAS positivo de entrada" (evidência de **um** episódio).

**Como montar (inferência, usando peças do repo):**
1. Fluxo Pós-compra e Reativação (skill 122: 3 d, 21 d; 60 d, 90 d).
2. **Lista própria** com consentimento (pop-up de captura, boas-vindas).
3. Segmentos por produto herói, valor de pedido, data da última compra.
4. Calendário de marca: Dia das Mães, Natal etc. (o padrão-ouro joias cita "calendário previsível"; `00-MANUAL/07` §7.8).
5. Lançamento de coleção/edição para base (o repo tem uma pasta `Lançamento de Produtos Físicos` em `SBX/02. Conhecimento/Operação Dropshipping/`).
6. Programa de indicação/cupom pessoal (inferência).
7. Pesquisa pós-compra (NPS curto): "o que você acharia de melhorar?".

**Métricas:** taxa de recompra em 60/90/180 dias, LTV 90 dias, receita de flows e campanhas / receita total, % de clientes com 2+ pedidos, tempo até 2º pedido, churn/descadastro. O repo **não** dá benchmark de recompra para dropshipping (lacuna).

**Custo:** baixo se já tem Klaviyo; custo é o produto (ter o que vender de novo) e o tempo.

**Risco:** recompra só existe se o **produto e o pós-venda** forem bons. Marca que vende produto commodity sem diferenciação não recompra. Reembolso/chargeback (< 2%/< 5%) corroem LTV.

---

## 9. Influenciador / UGC

**O que o repo traz (`00-MANUAL/09` §9.5 e §9.7; nota `Catálogo de Tipos de Criativo`; skills de briefing):**

- **Quem produz UGC:** cliente com cashback (exemplo no repo: R$ 100 para gravar com criança, "custo baixo"); creator profissional por vídeo (custo médio); influenciador por permuta (custo do produto + envio). "Dono fingindo cliente" aparece como caso e **o repo o marca como risco** (§9.9 item 2).
- **Distribuição por fase:** UGC 25/40/50% (teste/otimização/expansão), Influencer 25/20/20%, Institucional 25/20/15%, Estático 25/20/15% (`00-MANUAL/09` §9.5; "baseado em testes", UGC venceu em tráfego frio).
- **Influenciador:** achar por busca manual; critérios (excluir saturação de parcerias e ligação com casas de apostas/cassinos; engajamento ≥ 3%); remuneração: micro/pequenos (10 a 100 mil) por permuta + comissão **abaixo do CPA ideal**, ≥ 5% de desconto para a base (rastreio por cupom/link); embaixadores (clientes que já compraram, cupom exclusivo); abordagem em 8 passos com período teste de 1 mês.
- **"Micro lançamento de 7 dias" do repo:** o repo o descreve (dias 0 a 7 de conteúdo, dia 8 oferta) e **marca a parte "esquecer de citar onde comprou" como publicidade oculta** (§9.7 e §9.9 item 3). Em marca honesta: **identifique a parceria desde o primeiro conteúdo**.
- **Envio:** produto em mãos antes de prospectar; caixa personalizada com cartão (§9.7).

**O que a VTURB diz:** pouco e de infoproduto. O tema "Criativos e creators" e a síntese `V-criativos-e-hooks.md` tratam de produção de criativos, volume de teste e creators; o valor para a marca é o **processo** (volume de teste, isolar variável, regra de corte antes de subir). Unfair Advantage: influencers tratados "como produtores de conteúdo (micro, às vezes anônimos)", conteúdo com "dopamina e proteína" (entretenimento e valor) (`T-2023/2023-09-14_...-resumo.md`). Hugo e Derlan citam 800 a 1.000 criativos por semana e Paulo Gulluzian 150 a 160 criativos por dia na Europa (`V-escala.md` §1, item 2): **volume de operação de Nutra com equipe**, não referência para loja pequena.

**Quando usar:** produto visual, que "tem rosto" (moda, joia, beleza, casa), e marca que precisa de **ativo de prova social e conteúdo** (cap. 15 seção 14). Para a primeira venda, UGC próprio de baixo custo vale mais que influencer grande **(inferência)**.

**Métricas (BaseX):** custo total por parceria (produto + embalagem + cartão + frete) não pode consumir todo o caixa do GTM; vendas por cupom/link; CPA do influenciador vs CPA ideal; engajamento ≥ 3%; UGC reutilizável (nº de peças aprovadas); taxa de aprovação de UGC em anúncio.

**Custo:** o repo **não** traz faixas de creator (lacuna `00-MANUAL/lacunas/custo-de-creators.md` tem faixas de mercado marcadas como [externo]; leia lá antes de orçar). Produto + envio + comissão é o custo mínimo.

**Risco:**
- **Publicidade oculta:** a UE exige rotular conteúdo patrocinado (§9.9 item 3; "inferência: validar a regra local"). Contrato deve exigir a identificação (hashtag/ferramenta de parceria da plataforma).
- **Endosso simulado:** "dono fingindo cliente", UGC "mascarado de orgânico" sem identificar a natureza.
- **Direitos:** cessão de imagem e direitos de uso por escrito (uso em anúncio).
- **Alegações do influenciador:** ele não pode prometer o que você não promete (claim de saúde, resultados).
- **Reputação:** criador ligado a casas de apostas/cassinos (exclusão do repo).

---

## 10. Funis "da VTURB" que você NÃO deve copiar sem filtro

| Funil VTURB | O que é lá | Por que não transfere direto |
|---|---|---|
| VSL longa (40 a 60 min) | carta de vendas em vídeo para infoproduto/Nutra, tráfego frio | ticket e decisão diferentes; reduz ao vídeo curto de demonstração (seção 5) |
| Perpétuo / lançamento | funil sempre ativo de curso/serviço vs janelas de lançamento (tema `Perpétuo e lançamento`, 11 vídeos) | produto digital, checkout e back-end próprios; a ideia aproveitável para loja é **calendário de coleção/edição** (inferência) |
| Webinar (inclusive "fantasma") | ponto de venda extra | infoproduto |
| E-mail de volume (3 a 6 por dia) | monetizar lista com ofertas de afiliado | marca de loja destrói confiança; e consentimento UE |
| Funil "hidra" (upsell forte, back redirect, remarketing, webinário) | Jeoacas (`V-escala.md` §1, item 4) | só o conceito de múltiplos pontos de recuperação |
| Claims de saúde e "causa raiz" | mecanismo de Nutra | reprovação Meta e risco UE (`V-copy.md` §6) |
| Contas "farmadas", proxy, contingência | Tráfego pago: contingência (`V-trafego-pago.md` §1, item 3) | contas de terceiros e práticas de contorno de plataforma são risco; mantenha BM e perfil da própria marca limpos |

**O que vale levar (processo, não número):** isolar variável por vez (criativo, depois página, depois oferta; `V-trafego-pago.md` §1 item 2), definir **regra de corte antes de subir** (§7 ação 1), análise 3/7/14 dias (`V-trafego-pago.md` §7 ação 2 e Manual 09), "o início manda" (otimize primeiro os 3 primeiros segundos e a 1ª tela), "modelar sem copiar", **pesquisa de voz do cliente** (reviews/comentários) antes de escrever (`V-copy.md` §7 ação 1), e **um funil principal por vez**.

---

## 11. Como decidir qual funil adotar (árvore curta)

1. A **PDP/coleção** está no padrão (nota PDP, skill 116 passo 10, skill 82 sem bandeira crítica)? **Não** → conserte antes de qualquer outro funil.
2. Sessão → Compra está abaixo de 1% depois de ~100 a 200 sessões qualificadas? Diagnostique o avanço que vaza (tabela da seção 0) **antes** de acrescentar funil.
3. Margem pede mais AOV? Faça **bundle/orderbump** (seção 6).
4. Tem tráfego e carrinhos abandonados? Ligue **Klaviyo** (seção 7).
5. Produto precisa de explicação? Teste **vídeo na PDP** (seção 5); depois, se o CPC for o problema, **advertorial honesto** (seção 3).
6. Produto depende de perfil (tamanho/tipo)? Considere **quiz** (seção 4).
7. Quer prova social e conteúdo? **UGC e embaixadores** (seção 9), com rotulagem.
8. Já tem 2º pedido recorrente? **CRM e recompra** (seção 8).
9. Para cada funil novo: **uma variável por vez**, hipótese escrita, regra de corte antes de subir, prazo mínimo (3/7/14 dias), compare com a PDP direta.

---

## 12. Lacunas e cuidados

- O repo **não** tem: benchmarks de advertorial/quiz/VSL em loja física; custo de apps de funil; custos de creator/influenciador (só a lacuna, com faixas externas); taxa de recompra em dropshipping; regras UE detalhadas de rotulagem e preço de referência.
- Resumos lidos por seções; alguns têm legenda confusa. Para checar uma afirmação: `python3 .rag/busca.py "termo" --pasta 01-VTURB -k 8` (rode antes `python3 ferramentas/construir_indice.py` se faltar `.rag/chunks.jsonl`).
- **Não li** em profundidade os 19 resumos de "VSL e vídeo de vendas", os 159 de "Escala e faturamento" (a síntese usa ~30), nem os 11 de "Perpétuo e lançamento" (li a lista e trechos por busca). O tema "Tráfego pago" tem síntese lida (`V-trafego-pago.md`).
- Marcas/pessoas citadas nos vídeos (nomes de convidados) são referências de fonte, não recomendações.
- Tudo o que toca claim, preço de referência, e-mail comercial, rotulagem de influenciador e dados pessoais: **consulte advogado/contador** antes (recomendação do próprio `00-MANUAL/06`). Skill `compliance-ue` ajuda a revisar páginas, políticas, criativos e táticas.

Ver também: [15-marca-forte](15-marca-forte.md), [`09-criativos-copy-e-video.md`](09-criativos-copy-e-video.md), [`05-formulas-e-metricas.md`](05-formulas-e-metricas.md).
