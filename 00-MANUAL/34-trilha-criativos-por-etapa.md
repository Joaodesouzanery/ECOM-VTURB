# 34 · Trilha de criativos por etapa (do nicho ao site e ao Instagram)

18/12/2026 · pedido do dono do projeto, para começar a testar com o **Teste 1: Site Anel Anti-stress** (marca provisória Twirl & Co; pasta no PR 5, branch `claude/project-thread-apy1lz`).

**Para que serve:** quem ficar com os criativos (papel B na [matriz do time de 3](../Walter/00-contexto/matriz-time-de-3-completa.md)) abre este arquivo e vê, etapa por etapa: o que fazer, como fazer, o que já está validado no grupo do Grisi, o que o Claude e o repositório já automatizam, o que ainda é manual e o que fazer no Teste 1.

> "Método do Guilherme" aqui = o curso BaseX / Sistema X / ECOM que temos no repositório (`02-BASEX/`, `03-ECOM/`). Se você quis dizer outra coisa, me avise.

## Regras que valem para toda a trilha
1. **A briga é pela oferta, não pelo criativo bonito.** Meta de teste: quem lê a oferta em 5 segundos entende por que o pack é a melhor compra. Isso vem de preço claro por peça, comparação simples e garantia. **Não** vale humilhar o cliente, urgência falsa, "grátis" sem preço efetivo ou prometer saúde (nada de "trata ansiedade"; use "calm", "fidget", "anti-stress"). Ver `00-MANUAL/28-criacao-de-ofertas.md` e a skill `compliance-ue`.
2. **Referência é estudo, não cópia.** Lemos a mecânica (oferta, ordem das seções, tipo de imagem, ângulo) e refazemos com a nossa marca, nossas fotos e nossa copy. Nada de copiar nome, logo, texto, imagem ou review de terceiros (reviews copiados são fraudulentos: ver "não copiar" em [grupo-grisi-2026-12-16](../Walter/F6-dados-e-otimizacao/grupo-grisi-2026-12-16.md)).
3. **Meta Ads só leitura.** Nunca criar, pausar ou editar campanha. Os mentores cuidam das campanhas; criativo novo é proposto e alinhado antes de subir ([`conectar-meta-ads-leitura.md`](../Walter/ferramentas/conectar-meta-ads-leitura.md)).
4. **Loja de 50 a 100 anúncios ativos e antigos** é o alvo de estudo (filtro do Grisi): é sinal de que o anúncio dá lucro, sem ser tão disputado quanto as lojas gigantes. Uso como filtro, não como garantia.

## O que o Claude consegue e o que não consegue (sem enrolação)

| Pergunta | Resposta |
|---|---|
| Pesquisar a Biblioteca de Anúncios sozinho? | **Parcial.** A API oficial (`ads_archive`, script `ferramentas/minerador/meta_adlib.py`) devolve anúncios comerciais só da UE e do Reino Unido, com texto, datas, plataformas e link de visualização [verificar na documentação atual]. **EUA e resto do mundo: só pela tela da Biblioteca**, que o Aure já usou (Biblioteca aberta, sem login, busca por frase exata do domínio). |
| Baixar o vídeo/imagem do concorrente pela API? | **Não.** A API não entrega os arquivos de mídia. Para usar como contexto: print ou download manual pela tela, guardado como estudo privado. |
| Ler prints e vídeos que você mandar? | **Sim.** Eu leio as imagens e transcrevo textos, ofertas, ganchos e estrutura. Vídeo: eu leio por quadros-chave/prints; a transcrição da fala pede o áudio (Whisper local, opcional). |
| Contar 50 a 100 anúncios por loja? | **UE/UK: automático** (`meta_adlib.py --min-ads 50 --max-ads 100`). **Resto do mundo: manual** (contar na tela) ou por print. |
| Track Hunter ajuda a achar ofertas/criativos de concorrente? | **Não.** Ele só lê a **sua** conta de anúncios (ver [`04-MARKETING/ferramentas/trackhunter.md`](../04-MARKETING/ferramentas/trackhunter.md)). Para o seu criativo depois que roda, a versão nossa é `lucro_por_anuncio.py` + [`31-painel-proprio-shopify-meta`](31-painel-proprio-shopify-meta.md). |
| Conectar o Meta Ads ao Claude? | **Sim, só leitura**, para ver o desempenho dos **nossos** anúncios. Já feito para a HellCAT (18/12). Não serve para espiar concorrente. |
| Gerar criativo estático parecido com o de referência, com a nossa marca? | **Sim.** Eu leio a referência, extraio a estrutura (layout, hierarquia, oferta) e monto o criativo no Claude Design (tipo "Design" dos artifacts do Claude), com a paleta e as fontes da nossa marca. Exporto em PNG nos formatos de anúncio. Qualidade final precisa de revisão humana. |
| Gerar vídeo? | **Roteiro, storyboard, prompts e legendas: sim.** A geração em si roda nas ferramentas (Higgsfield, Billo, Insense, ElevenLabs, sync.so), que você ou um sócio opera com conta. Eu não tenho conta nelas aqui. Preços: [verificar nos sites]. |
| Montar o site na Shopify? | **Eu edito os arquivos** (tema Dawn do Teste 1 e CSV de produtos). **Subir na Shopify é você**: importar o CSV e subir o tema (zip ou Shopify CLI com login). Não há conexão de escrita da Shopify aqui; a conexão atual é só leitura. |
| Escolher temas? | Eu comparo os temas que temos (BaseX `02. Conhecimento/`, Dawn do Teste 1, Maximeta da HellCAT) com o molde `00-MANUAL/22-padrao-de-loja-de-nicho.md` e recomendo. Teste de conversão só com tráfego real. |

## A trilha, etapa por etapa

Legenda de automação: ✅ já existe no repositório · 🔧 dá para construir · 👤 manual (humano) · ⚠️ limitada.

### Etapa 0 · Definir ramo e nicho
- **O que fazer:** escolher um ramo, ver se há demanda e se a conta fecha (preço, custo, frete, imposto, CPA).
- **Como:** skill `pesquisa-produto-nicho`; conta da equação do ticket (30% anúncio, 10% taxas, 30–35% custo, 25–30% margem); margem por país em [frete e impostos](../Walter/F1-concorrentes-e-paises/frete-e-impostos-por-pais.md); planilha da [F0](../Walter/F0-fundamentos/como-usar-a-planilha.md) e `ferramentas/ponto_equilibrio.py`.
- **Validado no grupo do Grisi:** CPA ideal 25–30% do ticket; funil saudável (carrinho 10–30%, checkout 30–60% do carrinho); minerar **ofertas**, não produtos ([`mineracao-ofertas-grisi.md`](../Walter/F1-concorrentes-e-paises/mineracao-ofertas-grisi.md)).
- **Automação:** ✅ cálculo; 👤 escolha.
- **Saída:** nicho escolhido + conta de viabilidade (arquivo em `Walter/F2-oferta-e-fornecedores/`).

### Etapa 1 · Pesquisar na Biblioteca de Anúncios (conectar e minerar)
- **O que fazer:** achar as lojas que já anunciam o nicho e juntar as ofertas.
- **Como (passo a passo):**
  1. Lista de termos por idioma: `python3 ferramentas/minerador/meta_adlib.py --listar-termos` e acrescente termos do nicho (`--termo "anti stress ring"`, "fidget ring", "spinner ring", "anxiety ring").
  2. UE/UK: rodar `meta_adlib.py --termos-oferta --paises DE,NL,FR,GB --min-ads 50 --max-ads 100` (precisa do token de leitura da Biblioteca; guia em `ferramentas/minerador/LEIA-ME.md`; ainda **não testado com dados reais**).
  3. EUA e resto: o Aure (ou quem tiver acesso) abre a Biblioteca, busca o domínio entre aspas, anota anúncios ativos, anúncio mais antigo, países e formato (como foi feito nas 30 lojas).
  4. Rodar `shopify_loja.py <domínio>` em cada loja para pegar catálogo e preços (`/products.json`).
  5. Registrar no catálogo de ofertas (`07-GRISI/ofertas-catalogo.md`) e na matriz de concorrentes.
- **Validado no grupo:** filtro de 50 a 100 anúncios; data do anúncio ativo mais antigo como sinal de lucro.
- **Automação:** ✅ script (UE/UK) · ⚠️ resto do mundo manual · 🔧 (a construir) pacote que junta anúncios + loja + oferta numa ficha só por concorrente.
- **Saída:** tabela de 5 a 10 lojas com oferta, preço, nº de anúncios, antiguidade, países.

### Etapa 2 · Identificar as melhores ofertas, copys e criativos
- **O que fazer:** para cada loja candidata, extrair **oferta**, **gancho (primeiros 3 s)**, **copy**, **formato**, **prova social** e **tempo no ar**.
- **Como:** skill `extrair-anuncios-concorrente` + prompts `ferramentas/minerador/contexto/prompts/01` (analisar loja/oferta) e `04` (catalogar ofertas). Você manda prints e, quando possível, os vídeos; eu devolvo a ficha padrão e um ranking de ofertas.
- **Ranking de oferta (ordem de importância):** 1) preço efetivo por peça e mecânica (leve 3, mix & match); 2) garantia/devolução/frete; 3) prova social; 4) urgência **real**; 5) bônus. Conta de margem de cada uma com `ponto_equilibrio.py` antes de aceitar.
- **Automação:** ✅ prompts e skills · 👤 captura dos prints/vídeos.
- **Saída:** ficha por concorrente + ranking de ofertas + lista dos 10 criativos que mais se repetem (padrões, não cópias).

### Etapa 3 · Como fazer criativos estáticos e em vídeo
- **Estáticos (rota quase automática):**
  1. Guia de estilo da marca (skill `guia-de-estilo`; no Teste 1 já existe paleta e fontes no README da pasta).
  2. Você manda os prints dos criativos de referência (estudo).
  3. Eu extraio para cada um: layout, hierarquia (oferta/preço/produto/selo), cor, tipo de foto. Isso vira um "molde de criativo", sem copiar arte.
  4. Monto no Claude Design com a nossa marca, em 1080×1350 e 1080×1920 (histórias/Reels), 3 a 5 variações por molde.
  5. Revisão humana (checklist abaixo) e nome `ADS###-OFERTA-ANGULO-FORMATO`.
- **Vídeo (rota semi-automática):**
  1. Claude escreve 10 ganchos por ângulo e roteiros Hook/Body/CTA de 10 a 20 s (skill `criativos-ia`).
  2. Para anel giratório o vídeo vendedor é **a demonstração do giro**, mão no anelar, close do mecanismo, antes/depois de "mãos inquietas" (hipótese a testar, ver Etapa 7).
  3. Produção: real (amostras do fornecedor + creator: Billo/Insense, ver [`33-parcerias-de-conteudo`](33-parcerias-de-conteudo.md)) ou IA (Higgsfield) para atmosfera. Regra da casa: **real para o que decide a compra**, IA para volume de teste.
  4. Voz/legenda em outros idiomas: ElevenLabs + sync.so (motor BaseX `voz-lipsync`).
- **Validado no grupo:** fotos 100% Claude + Magnific; ~10 criativos no teste; 2 de 10 venderam; UGC/creator profissional não é necessário no início (relato).
- **Nosso limite honesto:** imagem de IA tem de **representar o produto real** (devolução e reclamação vêm daí). No Teste 1 as fotos foram geradas com IA (Higgsfield): antes de anunciar, comparar com a amostra real do fornecedor.
- **Automação:** ✅ roteiros, ganchos, nomes, molde · ⚠️ geração de mídia depende de ferramenta externa · 👤 revisão.
- **Saída:** pacote de 10 a 15 criativos por teste (3 a 5 ângulos), cada um com ID.

### Etapa 4 · Oferta: a briga é aqui
- **O que fazer:** montar uma oferta que o cliente entenda em 5 s como a melhor opção, sem enganar.
- **Como:** skill `ofertas`; tipos em `00-MANUAL/28`; conta de margem por pack (`ponto_equilibrio.py`); CPA máximo por país.
- **Teste de "não faz sentido recusar" (checklist):**
  - [ ] preço por peça aparece de forma clara ("3 anéis por US$65,90 = US$21,97 cada")
  - [ ] o pack está **pré-selecionado** no site (teste que a HellCAT faz: Buy 2 Get 3)
  - [ ] garantia e devolução ao lado do botão (30 dias na HellCAT)
  - [ ] frete incluso no preço (sem surpresa no checkout: gargalo atual da HellCAT é carrinho → checkout)
  - [ ] mistura de peças liberada (mix & match) e peça mais barata grátis
  - [ ] urgência só se for **real**
  - [ ] a conta fecha com CPA ≤ 25–30% do ticket
- **No Teste 1:** anel US$32,90, colar US$34,90, Buy 2 Get 1 free = US$65,90, Buy 3 Get 2 free = US$95,90 (5 por US$19,18 cada). Falta a conta de margem com custo real do fornecedor.
- **Automação:** ✅ conta e skill · 👤 decisão final.

### Etapa 5 · Identidade visual, logo, Instagram
- **Checklist de marca (ordem):**
  1. Tribo/público e promessa (no Teste 1: público feminino, "calm, fidget, anti-stress").
  2. Nome (provisório: Twirl & Co; checar marca registrada e domínio **à mão**, eu só dou indício).
  3. Paleta e fontes (Teste 1: rosé #9C4A52, creme #FAF5F0, texto #1E1719, dourado #C9A25B, blush #F6E7E4; Fraunces + Inter).
  4. Logo (direções no Claude Design; versão final com designer ou ferramenta, com aprovação).
  5. Voz e vocabulário (como a HellCAT usa "alcateia"; qual é a palavra do nosso público?).
  6. Tipos de post: arte da oferta, produto em fundo limpo, mão com anel (real), UGC, prova social real.
  7. Instagram: bio, 5 destaques (Reviews, Tamanho, Devoluções, Envio, Como comprar), grade com 9 posts antes de rodar anúncio, link na bio.
- **Como:** skills `guia-de-estilo`, `padrao-de-loja`; prompt `03-adaptar-identidade-e-nicho.md`; `06-MARCA/` (templates) e `15-marca-forte.md`.
- **Decisão pendente:** o `Walter/00-contexto/projeto.md` fala em comprar ~1 mil seguidores e o manual `15-marca-forte` diz para não comprar nem simular prova social. O Nery decide.
- **Automação:** ✅ guia/molde · ⚠️ logo e fotos exigem ferramenta e revisão humana.

### Etapa 6 · Site e branding (pegar o que já funciona)
- **O que fazer:** escolher uma loja de **50 a 100 anúncios ativos e antigos**, decodificar a estrutura (seções, imagens, copy, oferta, países) e refazer com a nossa identidade, avulso (HTML) ou direto na Shopify.
- **Como:**
  1. `shopify_loja.py` e prompt `02-decodificar-padrao-de-site.md` na loja de referência (tema, apps, coleções, preços).
  2. Comparar com o molde (`00-MANUAL/22`) e as seções essenciais (`00-MANUAL/25`: 8 seções + páginas obrigatórias).
  3. Aplicar identidade (Etapa 5) e oferta (Etapa 4) com o prompt `03`.
  4. Teste de seção em **cópia do tema** (rascunho): muda 1 seção, vê a prévia, publica só o que melhora.
  5. Público e países: o que a Biblioteca mostra (países com anúncio ativo) + [frete e impostos](../Walter/F1-concorrentes-e-paises/frete-e-impostos-por-pais.md) + diagnóstico do funil (`06-MARCA/referencias/hellcatjewels/diagnostico-funil-2026-12-16.md`).
- **Temas:** os candidatos são Dawn customizado (Teste 1), Maximeta (HellCAT) e os temas BaseX. A escolha vem da comparação com o molde, não de gosto. Conversão só se mede com tráfego real.
- **Automação:** ✅ análise e adaptação · 🔧 sincronizar `tema-shopify/` do Teste 1 com o `site/` (pendência) · 👤 subir na Shopify.

### Etapa 7 · "Por que escolheram esse nicho?" (pesquisa de mercado fora da caixinha)
Roteiro fixo para cada nicho. Preencher com evidência e marcar o que é hipótese:

| Pergunta | Fonte |
|---|---|
| Que dor ou desejo o produto resolve, e quem compra (quem paga × quem usa)? | anúncios, reviews, comentários, Reddit/TikTok |
| É compra de impulso, presente ou necessidade? | tipo de anúncio e oferta |
| Quantas lojas anunciam e há quanto tempo? | Biblioteca de Anúncios (anúncio mais antigo, +90 dias) |
| A conta fecha? Ticket, custo, peso/frete, imposto por país | [frete e impostos](../Walter/F1-concorrentes-e-paises/frete-e-impostos-por-pais.md) |
| Em quais países a concorrência anuncia (e onde não)? | Biblioteca (países ativos) |
| Dá para diferenciar (marca, oferta, ângulo)? | ficha dos concorrentes |
| Risco: marca registrada, alegação de saúde, material (níquel), urgência falsa | skill `compliance-ue` |
| Tem recompra, upsell, cross-sell? | catálogo dos concorrentes |
| Tem demonstração em vídeo fácil? | formatos dos anúncios |

- **Caso HellCAT (o que sabemos):** a loja foi montada com o método do Grisi (tema "Maximeta"). Hipótese: oferta e estrutura vieram de lojas mineradas com mecânica validada (pack "leve mais"), e a marca/tribo gótica foi criada por cima. **Não confirmado**: perguntar ao Grisi qual loja inspirou e como fizeram a identidade ([`origem-provavel.md`](../06-MARCA/referencias/hellcatjewels/origem-provavel.md), [histórico](../Walter/00-contexto/historico-hellcat.md)).
- **Caso Teste 1 (o que sabemos):** 5 lojas de anel anti-estresse na nossa lista de 30: Luminora (~480 anúncios, 23 de 29 países, oferta 2+2 grátis, ~€17,50 cada), Vielring (~160, DACH, 3 por 2, ~€26,60), Orélina (~67, 21 de 29 países, 50% off com contador, usa urgência falsa), Anxi Ring (~44, EUA, 15% com cupom) e Ideaure (~68, bloqueia acesso do Brasil). Luminora, Orélina e Vielring têm anúncio com mais de 90 dias (sinal de lucro). **Hipótese de por que o nicho funciona:** produto leve (frete barato), compra por impulso e presente, com demonstração visual do giro, que é o próprio criativo. Falta checar: custo no fornecedor, peso, material (prata 925 ou aço, níquel) e se alegação de saúde (Luminora) é risco.

### Etapa 8 · Loja no Instagram?
- **Resposta curta:** no começo, **Instagram é vitrine**, não canal de venda. Link na bio para a Shopify, destaques de confiança e conteúdo real (F5).
- **Instagram Shopping/Shop** depende da elegibilidade da conta e do país, e muda com frequência [verificar nas ajudas oficiais da Meta e da Shopify antes de planejar]. O app *Facebook & Instagram* da Shopify já é necessário para pixel e catálogo.
- **Automação:** 🔧 calendário de posts e legendas (skill futura `instagram-calendario`) · 👤 postar.

## Fluxo de trabalho para o Teste 1 (ordem prática)
1. **Esta semana:** fechar a Etapa 0 do Teste 1 (cotar fornecedor: custo, peso, material; conta de margem por pack e por país).
2. Rodar a Etapa 1 e 2 com as 5 lojas de anel anti-estresse: o Aure/você passa os prints dos anúncios mais antigos de Luminora, Vielring, Orélina e Anxi Ring (3 a 5 por loja, imagem e vídeo). Eu devolvo a ficha e o ranking de ofertas.
3. Etapa 3: 3 moldes de criativo estático e 5 roteiros de vídeo com a marca Twirl & Co, para revisão.
4. Etapa 4: fechar a oferta do pack e o preço efetivo.
5. Etapas 5 e 6: fechar nome e domínio, sincronizar o tema, subir na Shopify, rodar o diagnóstico do funil e só depois alinhar com os mentores a verba de teste.
6. Etapa 7: preencher a tabela "por que esse nicho" e guardar aqui.

## Checklist de revisão de cada criativo (antes de propor aos mentores)
- [ ] o produto mostrado é o produto real
- [ ] a oferta e o preço efetivo estão corretos e legíveis em 2 s
- [ ] nada de promessa de saúde, urgência falsa ou depoimento inventado
- [ ] nome, logo, texto e imagem não copiados de terceiros
- [ ] formato certo (1080×1350, 1080×1920) e legenda no vídeo
- [ ] ID `ADS###-OFERTA-ANGULO-FORMATO` registrado
- [ ] ângulo e oferta alinhados com os mentores antes de subir

## O que eu posso construir a seguir (peça o que quiser)
1. 🔧 **Ficha única por concorrente**: script que junta anúncios (UE/UK), loja (`shopify_loja.py`) e os prints que você mandar, e gera o relatório padrão.
2. 🔧 **Molde de criativo por referência**: pegar um print e devolver o molde (layout, hierarquia, oferta) já aplicado à marca, em PNG.
3. 🔧 **Sincronizar o tema do Teste 1** com o `site/` e corrigir o CSV dos colares para US$34,90 (isso fica na pasta do PR 5).
4. 🔧 **Skill `trilha-criativos`** que abre este fluxo e pergunta a etapa em que você está.
5. ⚠️ Antes de qualquer coisa com dado real: criar o token de leitura da Biblioteca de Anúncios (ainda não existe).
