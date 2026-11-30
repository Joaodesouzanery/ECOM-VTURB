---
tags: [fonte, analise]
---
# Fatos do SistemaBaseX (vault Obsidian)

Raiz lida: `/home/user/VTURB/02-BASEX/sistema/SistemaBaseX`. Os caminhos abaixo são relativos a ela.

Método e limite da leitura: li por inteiro ou quase por inteiro `00. Comece Aqui.md`, `CLAUDE.md`, o agente `basex-master`, as 9 regras de `.claude/rules/`, o registry, os 45 comandos (pela descrição) e cerca de 25 skills (as centrais por inteiro ou por trechos). Li também a maior parte de `02. Conhecimento` fora de Automação & Bots (essa só em amostra e por grep), os Guias, os Templates e o `_env`. Não abri o código de `_engine/` (só listei) nem o conteúdo do `Manual do Tema BaseX.html` e dos zips de tema. Onde há dúvida, marquei **[DÚVIDA]**.

---

## 1. Mapa do vault

Total: 520 arquivos.

| Pasta | Arquivos | O que tem |
|---|---|---|
| `00. Comece Aqui.md` | 1 | Instalação em 6 passos, como falar com o agente, mapa das pastas e as "nove frentes" |
| `CLAUDE.md` | 1 | Instruções permanentes: responder em português, ler o registry, regras de tema, números, formato |
| `.claude/agents/` | 1 | `basex-master.md` (roteador) |
| `.claude/commands/` | 45 | Um comando `/slug` por skill |
| `.claude/rules/` | 9 | Regras duras: tema-seguro, acesso-a-loja, configurar-loja-internacional, idioma-da-loja, formatos-de-criativo, copy-sem-cara-de-ia, importar-catalogo-de-referencia, ler-documento-convertendo, nunca-desistir-na-primeira |
| `02. Conhecimento/` | 199 | O que a BaseX sabe (detalhe abaixo) |
| `03. Skills/` | 45 | As habilidades, uma por etapa da operação |
| `04. Templates/` | 5 | Só o Cart Drawer BMSM (4 variantes de liquid e um README) |
| `05. Guias/` | 9 | Apps da Loja, Permissões do Claude, Carrinho BMSM, Trust Reviews, Temas Prontos por Nicho, Domínio e E-mail, Voz e Lipsync, mais a pasta Referências de Padrão (PDF "Estudo de Joias") |
| `06. Anexos/` | 9 | Manual do Tema BaseX (html), Tema BaseX Editável v2 (zip), 5 "Temas Prontos" (zips), `trust-reviews.liquid`, `base-visual-basex.css` |
| `06. Saídas/` | 1 | Só `LEIA-ME.md`. Aqui cai tudo o que as skills geram. As subpastas nascem sozinhas |
| `Minhas Lojas/` | 0 | Vazia. Guarda a ficha de cada loja do dono (`<Marca>/00. Briefing.md`) e `Meus nichos.md` |
| `_brain/` | 1 | `skills-registry.md` (índice gerado, 45 skills) |
| `_engine/` | 187 | 26 pastas de motores (node e python) que rodam de verdade |
| `_env/` | 4 | Instaladores e o modelo do `ambiente-claude.md` |
| raiz | 2 | `instalar-mac.command` e `instalar-windows.bat` |

### `02. Conhecimento/` (199 arquivos)

- **Operação Dropshipping, 136 arquivos.** Material mais antigo, de operação brasileira, que ainda traz os dois canvas "Ordem de leitura". Subpastas:
  - Definição de nicho: 13 arquivos (Gap de Preço, Gap de Demanda, Ordem de análise, Requisitos, Mankiw, erro "investimento x retorno", recomendações pessoais).
  - Estudos pré estruturação: benchmarking e Estudo de Persona.
  - Estruturação: 31 arquivos, entre eles Construção do Site (conceitos, Home, Product Page e Copy, Credibilidade, Gatilhos, Políticas, "Usar ou não pular carrinho"), Tom de Voz, Ecossistema áudio visual e Posicionamento e execução do Instagram.
  - Fornecimento: 4.
  - Precificação: 1.
  - `CPA ideal` e `Política de Reembolso`.
  - Go to market: 22 (Criativos, Influenciadores, Embaixadores).
  - Lançamento de Produtos Físicos: 8.
  - Tráfego, Facebook Ads: cerca de 45 notas curtas (conceitos, pixel, métricas, orçamento, testes, escala, manutenção, lógica de tráfego).
- **Automação & Bots, 20 arquivos.** Transcrições de aulas de n8n, WhatsApp, Evolution API, Dify e VPS, mais `20. Klaviyo - Configurar do Zero`. Quase tudo é automação de WhatsApp, que não aparece no registry de skills (ver seção 5).
- **Loja & Tema, 13.** Anatomia da PDP, setup Shopify, edição em lote, pipeline de lançamento, temas Impact, Dawn, Streetch e Shrine PRO, Patches Pixel-Perfect Dawn (41 KB), regras de theme push, theme clone, Red Flags de revisão e Shopify Admin via Chrome, pesquisa externa de CRO.
- **Tráfego & Aquisição, 10.** ABO/CBO/Advantage, métricas Meta, Google Ads (tipos, Merchant, Day Trade Demand Gen, estrutura sem e com Merchant), precificação como base da campanha, CPM e filtros de mineração.
- **Produtos & Oferta, 5.** Quatro fontes de ideia, Gap de Preço, Margem Europa 25-30, CPA Alvo e Caixa de Teste, Commodity vs Não-commodity.
- **Estratégia & Nicho, 4.** Viabilidade, micronichada, graus de nichagem, matriz Moscow.
- **Criativos & Conteúdo, 5.** Anatomia do criativo, estrutural vs GTM, catálogo de tipos, lifestyle vs funcional, copy anti-IA.
- **Instagram / Perfil da Loja, 2.** PPAR e Banco de Imagens.
- **Marca & Identidade, 2.** Arquétipos de Jung e Identidade vs Personalidade.
- **Atendimento & Pós-venda, 1.** RFM.
- **Operação & Performance, 1.** Placar de ROI (vazio, alimentado pela skill 75).

---

## 2. Como o sistema funciona

### Peças

- **Agente `basex-master`** (`.claude/agents/basex-master.md`, v1.1). É a camada zero de roteamento e roda em toda mensagem. Segue estes passos:
  1. Lê `_brain/skills-registry.md`, `00. Comece Aqui.md` e `Minhas Lojas/`.
  2. Compara a mensagem com os gatilhos de cada skill.
  3. Se achar gatilho, lê a skill inteira e roda o pré-voo (pré-voo que falha é bloqueio).
  4. Se não achar, responde direto ou diz o que o sistema não cobre.
  5. Nunca inventa skill fora do registry.
- **Squads (as "nove frentes")**: Nicho, Oferta, Marca, Site, Produtos, Conteúdo, Criativo, Qualidade, Tráfego. São só vocabulário. Se vier só o nome da frente, o agente lista as skills dela e pergunta qual; gatilho de skill sempre ganha do nome de frente.
- **Três squads antigos foram dissolvidos.** "Apps" virou Site, "mineração" virou Nicho ou Criativo, "lateralização" virou Nicho e a trilha inteira de novo.
- **Skills** (`03. Skills/`, 45). O registry marca 31 como executáveis, 25 com motor próprio e 25 com pré-voo.
- **Comandos** (`.claude/commands/`, 45). São atalhos `/slug` das skills.
- **`_engine/`** guarda os motores e o `_shared` (chrome.mjs, loop.mjs, preflight-base.mjs, preflight-util.mjs).
- **`_brain/skills-registry.md`** é gerado por `node _engine/skills-registry/build.mjs`. Não se edita à mão. Data da geração: 2026-11-12.
- **`_env/`**: o `ambiente-claude.md` é gerado a partir do CLAUDE.md e não deve ser editado.

### Ambiente Claude e instalação (`00. Comece Aqui.md`, `_env`, `05. Guias/Permissões do Claude.md`)

1. Pré-requisitos que o instalador não traz:
   - Aplicativo do Claude com plano Pro (claude.ai/download).
   - Obsidian.
   - Google Chrome.
2. Mover a pasta SistemaBaseX para Documentos (no Windows, `C:\SistemaBaseX`, fora do OneDrive) e criar ao lado uma pasta vazia chamada `Ambiente Claude`.
3. Abrir a SistemaBaseX como vault no Obsidian.
4. No Claude, aba Code, conectar a pasta `Ambiente Claude`. A SistemaBaseX **não** é conectada: é só fonte de leitura.
5. Rodar o instalador (`instalar-mac.command` ou `instalar-windows.bat`). Ele confere e instala:
   - Node 22 ou mais novo, Python (Pillow; markitdown se o Python for 3.10 ou mais), Shopify CLI e Chrome.
   - O leitor de planilha do `analisar-operacao` (npm install) e o Playwright, quando algum motor pede.
   - No Mac, Homebrew.
   - Ele também copia agente, comandos, regras e permissões para a Ambiente Claude.
6. Pedir ao Claude que leia a SistemaBaseX inteira, com o texto padrão que o arquivo traz.
7. Apresentar a loja em uma frase. O agente grava `Minhas Lojas/<Marca>/00. Briefing.md`.

Atualização: copiar `Minhas Lojas` e `06. Saídas` da pasta antiga para a nova antes de trocar a pasta, e rodar o instalador de novo.

Permissões:
- Roda sem perguntar: pré-voos, mineração, Central, acervo, varredura de idioma, WebP, leitura de temas, e escrita só em `Minhas Lojas` e `06. Saídas`.
- Sempre pergunta: tudo que muda a loja, instalar programa, `curl`, editar fora dessas duas pastas.
- Bloqueado: apagar pasta inteira, `sudo`, publicar ou apagar tema, `git push`, ler chaves do computador e do Chrome, mudar o arquivo de permissões.
- Motivo declarado: uma página de concorrente pode trazer texto escondido mandando a IA rodar comando.

### Regras do `CLAUDE.md` e das `rules`

- Responder sempre em português, sem jargão, e nunca mandar o dono rodar comando de terminal.
- Nunca inventar número. Se não mediu, dizer. Zero só com prova. Indicar a fonte de toda medição.
- Mostrar antes de gravar na loja. Operação irreversível pede confirmação. Motor que cria produto duplica o catálogo se rodar duas vezes.
- **Tema seguro** (`rules/tema-seguro.md`):
  - Nunca editar `layout/theme.liquid` nem `layout/password.liquid`.
  - Nunca editar o CSS principal, o JS principal nem `config/settings_schema.json` sem confirmação explícita.
  - Enviar só os arquivos alterados. Um push de pasta parcial sem restrição já apagou seções de um tema em produção (incidente de 2026-05-11, restaurado em cerca de 2 min).
  - Puxar a versão fresca antes de sobrescrever.
  - Seção AJAX usa o id do DOM, não o nome do arquivo. Um div vazio some por causa de uma regra do CSS do Dawn.
- **Acesso à loja**: testar uma consulta simples antes de pedir autorização. O acesso dura cerca de 90 dias e renova sozinho. Pedir o conjunto completo de permissões de uma vez (lista no arquivo, 32 escopos). Nunca guardar chave em arquivo do vault.
- **Loja internacional** (`rules/configurar-loja-internacional.md`):
  - "Criado não é ativo". A Shopify rascunha em silêncio um mercado novo que sobrepõe país já coberto.
  - A ordem certa é limpar os mercados antigos, criar os novos e conferir o estado.
  - Zona de frete não aceita país repetido.
  - O frete **não pode informar prazo** (nem no nome nem na descrição).
  - Para vender na União Europeia: direito de arrependimento de **14 dias** por extenso, com o formulário de retratação inteiro.
  - Trocar o nome de fábrica da loja.
- **Idioma da loja**: catálogo inteiro em um idioma, 100% dos produtos (rascunho e arquivado incluídos), nunca por amostra. Cobre título, descrição, SEO, handle (com redirecionamento), opções, variantes, tags, tipo e fornecedor. Exemplo citado: 32 produtos passaram por uma revisão por amostra e estavam errados.
- **Formatos de criativo** (`rules/formatos-de-criativo.md`):
  - Só dois formatos: quadrado 1080x1080 e story 1080x1920 (vertical).
  - Adaptar é redesenhar (nada de borda ou letterbox).
  - Zero marca de terceiro na arte.
  - Tamanhos de loja: banner desktop 3000x1000, banner mobile 1080x1600, capa de coleção 736x1105, favicon 1080x1080 PNG, logo em 3 versões (base 1884x330, PNG transparente).
  - O riscado de comparação nunca é igual ao preço.
- **Copy sem cara de IA**: nada de travessão, aberturas clichê, "é importante notar", adjetivo inflado, nem exclamações em série.
- **Nunca desistir na primeira**: três caminhos antes de dizer "não consigo". Exceções: ação destrutiva, pagamento e violação de lei ou de termo de serviço.

### Lista dos 45 comandos / skills (1 linha cada)

Números como no registry. Em parênteses, o squad.

**Nicho**
- 113 `/acervo-nichos` (Nicho): consulta o Repositório de Nichos da BaseX (nichos, lojas, dossiês) por 7 comandos de leitura.
- 86 `/dossie-do-nicho` (Nicho): documento HTML de 15 a 17 telas do nicho, com prints reais e número com fonte.
- 136 `/minerar-concorrentes` (Nicho): une o acervo e a biblioteca de anúncios e aplica 4 filtros.
- 137 `/raio-x-concorrente` (Nicho): mede cada concorrente (loja, anúncios ativos e desligados, criativos classificados, copy) e monta a Central.
- 82 `/raio-x-loja-referencia` (Nicho): lê uma loja pelo lado de fora, no celular e no computador.

**Oferta**
- 87 `/selecao-produtos` (Oferta): estudo de cerca de 6 produtos com papéis (herói, desejo, isca, recorrência, uso diário, presente).
- 117 `/cotacao-fornecedor` (Oferta): mensagem em inglês, 8 perguntas, tabela e custo fechado em US$ com frete.
- 57 `/precificar` (Oferta): equação Europa, simulação de tickets, CPA alvo e AOV.

**Marca**
- 114 `/criar-a-marca` (Marca): nome, paleta (até 4 cores), uma fonte do Google Fonts e jeito de falar.
- 115 `/logo-favicon-e-simbolo` (Marca): 20 arquivos desenhados localmente, sem crédito de IA.
- 116 `/colocar-a-marca-na-loja` (Marca): instala o Tema BaseX, sobe logo e favicon, aplica paleta e fonte e confere as promessas do tema (Passo 10).
- 121 `/banners-da-loja` (Marca): banner desktop, banner mobile e capa de coleção, pelo ChatGPT do navegador.
- 138 `/apresentar-nova-marca` (Marca): posicionamento, Sobre, tom, nomes de coleção, oferta e plano do 1º lote, gravados na Central.

**Site**
- 04 `/shopify-worldwide-setup` (Site): políticas, menus, inglês, mercados e frete por zona.
- 10 `/shopify-theme-specialist` (Site): descobre a seção certa ou escreve uma seção nova editável.
- 19 `/refatorar-section` (Site): separa ajustes de desktop e mobile numa seção.
- 58 `/setup-avaliacao-manual` (Site): section Trust Reviews, sem app.
- 74 `/aplicar-carrinho` (Site): cart drawer "Buy More Save More".
- 80 `/aplicar-bundle` (Site): kit com desconto por quantidade na página do produto, com desconto nativo.
- 99 `/montar-wireframe-loja` (Site): 4 telas (home, coleção, produto, carrinho) em desktop e mobile.
- 107 `/aplicar-provador-virtual` (Site): recomendador de tamanho, sem app.
- 110 `/clonar-loja` (Site): reconstrói a estrutura de uma loja de referência. É ponto de partida e tem gate de personalização.
- 122 `/configurar-klaviyo` (Site): pop-up, 6 fluxos e 19 e-mails.

**Produtos**
- 03 `/editar-produtos`: edição em lote (preço, marca, variantes, status, coleções).
- 05 `/traduzir-produtos`: tradução do catálogo.
- 06 `/gerar-seo-produtos`: descrição, SEO, tags, alt text, categoria.
- 15 `/imagens-webp`: conversão para WebP com Pillow.
- 47 `/otimizar-produtos-merchant`: campos do Google, venda sem estoque e canal Google & YouTube, com backup.
- 104 `/varredura-idioma`: varredura de idioma de 100% do catálogo.

**Conteúdo**
- 118 `/perfil-loja-instagram`: bio (3 versões), destaques, posts e legendas.
- 119 `/posts-feed-ppar`: os 24 posts do feed, em ordem e conceito.

**Criativo**
- 31 `/ugc-higgsfield`: UGC gerado do zero, primeiro a cena parada e depois a animação.
- 43 `/minerar-criativos-fb`: puxa as peças de um concorrente na biblioteca de anúncios.
- 60 `/briefing-criativos`: transcreve o vídeo (corte hook, desenvolvimento e CTA) e devolve o roteiro adaptado.
- 108 `/gerar-imagem-gpt-chrome`: refaz o criativo com a sua marca nos 2 formatos.
- 120 `/copy-anuncios`: 5 textos, 5 títulos e 5 descrições.
- 139 `/criativos-em-lote`: matriz ângulo x formato (12 formatos e 4 ganchos).
- 141 `/voz-lipsync`: troca de voz, dublagem, lipsync e troca de legenda.

**Qualidade**
- 08 `/qa-visual-da-loja`: 8 tamanhos de tela x 5 páginas.
- 13 `/auditoria-merchant-center`: 7 frentes de reprovação, por severidade.
- 54 `/revisao-completa-loja`: diagnóstico em 10 dimensões, sem tocar na loja.
- 71 `/qa-funcional-compra`: compra de verdade até a tela de pagamento, por país (matriz de 10 países x 7 checks).

**Tráfego**
- 75 `/analisar-operacao`: lê o .xlsx do Gerenciador de Anúncios e diz o gargalo, a causa e as ações, parando a cada fase.
- 111 `/auditar-pixel`: percorre o funil num navegador e lista cada evento do pixel.

**Avulsa**
- 56 `/criar-playbook`: playbook em HTML no padrão visual BaseX.

Há ainda motores sem skill listada na pasta de skills: `baixar-assets-visuais-site`, `clonar-tema-shopify-1x1`, `criar-tema-clonado`, `theme-sections`.

---

## 3. Fluxo operacional descrito pelo conhecimento

Ordem vinda de `dropshipping.md`, `Pipeline de Lançamento de Operação.md` e das skills.

> **Aviso sobre fontes.** Há duas camadas de conteúdo. A camada **Europa** é mais nova, de 2026, e traz euro, margem de 25 a 30% e os números do Meta. A camada **Operação Dropshipping** é do Brasil: reais, Correios, margem de 20%, datas do Brasil. Várias notas se avisam ("o que atravessa para a Europa são as proporções, não os números").

### 3.1 Nicho

- Regra central: **produto/oferta primeiro, nicho depois** ("o primeiro puxa o segundo"). Evitar loja "semi-genérica".
- Só vender produto **estabelecido no mercado tradicional**. Motivo dado: inovadores são apenas 2,5% do público e o grupo "estabelecido" leva a base apta a 81,5%.
- Precisa de **Gap de Preço** e/ou **Gap de Demanda**:
  - Gap de preço: o segmento cobra caro e você cobra pouco pelo mesmo valor percebido. Não vale vender uma grife abaixo do preço dela.
  - Gap de demanda: demanda maior que a oferta de quem comunica bem.
  - Exemplo do texto: pulseira e berloques a cerca de R$ 210 contra pelo menos R$ 1.300 em Pandora ou Vivara.
- **Graus de nichagem:** genérica (nunca), macronichada (difícil), nichada (bom), **micronichada (melhor para a 1ª operação)**, OneProduct (3ª ou 4ª operação). A micronichada tem 8 benefícios, entre eles persona única, CPA menor e reaproveitamento de dados.
- **Viabilidade:** benchmark de 10 ou mais operações (3 a 4 marcas tradicionais e 6 a 7 digitais) e matriz Moscow. Se um item do "Deve ter" não cabe no alcance, descarta o nicho.
- **Erro comum:** cortar o investimento "proporcionalmente" quando o caixa não cobre o caminho ideal. Se não cobre, procure oportunidade de barreira menor.
- **Quatro fontes de ideia:** loja antiga, loja-espelho, senso comum ou persona, e mercado puro.
  - O mercado puro usa o acervo com filtros (Shopify, 10 ou mais anúncios, idioma EN ou país da UE).
- Ferramentas: 113, 86, 136 e 137. A decisão do dono (entrar, observar ou descartar) vai para `Minhas Lojas/Meus nichos.md`. O acervo de 10/11/2026 tinha 15 nichos, 2.532 lojas e 692 dossiês, **sem veredito**.

### 3.2 Minerar concorrentes (136, depois 137)

Os 4 filtros da casa:

| Filtro | Valor |
|---|---|
| Anúncios ativos | 50 a 200 |
| Preço mediano | entre 49 e 79 |
| Loja de coleção | 20 produtos ou mais |
| Oferta com contexto | exigida |

- Também em `Filtros de Mineração de Criativos.md`, o padrão é 5 a 150 anúncios ativos e pelo menos 30 dias no ar. **[DÚVIDA]** As duas faixas divergem (50 a 200 contra 5 a 150): são para fins diferentes (loja contra criativo), mas não se explicam entre si.
- Começar com no máximo 10 lojas no "Mercado", e 3 lojas passam para o raio-x (só as votadas **Usar**).
- Nos criativos, dias no ar é o único sinal público de venda: 90 dias ou mais é vencedor, 3 dias é teste.
- Na Central (abas Mercado, Referências, Banco, Produtos, Site, A marca, Criativos, Tráfego, Tasks) a operação fica registrada.

### 3.3 Marca (114, 115, 138)

- Briefing de 5 perguntas, nome (8 candidatos, 3 finalistas), paleta de até 4 cores com contraste de pelo menos 4,5 (texto corrido) e 3 (título), uma fonte do Google Fonts e o jeito de falar.
- Arquétipos de Jung: 1 a 3, sem opostos (ex.: Governante com Bobo da Corte não combinam). Marca não é só identidade visual, é identidade mais personalidade (que se constrói no tempo).
- O gate de identidade não pode ser pulado: custou 3 voltas de tema numa operação real (maio de 2026).
- A skill 114 **não** checa domínio nem marca registrada.

### 3.4 Loja e tema (04, 99, 110, 116, 10, 74, 80, 107, 58, 122, apps)

- **Setup Shopify** (checklist): políticas, frete (Standard "10 dias úteis", Express "27 dias úteis, €5,87"; **[DÚVIDA]** isso contradiz a regra de nunca pôr prazo no nome do frete), inglês e euro como padrão (UK em libra), mercado Global (UK, ES, FR, DE, CH), produtos por POC, AliExpress ou manual, SEO e imagens 1080x1080.
- **Skill 04** (motor `worldwide_setup.py`, 6 fases):
  - 6 políticas, menus, inglês, 6 mercados (UK, CH, PL, SE, North America, Rest of Europe), Worldwide com 81 países e 34 zonas de frete (32 países mais UK mais Worldwide), cada uma com tarifa grátis e tarifa expressa.
  - **Não tem volta atrás.** A fase 5 reescreve a zona International. Sempre rodar `--dry-run`.
  - No admin, à mão: moeda, endereço, fuso, idioma-padrão e senha do storefront (esta exige plano pago).
  - Idiomas: 20 permitidos pela Shopify.
  - Teste final: `/cart/add.js` não pode devolver "already sold out" em nenhum país.
- **Apps essenciais (9):** Pandectes GDPR, Microsoft Clarity (grátis), Shopify Inbox, Klaviyo, ParcelPanel, Upsell.com, e 3 fornecedores de dropshipping (SIHI, FFOrder, FlowBorder) deixados juntos para comparar cotação.
- **Tema:**
  - Tema BaseX Editável v2 (base Dawn, seções `ec-`) e 5 "Temas Prontos" (vestuário masculino e feminino, acessórios masculinos e femininos, coringa).
  - Antes de ir ao ar: confirmar as promessas de exemplo do tema (despacho em 48 h, entrega em 5 a 7 dias úteis, devolução em 30 dias, nota 4,8 com 128 avaliações, frete grátis acima de €50, garantia de 2 anos, suporte 24/7).
  - A página `/pages/our-story` precisa existir, senão dá 404.
  - Loja de roupa e calçado **não sobe nem anuncia sem tabela de medidas** em todos os produtos.
  - Gates de QA em `_engine/qa-loja`: mídia vazia, imagens do tema, material, qa-sweep.
- **Clonar loja (110):** é ponto de partida. Gate de personalização obrigatório (marca, fotos sem marca de terceiro, texto de venda próprio, oferta, catálogo e políticas com dados seus). Risco jurídico de lookalike na Europa.
- **PDP**, do topo ao fim: foto (carrossel com miniaturas verticais) e banner de desconto; título, preço, estrelas, prova social; benefícios e variantes; botão de compra e selos; descrição colapsada e FAQ; avaliações e rodapé. Layout limpo e copy curta sinalizam marca forte; lifestyle (alto ticket) contra funcional (prova, timer).
- **Home:** é institucional, serve a quem quer mais informação. O tráfego vai direto para a PDP (76% dos acessos iniciais).
- **Carrinho:** usar quando há multi-produto ou formalidade. "Pular carrinho" só em operação inicial com venda unitária.
- **Kit (80):** 2 unidades com 15% e 3 ou mais com 25% (exemplo do arquivo).
- **Carrinho BMSM:** timer de 20 min (1200 s) e cards "BUY 2 +20%", "BUY 3 +25%", "BUY 4+ +30%".
- **Klaviyo (122):**
  - Horários do 1º e-mail: checkout abandonado 30 min, carrinho 1 h, boas-vindas 5 min, navegação 4 h, pós-compra 3 dias, reativação 60 dias.
  - Segundo toque em 24 h. Desconto só no 4º toque (15%, `RECOVER15`) e no 5º (20%, `RECOVER20`).
  - Gate: conferir o `Store URL` em Integrations > Shopify antes de montar qualquer coisa.
- **Políticas modelo** (`Construção Site/Políticas`): frete, taxa de importação, privacidade e reembolso, com "(SUA LOJA)" para preencher.

### 3.5 Produtos, fornecedor e preço (87, 117, 57, 03, 05, 06, 47, 104)

- **Seleção:** cerca de 6 produtos, cada um com papel na escada de valor. O estudo é gerado pela skill 87, que pesquisa e sugere, e o dono valida antes do PDF.
- **Fornecedor** (`Fornecimento/*`):
  - Plataformas de agenciamento (Fforder, Sihi, Wio, Sanyu, DV Shipping) para quem começa. Elas cobrem ICMS e extravio, e os preços são negociáveis.
  - Agentes privados quando já há escala e equipe.
  - **AliExpress "não é mais viável"** (a nota é do contexto brasileiro).
  - Skill 117: cotar com **pelo menos 3 fornecedores**, os dois a cinco dias de espera, custo fechado **em dólar com frete incluso**, na faixa de quantidade que será comprada de verdade, e só preço DDP fecha o custo cheio.
- **Precificação Europa** (nota 02 e skill 57):

```
Ticket = 100%
  Ads (CPA alvo)               30%
  Taxas (gateway + câmbio)     10%
  Custo (com frete)            30 a 35%
  Margem líquida               25 a 30%
Preço = Custo ÷ (1 − 0,30 − 0,10 − margem)
```

  - Multiplicadores sobre o custo: 2,86 (margem de 25%) e 3,33 (margem de 30%).
  - A skill converte o custo de US$ para € com a cotação do dia.
  - Tabela de 10 tickets (€49,90 a €119,90).
  - Classificação por margem:

    | Margem | Status |
    |---|---|
    | menos de 20% | reprovado |
    | 20 a 24,9% | aceitável só com AOV |
    | 25 a 29,9% | aprovado |
    | 30 a 34,9% | sweet spot |
    | 35% ou mais | premium |

  - Gap: preço menor que 60% do senso comum é gap forte; de 60 a 90%, moderado; 90% ou mais, sem gap.
  - Compare-at entre 150% e 200% do preço.
  - Estratégia AOV obrigatória (orderbump, cross-sell, upsell e bundle).
  - Três cenários (agressivo, recomendado, premium).
- **CPA alvo e caixa de teste** (nota 03):
  - CPA alvo = ticket x 0,30.
  - Teste por dia = CPA x 3.
  - **Caixa = CPA x 12 + custos fixos do mês** (4 dias de teste).
  - Exemplos: ticket €40 dá CPA €12 e €144 em 4 dias; €60 dá €18 e €216; €90 dá €27 e €324.
- **Produtos no Shopify:**
  - Ordem: 03 (criar e editar), 06 (SEO no idioma master), 05 (traduzir).
  - Amostra de 3 a 5 produtos antes do lote.
  - 104 varre o idioma antes de ligar tráfego.
  - 47 prepara os campos do Google, libera a venda sem estoque e publica no canal Google & YouTube.
- **Commodity vs não-commodity** (nota de 8,5 KB). Li só o início do arquivo. **[DÚVIDA]** não sei o veredito final dele.

### 3.6 Criativos, copy e edição de vídeo (as notas de `Go to market/Criativos` e skills 43, 60, 108, 120, 139, 31, 141)

- **Estrutural** (fixo, qualifica: site e Instagram, câmera profissional, modelos) contra **GTM** (anúncio, atrai: celular, UGC, edição rápida, parece orgânico). Vídeo muito produzido como único tipo gera contraste com o feed.
- **Estrutura do criativo:** Hook (3 s), Qualificação (com preço, gera CPC maior mas lead preparado) e CTA. O 1º take precisa de movimento, e narração e imagem começam juntas. "Compre" no criativo qualifica melhor; o botão do Meta deve ser "Saiba mais". Edição dinâmica: cortar pausas entre falas e cortar no ritmo da informação (sem número de ganho).
- **Captação por celular:** luz natural, sem zoom, narração depois (gravar sem áudio e narrar por cima, para reaproveitar). Estilos: POV, Review, Unboxing. Fala curta, **sem citar o preço nos takes falados**. Foto de produto não se substitui por celular.
- **Distribuição por formato** (exemplo do texto, fases teste, otimização e expansão): UGC 25%, 40% e 50%; Influencer 25%, 20% e 20%; Institucional 25%, 20% e 15%; Estático 25%, 20% e 15%. Criativos "fracos" continuam no ar porque baixam o CPA do melhor.

  | Formato | Teste | Otimização | Expansão |
  |---|---|---|---|
  | UGC | 25% | 40% | 50% |
  | Influencer | 25% | 20% | 20% |
  | Institucional | 25% | 20% | 15% |
  | Estático | 25% | 20% | 15% |

  Criativos "fracos" continuam no ar porque baixam o CPA do melhor.
- **Teste por categoria**, antes de testar variação dentro da categoria. Teste de criativo é contínuo, e um criativo validado vira "50 variações" (mudar 1 palavra do hook, 1 cena, 1 música).
- **Copy:**
  - Lifestyle (alto ticket, texto mínimo) contra funcional (benefício, FAQ extenso, timer conservador de **4 h, não 15 min**).
  - Skill 120: 5 textos, 5 títulos e 5 descrições. Não inventa prova social.
  - Copy sem travessão.
- **Taxonomia da casa:** 12 formatos (UGC, Problema x Solução, Lifestyle, Review, Demonstração, Viral, Storytelling, Unboxing, Catálogo, Oferta Direta, POV, VSL) e 4 ganchos (Curiosidade, Problema, Demonstração, Benefício). O lote (139) usa 3 peças por célula ângulo x formato e pede o ok do dono na matriz antes de gastar crédito.
- **Briefing de vídeo (60):** transcreve (faster-whisper), corta em hook, desenvolvimento e CTA com o segundo exato, devolve 4 variações de hook por padrão e um roteiro adaptado. Pede Node 20, ffmpeg e Python. O modelo `medium` pesa cerca de 1,4 GB.
- **Refazer imagem (108, 121):** pelo ChatGPT do navegador. Conta grátis trava rápido em lote. Não passar de 2 abas (acima disso a conta ficou mais de 1 hora fora do ar). O ChatGPT entrega 1536 px de largura, então banner esticado para 3000 fica pixelado.
- **UGC (31)** e **Voz e Lipsync (141):** ver custos na seção 4. Edição final (legenda e CTA) no CapCut, citado no arquivo 31.
- **Meta derruba:** promessa de saúde, antes e depois, garantia irreal, afirmação sem prova.

### 3.7 Influenciadores e embaixadores (`Go to market`)

- Achar: busca manual por palavra-chave e hashtag, e monitorar concorrentes.
- Perfil: micro e pequenos, de **10 mil a 100 mil** seguidores (para embaixadores correlacionados, 5 mil a 100 mil). O texto afirma que o ROI é inversamente proporcional ao tamanho da base, e que a fonte do estudo "não lembro onde vi".
- **Engajamento mínimo: acima ou perto de 3%** (medido com Not Just Analytics). Exclusão imediata: saturação de parcerias comerciais e ligação com casas de apostas ou cassinos.
- **Remuneração:** permuta mais comissão, **comissão menor que o CPA ideal**, e pelo menos **5% da margem como desconto para a base** do influenciador (também serve para rastrear).
- Abordagem em 8 passos, com período teste de **1 mês** (comissão alta) e fixo no 2º mês se funcionar. As parcerias fechadas não podem consumir todo o caixa de GTM.
- Briefing de **micro lançamento em 7 dias**: dias 0 a 2 o influenciador expõe a dificuldade, 3 a 4 insinua a solução, 4 a 7 usa o produto sem citar a marca, dia 7 a caixinha "esquece" de dizer onde comprou, dia 8 anúncio oficial com cupom e frete grátis.
- Envio: primeiro para a sua casa, caixa personalizada e cartão da empresa, produtos em mãos **antes** de prospectar.
- Embaixadores: clientes que já compraram, com cupom exclusivo para rastrear.

### 3.8 Instagram (118, 119, notas de Instagram)

- **PPAR:** Produto, Pessoa usando, Ambiente e Respiro (design/card). Os quatro tipos aparecem em ordem não previsível, com elementos que se repetem entre posts vizinhos, e o Respiro entra desde o 1º post. Mínimo antes de rodar tráfego: **24 posts** (8 rolagens de 3), alguns Reels com música local e localização real, destaques temáticos além dos 4 genéricos, foto de perfil, capa, bio com link e e-mail, stories ativos.
- **Banco de imagens:** alvo de 100 fotos (30 já dão um feed inicial; com menos de 30 a skill baixa o pedido de 24 para 12 posts). 4 conceitos de feed (clássico europeu, natural warm, tech moderno, mediterrâneo): escolher um. Seguir 60 contas ou mais. Cupom diferente por destaque, para medir. Na Europa só cerca de 10% vão ao perfil (no Brasil 35 a 40%).
- **Fora do método** (nota nova): comprar seguidor, review falsa, comentário fabricado, post datado. Cita a Diretiva Omnibus (UE 2019/2161, desde 28/05/2022, multa de pelo menos 4% do faturamento anual no país em infração com dimensão em mais de um país). Quem cria a conta, publica e agenda é o dono.

### 3.9 Pixel, Merchant Center e Google

- **Pixel (111):**
  - Skill somente leitura, com navegador conectado.
  - Verifica pixel presente, único e certo, eventos por etapa, parâmetros (`value`, `currency`, `content_ids`), duplicação (`eventID`) e consentimento.
  - **Não avalia Purchase** (a skill não compra nada).
  - `fbq` indefinido não é pixel ausente: na Shopify de hoje o pixel roda no sandbox de Web Pixels.
- **Meta, quebra de Page View:** o limite operacional é **30%** de quebra contra o CPC. A gravação de aula dizia 10%, anterior ao ATT e aos banners de consentimento, e o texto manda **não** aplicar os 10%. Se passar de 30%, é problema de tracking.
- **Merchant (13, 47, nota de políticas de 16 KB):**
  - A auditoria cobre 7 frentes, por severidade (crítico, alto, médio, baixo).
  - O motivo mais rápido de reprovação é divergência de preço entre feed e página.
  - **Não se cobra GTIN nem MPN.** Declarar que o produto não tem identificador e preencher marca e categoria do Google.
  - A skill 13 audita 100% do catálogo até 200 produtos, e com mais de 200 usa amostra de 50 para o que exige olho humano.
  - O sistema **não aprova** o Merchant. Quem envia documento é o dono.
- **Google Ads** (`Estrutura Google Ads BaseX - Sem e Com Merchant.md`):
  - **Sem Merchant:** 80% em Demand Gen (4 campanhas, 1 interesse por campanha, só Discover e In-feed, só imagem 1200x1200, 6 a 10 variações por campanha, 1 país por campanha, só smartphone, horário de 05h a 00h), 15% em PMAX Remarketing (público de visitantes em 30 dias, sobe no dia 8) e 5% em Pesquisa (US$ 10 fixo, sobe no dia 8 se houver 100 ou mais buscas por mês).
    - Rotina: dias 1 a 3 não mexe; **dia 4** classifica em Classe A (CPC abaixo de 2, vendas em 80% das campanhas) ou B (CPC 1,5 a 2,5, vendas em 50%) e, sendo A, sobe 30% e duplica com novos interesses; dias 5 a 7 não mexe; dia 8 decide escalar; depois +30% a cada 3 dias com duplicação, "enquanto a margem for 25% ou mais".
  - **Com Merchant:** PMAX com feed, 1 campanha por gênero, e uma 2ª PMAX "sem recurso" de 3 a 5 produtos.
  - O playbook Day Trade (Espanha) tem 5 campanhas Demand Gen de imagem a €25/dia e 1 de Shorts a €10/dia (cerca de €135/dia). A rotina diária tem gatilhos (1ª venda no CPA alvo dobra o orçamento, 200 cliques sem venda mata, zero venda em 3 dias pausa).
  - **[DÚVIDA]** O arquivo diz ao final que os targets do Meta estão "em REAL (R$)" (CPM R$ 60-100, CPC ate R$ 2-3), enquanto `02. Métricas Meta` rotula os mesmos números como "Target Europa (ticket €39-79)". As duas notas não batem em moeda.

### 3.10 Testes de tráfego (Meta)

Duas camadas de números convivem.

**Camada Europa/Meta** (`Tráfego & Aquisição`):
- Ordem: ABO para teste, CBO para escala com criativos validados, Advantage+ para recuperar criativo que já funcionou (não usar para testar criativo novo).
- Cálculo do orçamento (3 formas, a 3ª recomendada): orçamento diário por conjunto = CPA ideal dividido por 3 ou 4 dias. Exemplo: 5 conjuntos, CPA ideal R$ 60, R$ 20 por conjunto, R$ 100 por dia, CPA máximo R$ 120. Uma venda no dia já passa do zero.
- Tetos de meio de funil como fração do CPA ideal:

| Marco | Faixa |
|---|---|
| Custo por adição ao carrinho | 10 a 30% do CPA ideal |
| Custo por checkout iniciado | 30 a 50% do CPA ideal |

- Referências de métrica (em R$, material do Brasil): CPC menor que R$ 2, CTR maior que 1%, connect rate de 80%, conversão do site de 1 a 3%, conversão do checkout acima de 25%.
- **Critérios de corte** (simulação de 3 dias): corta na tarde do dia 2 se não há métrica de meio enquanto os vizinhos têm. Corta se o custo de meio está muito acima enquanto um vizinho está dentro. Uma venda dentro do CPA ideal compra sobrevida.
- Diagnóstico por padrão: CPM alto e CPC alto significa que o Facebook não confia; CPC bom com ATC ruim é problema de PDP; ATC bom com IC ruim é bundle ou desconfiança; IC bom com compra ruim é checkout, preço ou gateway. A CTR "é mentirosa" porque depende do CPM.
- ROAS necessário = 1 ÷ (1 − custo variável − margem alvo). Com o IVA, o custo variável vai de 35% para perto de 45%. Tabela: para margem alvo de 30%, o ROAS exigido é de 2,86x (custo variável de 35%), 3,33x (40%) e 4,00x (45%).
- **CPM**: 7 fatores, 13 práticas. Conta nova paga mais pela taxa de ação estimada. Qualidade da conta 1 a 2 já encarece, e abaixo disso a página fica restrita.

**Camada Operação Dropshipping/Facebook ads** (notas curtas, em R$ e margem de 20%):
- **ABO para teste:** orçamento do conjunto = CPA ideal.
  - Teste de criativo: 3 conjuntos em público aberto, 1 criativo cada.
  - Teste de público: **8 interesses por conjunto** nas notas de teste, e 4 a 8 ou 6 a 8 em outras notas; mínimo de 2 conjuntos; rodar de 3 a 4 dias; progressão do conservador ao abstrato.
  - CBO: poucos conjuntos usam 1 CPA ideal por conjunto, e com 5 a 10 conjuntos o teto prático é R$ 300.
  - Advantage com 1 conjunto e muitos criativos: teto de R$ 200.
- Público abstrato validado tem taxa de sucesso de 1 em 5 testados, e dá melhor margem.
- **Aumentar orçamento:**
  - Pelo menos **5 conversões** com bom resultado para começar.
  - Primeiro incremento em **3x** (2x mais uma gordura de 15% pode dar prejuízo). Exemplo: CPA 40, orçamento 40, vai para 132, e se vendas forem 2 o CPA fica 66.
  - Nunca aumentar menos que 1 CPA.
- **Duplicação lateral:** com mais de 10 conversões, duplicar sem alterações, no mínimo 3x. Análise pós duplicação em 2 dias.
- **[DÚVIDA]** Janelas e quantidades variam entre as notas (3, 3 a 4 e 4 dias; 6 a 8 interesses contra 8 interesses contra 4 a 8). Não há nota que as unifique.

### 3.11 Escala

- Escala é consequência de variáveis validadas (criativos e públicos), vertical (orçamento) ou horizontal/lateral (duplicação), e o teto de orçamento por conjunto aparece em torno de R$ 1.000 ou mais, segundo a nota lateral.
- A BaseX Europa mede escala em **margem mínima de 25%** ("enquanto a margem ≥ 25%"): +30% de orçamento a cada 3 dias e duplicar vencedoras com novos interesses.
- Folga de escala: com custo variável de 35% do ticket, escalar derruba a margem de 35% para 25% e ainda sustenta.
- Roda-se `/analisar-operacao` com o .xlsx do Meta para achar o gargalo. Break points (`_engine/analisar-operacao/breakpoints.json`):
  - Break points (`_engine/analisar-operacao/breakpoints.json`): CTR de link mínimo 1%; frequência máxima 2,5 em 7 dias; CPM no máximo +30%; hold de 3 s de pelo menos 25%; conversão mínima 1,5%; ATC para checkout pelo menos 50%; CPA ideal 30% do ticket; guarda estatística de 1000 impressões, 50 cliques e 1 CPA ideal gasto. O espelho `.md` citado (`02. Break Points por Dimensão.md`) **não existe** no vault. **[DÚVIDA]**

### 3.12 Lançamento, go-to-market de produto e suporte

- **Lançamento** (`Lançamento de Produtos Físicos`): teoria de base em WhatsApp, funil de 4 fases, públicos de remarketing de 1 a 30 dias e datas **do Brasil**. Sem skill.
- **Suporte e pós-venda:** só uma nota de RFM (Champions, Fiéis, Em risco, Novos, Perdidos). RFM só vale para operações com **1 ano ou mais** de escala, centenas de pedidos por mês e suporte rodando. Pós-venda representa 20% ou mais do faturamento das operações descritas (o texto não cita fonte específica).
- Não há skill de atendimento no registry. Há política de reembolso e política de frete modelo (ver seção 4).

---

## 4. Custos, preços, prazos e margens encontrados (com fonte)

**Margens e equação**

| Item | Valor | Arquivo |
|---|---|---|
| Margem alvo Europa | 25 a 30% (piso 20%, atenção abaixo de 15%, folga acima de 35%) | `Produtos & Oferta/02. Margem Europa 25-30.md`; `Tráfego & Aquisição/07. Precificação como Base...` |
| Equação | 30% ads + 10% taxas + 30 a 35% custo com frete + 25 a 30% margem | idem; skill `57. Precificação Europa.md` |
| Multiplicador do custo | 2,86 (margem de 25%) a 3,33 (margem de 30%) | `02. Margem Europa 25-30.md` |
| Exemplo | custo de €12 com frete sai a €34 (25%) ou €40 (30%) | idem |
| Referência Brasil | margem de 20% e CPA em reais por faixa de ticket | `Operação Dropshipping/Precificação/Processo de precificação.md` |
| Taxa de gateway | 4,99% a 5,99% | idem |
| Taxa de checkout | 0,5% a 2,5% | idem |
| Imposto (CNPJ) | começa em 6% | idem |
| CPA por ticket (Brasil) | R$ 100-150 dá CPA 40-50; R$ 150-200 dá 50-60; R$ 200-300 dá 60-90 | idem |
| Exemplo Brasil | custo R$ 65, venda R$ 150, CPA R$ 40, lucro de R$ 32,35 (21%) | idem |
| CPA alvo | ticket x 0,30 | `03. CPA Alvo e Caixa de Teste.md`; `CPA ideal.md` |
| Caixa de teste | CPA x 12 + custos fixos do mês. Exemplos €144, €216 e €324 (tickets de €40, €60 e €90) | `03. CPA Alvo e Caixa de Teste.md` |
| Faixa de ticket Europa | €39 a €79 (referência de métrica Meta); skill 57 simula de €49,90 a €119,90 | `02. Métricas Meta - Topo Meio Fundo.md`; skill 57 |
| Compare-at | 150% a 200% do preço | skill 57 |
| Bundle | 2x a ticket x 1,7-1,8, e 3x a ticket x 2,4-2,6 | skill 57 |
| Orderbump | margem de 60 a 80%, preço de 15 a 30% do ticket | skill 57 |
| Margem do Google Ads (nota Day Trade) | ROAS de 3x ou mais por 3 dias aumenta 50%; ROAS menor que 2x com margem de 40% é prejuízo | `06. Playbook Google Ads Day Trade` |
| Estrutura Google Ads: classe de aprovação | margem de 25% | `Estrutura Google Ads BaseX...` |

**Custos de ferramenta e plano** (os valores em R$ usam dólar a R$ 5,50 em `Voz e Lipsync.md`)

| Item | Valor | Arquivo |
|---|---|---|
| Aplicativo do Claude | plano Pro (preço não citado) | `00. Comece Aqui.md` |
| Higgsfield Plus | US$ 40 (cerca de R$ 225) por mês; cada geração gasta crédito mesmo no Plus | skill `31. UGC com IA no Higgsfield.md` |
| ElevenLabs Starter | US$ 5 (cerca de R$ 28) por mês | `141. Voz e Lipsync.md`; `05. Guias/Voz e Lipsync.md` |
| sync.so (com marca d'água) | US$ 5 (cerca de R$ 28) por mês; a marca sai na remontagem. O plano sem marca é US$ 19 (cerca de R$ 105) e "não é preciso" | idem |
| Lipsync por segundo de rosto | sync-3: cerca de R$ 0,87/s; lipsync-2: cerca de R$ 0,33/s | idem |
| Locução nova de 30 s | cerca de R$ 0,35 | `05. Guias/Voz e Lipsync.md` |
| Dublagem de 30 s | cerca de R$ 1 | idem |
| Exemplo de lipsync | vídeo de 41 s: R$ 13,60 inteiro contra R$ 4,60 só nos 14 s de rosto | idem |
| ChatGPT (imagens de 108 e 121) | "o caminho padrão não custa nada", mas a conta grátis trava rápido em lote; conta paga não é precificada | skills 108 e 121 |
| Apify (opcional, minerar criativos) | "plano grátis" com saldo que acaba; preço não citado | skill `43` |
| Domínio .com | cerca de R$ 60 a R$ 80 por ano | `05. Guias/Domínio e E-mail Profissional - Guia.md` |
| E-mail Zoho | caminho grátis; plano pago cerca de R$ 5 a R$ 6 por mês (em 08/11/2026) | idem |
| Microsoft Clarity | grátis | `05. Guias/Apps da Loja - Pacote Base.md` |
| Pandectes GDPR | começar no plano **Basic** (preço não citado) | idem |
| Apps de dropshipping, Klaviyo, ParcelPanel e Upsell.com | plano e cobrança escolhidos e pagos pelo dono; preço não citado | skill 04; `Apps da Loja` |
| Shopify | plano pago para tirar a senha do storefront; preço não citado | skill 04 |
| Seção de reviews, recomendador de tamanho | "sem app e sem mensalidade" | skills 58 e 107 |
| Logo, favicon e símbolo (115) | "de graça", sem crédito de IA | skill 115 |
| VPS para n8n (Hostinger KVM2, 24 meses, cupom de 10%) | desconto de R$ 105 no carrinho; domínio de cerca de R$ 20 | `Automação & Bots/12` |
| VPS Evolution | cerca de R$ 20 por mês | `Automação & Bots/14` |
| ZAPI ou Zapster (API de WhatsApp) | cerca de R$ 100 a R$ 120 por mês | `Automação & Bots/04 e 14` |
| CRM de WhatsApp "caro" | "€4k+/mês" | `Atendimento & Pós-venda/01. RFM` |

**Caixa de teste em reais e euros (notas de tráfego)**

| Item | Valor | Arquivo |
|---|---|---|
| Orçamento inicial ABO | 1 CPA ideal por conjunto (exemplo R$ 40) | `Orçamento/Orçamento Inicial/ABO.md` |
| CBO com poucos conjuntos | 3 x R$ 40 = R$ 120 | `Orçamento Inicial/CBO.md` |
| CBO com muitos conjuntos | teto de R$ 300 | idem |
| Advantage, 1 conjunto e 10 criativos | teto de R$ 200 | `Orçamento Inicial/ADV+.md` |
| Teste de 5 conjuntos (forma 3) | R$ 100 por dia (CPA ideal R$ 60 dividido por 3) | `07. Precificação como Base...` |
| Day Trade Demand Gen (conceito) | R$ 25 a R$ 50 por campanha, 5 a 6 campanhas, cerca de R$ 150 a R$ 300 por dia | `05. Estratégia Day Trade...` |
| Day Trade (playbook Espanha) | €25/dia x 5 campanhas mais €10/dia de Shorts | `06. Playbook Google Ads Day Trade` |
| Google sem Merchant, caixa apertado | US$ 10 por campanha ("Google gasta 3x mais que o previsto se não travar"). Pesquisa: US$ 10 fixo | `Estrutura Google Ads BaseX` |
| PMAX com feed | R$ 100 a R$ 150 por dia; PMAX sem recurso R$ 50 por dia | idem |
| Aquecimento de conta antes de PMAX | R$ 2-3 mil (abordagem citada de outro mentor) | `05. Estratégia Day Trade` |
| Estrutura (investimento) | "1,5k em tráfego" como ordem de grandeza; exemplo de nicho exige R$ 7.500 mais tráfego no caminho ideal | `Estruturação.md`; `ERRO COMÚM Não proporcionalidade...` |

**Prazos**

| Item | Valor | Arquivo |
|---|---|---|
| Promessas padrão do tema ao cliente | despacho em 48 h, entrega em 5 a 7 dias úteis, devolução em 30 dias | `CLAUDE.md`; `05. Guias/Temas Prontos por Nicho.md` |
| Frete no checklist Shopify | Standard 10 dias úteis; Express 27 dias úteis, €5,87 | `Loja & Tema/02. Setup Inicial Shopify - Checklist.md` |
| Frete modelo "(SUA LOJA)" | processar até 7 dias, postar até 7 dias, entrega 14 dias úteis após postagem, rastreio em até 10 dias, estorno total se não chegar em 60 dias, 3 tentativas e 7 dias na agência | `Construção Site/Políticas/Política de Frete.md` |
| Reembolso modelo | 7 dias corridos (insatisfação), 30 dias (defeito), garantia de 30 dias, vídeo de até 1 min | `Operação Dropshipping/Política de Reembolso.md` |
| UE: direito de arrependimento | 14 dias (obrigatório, com formulário) | `.claude/rules/configurar-loja-internacional.md` |
| Cotação com fornecedor | 2 a 5 dias de resposta; mínimo 3 fornecedores; custo na faixa do 1º pedido (ou 10 unidades, provisório); faixas padrão 1, 10, 50 e 100 | skill 117 |
| Janela de análise | 3 a 4 dias (teste de público); 4 dias (campanha nova); 2 dias (pós duplicação); a cada 3 dias +30% (Google) | notas de tráfego |
| Google Ads | dias 1 a 3 não mexe, dia 4 classifica, dia 8 decide escala | `Estrutura Google Ads BaseX` |
| Domínio na Shopify | 20 a 40 min | `Guia Domínio e E-mail` |
| Minerar 4 termos em 3 países | 5 a 8 min | skill 136 |
| Coleta de criativos de um concorrente | 1 a 4 min; 80 peças ocupam cerca de 300 MB | skill 137 |
| Posts no Instagram | planejar 12 a 24 de uma vez; 24 antes de tráfego | `01. PPAR e Estrutura do Feed.md` |
| Micro lançamento com influenciador | 7 dias (briefing interno) | `Briefing influenciadores.md` |
| Tempo estimado (notas) | Setup Shopify 2 a 3 h; viabilidade de nicho 2 a 5 dias; 4 fontes de ideia 2 h; theme clone cerca de 50 min | notas de Loja & Tema e Estratégia |
| Análise do nicho (benchmark) | cerca de 3 dias por candidato | `01. Análise de Viabilidade de Nicho.md` |
| Klaviyo, 1º e-mail | 5 min a 60 dias, conforme o fluxo (tabela na seção 3.4) | `Automação & Bots/20` |
| Acesso à loja (Shopify CLI) | dura cerca de 90 dias | `rules/acesso-a-loja.md` |

---

## 5. O que o sistema NÃO traz (lacunas) e inconsistências

### Lacunas declaradas pelo próprio sistema

- **Não sobe campanha** (só audita pixel e lê números). **Não aprova o Merchant Center** (só varre e aponta). Quem aperta o botão é o dono.
- `Pipeline de Lançamento de Operação.md` lista como **LACUNA**: Fase 0 (briefing de operação, hoje feito pelo agente), Fase 1 (estratégia e nicho, sem skill única) e Fase 7 (tráfego, "sem skill canônica"). Hoje 111 e 75 cobrem parte da fase 7, mas não a subida do teste. O arquivo cita agentes (`snps-orqx`, `council-orqx`, `paidmedia-orqx`) e skills (22, 23, 44, 68, 81, 20) que não existem neste vault. **[DÚVIDA]** O arquivo parece defasado em relação ao registry.
- `Temas Prontos por Nicho.md`: "a lista de erros possíveis por nicho ainda está sendo levantada". Só existem 5 temas prontos (vestuário e acessórios masculino e feminino, e coringa).
- `Estratégia Day Trade` tem uma lista de "próximos passos a observar" (resultado das 5 a 6 campanhas, top 3 interesses, CPA sustentado) ainda em branco, e está em "ativo-em-teste".

### O que não existe no vault

- **Fluxo "primeiros dias de conta" completo para Meta com euro:** as notas de orçamento e de teste do Meta estão em reais e com margem de 20%. Não há versão Europa consolidada do orçamento ABO/CBO em euro. Só o cálculo `ticket x 0,30`.
- **Suporte ao cliente:** não há skill, roteiro de atendimento, SLA, resposta padrão, nem fluxo de disputa/chargeback. Só RFM (1 nota) e as políticas modelo. O arquivo `Política de Reembolso` usa "Correios" e prazos do Brasil.
- **Logística europeia:** o texto cita "a aula de logística do curso" na skill 57, mas **não existe no vault**. Prazo real de entrega por fornecedor/país é só o que a cotação 117 traz.
- **Impostos e IVA:** só há a menção de que o IVA empurra o custo variável de 35% para perto de 45%, e DDP/DDU na cotação. Não há tabela de IVA/OSS/IOSS, nem regra de importação por país.
- **Upsell pós-compra e aula de Aftersell:** a skill 57 remete a "a aula de Aftersell do curso", ausente.
- **Edição de vídeo:** só a nota de "edição dinâmica" e o passo-a-passo de captação por celular, mais as skills 60 (briefing), 141 (voz) e 31 (UGC com IA). Não há skill de montagem/edição (CapCut é citado no 31 só como destino manual). "Esta skill não gera vídeo" (139).
- **Gravação de UGC com pessoas reais, ensaio fotográfico e contratação de modelos:** são pedidos em várias notas (ensaio, "Deve ter"), mas não há fluxo, orçamento nem roteiro de contratação. O custo de um ensaio não está em lugar nenhum (só o exemplo "R$ 7.500 + tráfego" de nicho fitness).
- **Orçamento total de partida:** não há uma tabela única de capital inicial. O leitor precisa somar caixa de teste (nota 03), planos de ferramenta, domínio e apps.
- **Contingência multi-conta e multi-domínio:** citada no playbook Google ("03. Contingência Multi-Conta...") e **ausente**.
- **Arquivos citados e não encontrados:** `02. Break Points por Dimensão.md`, `00. Sumário.md` e `README.md` (citados no pipeline), as aulas "Bloco 07/09", `Central da Operação do Aluno · molde`, `_brain/feedback/*`, e várias skills que o pipeline cita (22, 23, 44, 68, 81, 20, etc.). **[DÚVIDA]** Podem estar em outro vault.

### Inconsistências e pontos delicados

1. **Brasil contra Europa.**
   - A pasta `Operação Dropshipping` e as notas de Facebook Ads usam reais e margem de 20%, que o sistema declara não aplicável à Europa.
   - As políticas modelo mencionam Correios e fornecedores de "Estados Unidos, Brasil, Suécia e Ásia", com entrega de 14 dias úteis e estorno em 60 dias, e isso contradiz as promessas padrão do tema (48 h, 5 a 7 dias úteis) e o checklist de frete (10 e 27 dias úteis).
2. **Prazo no nome do frete:** a regra exige frete sem prazo, mas o checklist de setup usa "Stand_HR 10 dias úteis" e "HR Express 27 dias úteis" na descrição. **[DÚVIDA]** Pode ser nota antiga (maio de 2026) ainda não corrigida.
3. **Moeda do Meta:** as tabelas de Meta dizem "Target Europa" com € e a nota Google diz que são R$.
4. **Seguidor comprado:** `Posicionamento e execução do Instagram.md` (material antigo) diz que "em quase todas as nossas operações, nós optamos por comprar seguidores". A nota nova `01. PPAR...` coloca comprar seguidor **fora do método** e cita a Diretiva Omnibus. Contradição direta.
5. **"Retire em nossa loja, indisponível no seu estado":** a nota `Gatilhos de persuasão/Retire em nossa loja indisponível.md` recomenda sugerir presença física que não existe, e o mesmo arquivo diz que isso "protege o modelo operacional exclusivamente digital". Eu marcaria como risco de prática enganosa; o sistema não faz essa ressalva, e as regras de prova social (nota nova) apontam em sentido contrário.
6. **"Aniversário da marca" sem data final:** os 5 temas prontos vêm com oferta de aniversário permanente que reinicia à meia-noite do visitante. A nota `Justificativas Cognitivas` recomenda inventar motivos internos ("4 anos da Loja XYZ", "10.000 clientes satisfeitos"). **[DÚVIDA]** Convém checar com o jurídico se isso passa na Omnibus; o sistema só pede conferir as promessas antes de anunciar.
7. **Script de abordagem a influenciadores:** a nota ensina persuasão "velada" com "falsa confirmação de interesse no valor fixo" para conduzir ao período teste, e o briefing "esquece de citar onde comprou" para simular uso espontâneo. **[DÚVIDA]** Convém checar a exigência de identificar publicidade na UE (o texto não menciona rotulagem de conteúdo patrocinado).
8. **Janelas e contagens de teste** divergem entre notas (3, 3 a 4 e 4 dias; 4 a 8, 6 a 8 e 8 interesses). Dois conjuntos de filtros de mineração (50 a 200 anúncios para lojas, 5 a 150 para criativos).
9. **Quebra de Page View:** 10% na gravação de aula contra 30% operacional. O texto manda usar 30%.
10. **CPA e margem:** `02. Métricas Meta` ainda diz "CPA ~30% do ticket → 20% margem", enquanto o resto do sistema diz 30% de CPA para margem de 25 a 30% (a equação inclui os 10% de taxas). Só a nota `Margem Europa` fecha a conta.
