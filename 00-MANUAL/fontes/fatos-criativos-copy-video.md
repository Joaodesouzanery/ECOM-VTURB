---
tags: [fonte, analise]
---
# Relatório: criativos, copy, edição, UGC, influenciadores e Instagram no método BaseX e nos vídeos VTURB

Caminhos abreviados: **SBX** = `/home/user/VTURB/02-BASEX/sistema/SistemaBaseX`, **GTM** = `SBX/02. Conhecimento/Operação Dropshipping/Go to market`, **CC** = `SBX/02. Conhecimento/Criativos & Conteúdo`, **Sk** = `SBX/03. Skills`, **VT** = resumos em `/home/user/VTURB/01-VTURB/transcricoes/`.

Duas ressalvas de leitura:
- `Doc Criativos.md`, `Doc Copy.md` e `Doc Identidade.md` são texto extraído de PDFs de mapa mental. Têm tópicos soltos, sem prosa.
- Não li as skills 114, 115 (só o cabeçalho), 137, nem o restante da 121 além do trecho citado.

---

## 1. Pesquisa de criativos

**Fonte principal:** `Sk/43. Minerar Criativos do Concorrente.md`.

### Como minerar
- O caminho padrão é grátis. Um Chrome local lê a Biblioteca de Anúncios, e é preciso ter Node 22 ou mais nova.
- A entrada é a URL do concorrente com `view_all_page_id`. O país padrão é `ALL`.
- Passos do coletor (`coletar-navegador.mjs`):
  - Lê o "~N resultados" real da página (anúncios no ar).
  - Rola devagar e baixa até 40 peças por rodada (`--teto`).
  - Descarta arte repetida comparando o conteúdo do arquivo: 12 baixadas viram 7 peças distintas se 5 eram a mesma arte.
- `--so-contar` só mede o tamanho da operação do concorrente, sem baixar nada.
- Vídeo entra só pelo quadro de capa. Para destrinchar vídeo, usa-se a skill 60.
- O coletor espera entre rolagens de propósito. Varredura rápida faz a Meta bloquear.
- O caminho pago é via Apify (US$ 5 por mês no plano grátis, cerca de 5 minerações). Traz centenas de anúncios e calcula um score:
  `score = variações ativas × 0,5 + min(dias no ar, 90)/90 × 30 + placements únicos/5 × 20`

### Entregas da mineração
- Um briefing por criativo, com ANÁLISE e PROMPT PARA REFAZER (produto, composição, cenário, paleta em hex, tipografia, texto na tela) e a COPY completa.
- Uma nota de padrões por concorrente: hook recorrente, promessa, ângulo, estética, CTA e "o que dá para modelar".
- Regras fixas:
  - Não inventar elemento que não está na peça.
  - Copiar o texto completo.
  - Ler as cores hex da imagem.
  - Trocar o nome do concorrente por `[MARCA]`.
- Toda peça leva duas tags: `formato_lib` (um dos 12 formatos) e `gancho_lib` (um dos 4 ganchos).
- Cada ajudante da classificação grava `classif_A.json`, `classif_B.json` etc., e o `organizar.py` junta tudo.

### Filtros e "dias no ar"
- **BaseX** (`Sk/139`, `_engine/concorrente/classificar.md`, `Sk/108`): "peça viva há 90 dias venceu o leilão; peça de 3 dias é teste". Tempo no ar é o melhor sinal público de peça vencedora.
  - Destaque (`destaque: true`) vale no máximo para 1 em cada 5 peças, de preferência entre as mais antigas.
  - Default da skill 108: 10 criativos, escolhidos por mais tempo no ar.
  - Excluir packshot de catálogo, peça sem texto e duplicata visual.
- **Concorrente com muitos anúncios no ar e zero peças baixadas:** o `view_all_page_id` provavelmente é o da página institucional, não o da página que de fato roda os anúncios (`Sk/43`).
- **VTURB** (os limiares divergem; cito cada um):
  - Marconi Romulo (2026-10-27): criativos com **no mínimo 15 dias** no ar. Também usa Swipe Offers e o insights de busca de criadores do TikTok.
  - Bruna Campolina, Luísa e Bruna Rodrigues (2025-09-09): **a partir de 5 dias** já é potencial. Também conta **mais de 10 cópias/duplicações** e muitas variações do mesmo corpo.
  - Anthony Carreiro (2025-07-29): **mais de 7 ou 8 duplicações**, várias páginas e contas, variações. Para ele, tempo no ar é critério fraco porque anúncios caem. Busca por palavra-chave de mercado, de nicho e de oferta, e abre todas as páginas que anunciam.
  - Matheus Lourenço (2026-09-01): anúncios ativos há **1 semana ou mais**, e os de 1 a 2 meses são ótimos. Considera a biblioteca "nível raso". O nível profundo é o orgânico que o público consome, via perfil avatarizado.
- **O que fazer com a divergência:** a regra de ouro da BaseX (90 dias = vencedor) é mais conservadora que a dos vídeos (5 a 15 dias = candidato). Os vídeos falam de operações de infoproduto e Nutra com milhares de testes. Ao aplicar em dropshipping, a leitura segura é usar 5 a 15 dias para pescar candidatos e 90 dias para confiar na peça como prova. Esta é uma inferência minha, não está escrita assim em nenhuma fonte.

### Pesquisa de orgânico
- Perfil espião no Instagram (Guilherme Serraglio, 2026-07-28) ou perfil avatarizado (Matheus, 2026-09-01).
- Tempo de tela de 20 a 30 minutos por dia, com planilha de espionagem de cerca de 5 vídeos por dia e orgânico com 100 mil ou mais views.
- Google Trends e Twitter para pegar assuntos em alta (Bruna, 2025-09-09).

### Checklist de análise (`texto/Doc Criativos.md`)
Cada criativo concorrente é avaliado em:
- Hook: prende em 1s?
- Dor.
- Demonstração.
- Benefício.
- Velocidade (cortes dinâmicos).
- Prova social.
- Credibilidade (parece natural?).
- História (começo, meio e fim).
- Clareza em 3s.
- CTA.

O doc também propõe um cluster de concorrentes agrupado por "estilo 1, 2, 3…".

---

## 2. Estrutura do criativo

### Anatomia (`CC/01. Anatomia do Criativo - Hook Dev CTA.md`)
- **Hook (3s):** frase impactante, pergunta, algo curioso ou ação que gera curiosidade. O exemplo citado é a fumaça do inalador da Polor.
- **Desenvolvimento:** copy persuasiva, provas, quebra de objeção e produto em uso. Varia por tipo:
  - Vídeo profissional: mais lento.
  - UGC: conversacional.
  - VSL: especialista falando características.
- **CTA (últimos 2s):** verbos fortes (Compre, Garanta, Conheça, Saiba mais).
  - No criativo, "compre" qualifica mais o lead.
  - No botão Meta, "Saiba mais" gera mais cliques e é o padrão.
  - A nota tem um caso real de clique acidental em "comprar" como justificativa. Recomendação: testar no nicho.

### Estrutura estratégica: hook, qualificação, CTA (`GTM/Criativos/Estrutura Estratégica.md`)
- **Hook:**
  - Evitar introdução lenta.
  - Narração e vídeo começam juntos.
  - Benefício ou oferta já no primeiro frame.
  - Ativar curiosidade.
  - Sem narração, "movimento no primeiro take" (exemplo: rotação de pulso revelando o relógio).
  - Exemplo certo: "Relógio elegante por menos de R$199!". Errado: "Oi, pessoal! Hoje vou falar sobre…".
- **Qualificação:** preço (se relevante), demonstração detalhada, funcionalidades e contexto de uso, para eliminar objeção antes do site.
  - Qualificado: CPC mais alto, leads mais preparados.
  - Não qualificado: CPC menor, risco de tráfego frio e rejeição.
  - A estratégia é rodar ambos.
- **CTA:** claro, alinhado à oferta, visualmente destacado e posicionado quando o lead já foi convencido. "Criativo sem CTA é desperdiçado."

### Doc Criativos (estruturação)
- Hook 1 a 3s com seis variações:
  - Quebra de padrão visual (movimento).
  - Dor explícita ("cansada de…?").
  - Situação cotidiana.
  - Prova social instantânea.
  - Curiosidade.
  - Demonstração chocante.
- Exemplos de frase:
  - "Parei de [DOR]."
  - "Comprei achando que era mentira…"
  - "Tô usando isso há 7 dias, olha no que deu."
  - "O segredo que ninguém te conta…"
  - "A [Marca] [OFERTA]."
- Desenvolvimento: produto em uso real, resultado e não o item, contexto, antes e depois, prova social, "gente confia em gente".
- CTA: simples, com urgência sutil ("Últimas unidades com esse desconto", "E só hoje está com frete grátis"). Animação com seta no botão.
- Fotos: atratividade com oferta exposta, visual, características, variação.

### Ângulos × formatos × ganchos
**12 formatos** (`Sk/139`, `Sk/60`, `_engine/concorrente/classificar.md`):

| Formato | Definição (classificar.md) |
|---|---|
| Oferta Direta | oferta (desconto, preço, leve X, encerramento) é o centro |
| Catálogo | vitrine de variações, cores ou modelos |
| Lifestyle | produto em uso, cena, estilo de vida |
| Problema x Solução | abre com dor e apresenta o produto como saída |
| Review | depoimento ou avaliação de quem usou |
| Demonstração | produto funcionando, detalhe, antes e depois, comparação |
| POV | parece post nativo, texto de situação ("POV: você…") |
| Storytelling | conta uma história (fundador, avó, loja que vai fechar) |
| UGC | pessoa comum falando para a câmera com o produto |
| Unboxing, Viral, VSL | só quando a peça claramente for isso |

- Regra de classificação: escolher pelo **modelo** do criativo, nunca pela edição. Música e corte rápido não tornam algo "Viral".
- **4 ganchos:** Curiosidade, Problema, Demonstração, Benefício (oferta conta como Benefício).
- Campos extras do classificador:
  - `funil`: topo, meio ou fundo.
  - `oferta`: Encerramento de loja, Desconto %, Leve X por Y, Preço riscado, Frete grátis/garantia, Sem oferta.
  - `motivo_desconto`: "desconto com motivo declarado converte mais que desconto solto".
  - `pessoa`: sem pessoa, mão ou pulso, corpo sem rosto, pessoa com rosto.
- **Matriz ângulo × formato** (`Sk/139`):
  - 3 a 5 ângulos tirados do raio-x, cruzados com os formatos que existem nas referências.
  - **3 peças por célula** no primeiro conjunto, variando o gancho e não o produto.
  - Célula só existe se há referência real daquele formato.
  - Mostra-se a matriz e espera-se o ok antes de produzir.
  - Saída em `Minhas Lojas/<operação>/04 Criativos/Lote AAAA-MM-DD/` com `lote.csv`, `matriz.md` e uma pasta por formato.
- `Sk/138`: de 4 a 6 ângulos, sendo os mais vivos nas referências mais **um que ninguém usa**, cada um com 2 a 3 formatos.

### Copy de cada formato e copy de anúncio (`Sk/120`, `texto/Doc Copy.md`)
A skill 120 não traz copy exemplo por formato. A regra é que a copy de um formato não serve em outro, e que cada variação declara formato e gancho.

- **Campos:**
  - Texto principal: corta em cerca de 125 caracteres no feed.
  - Título: 40 caracteres, corta em cerca de 27 em alguns lugares.
  - Descrição: cerca de 30 caracteres visíveis, nunca carrega informação exclusiva.
- **Entrega:** 5 textos principais, 5 títulos e 5 descrições. Cada variação muda o ângulo (benefício direto, dor, prova, urgência, curiosidade ou história).
- **Objetivo da campanha muda o texto:**
  - Vendas: preço, condição, prova.
  - Leads: o que a pessoa recebe.
  - Tráfego: curiosidade.
  - Engajamento: provocar resposta.
  - Mensagens: convite à conversa.
- **Regras:**
  - Idioma 100% puro.
  - Sem travessão.
  - No máximo um emoji por frase, no começo ou no fim.
  - Texto principal de 4 a 5 linhas.
  - Marca em pelo menos 3 das 5 variações.
  - Nenhum número inventado.
  - Atributo pessoal do leitor é reprovação no Meta ("Está acima do peso?" reprova; "veste bem em qualquer corpo" passa).
  - Sem promessa garantida e sem claim de saúde.
- **Com referência:** extrair primeira linha, ângulo, comprimento, quem fala, oferta, CTA, emoji, tempo no ar, formato e gancho. Com 5 ou mais referências dá para falar em ângulo dominante; com 2 ainda é anedota.
- **Doc Copy:** função da copy (atrair, gerar interesse, criar desejo, conduzir à ação) e seis perguntas de infraestrutura:
  1. O que é?
  2. Por que importa?
  3. Como funciona?
  4. Que prova eu tenho?
  5. Que risco eu removo?
  6. Por que agora?
- **Lifestyle vs Funcional** (`CC/04`):
  - **Lifestyle** (caso Halo): texto mínimo, espaço em branco, sem timer, banner conceitual. "A copy só precisa ser extensa quando a operação é falha."
  - **Funcional** (caso Numoia): oferta com %off, **timer conservador de 4h (não 15 min)**, prova social, FAQ extenso, "X pessoas compraram esta semana".
  - Regra: persona high-ticket usa lifestyle, persona prática usa funcional, persona média usa híbrido perto do funcional.
  - Princípio: "Vender não é convencer. Vender é dispor clareza pra quem já quer comprar."
- **Copy anti-IA** (`CC/05`, `.claude/rules/copy-sem-cara-de-ia.md`): zero travessão, sem aberturas clichê ("No mundo de hoje…"), sem fillers, sem adjetivo inflado, sem "não é X, é Y" como recheio, sem regra de três por hábito e sem "estudos mostram".
  - Em vez disso: um número, nome ou data por parágrafo, ritmo irregular de frase e admitir limites.
  - Exceção em anúncio: "não é X, é Y" vale **uma vez**, no reposicionamento da oferta. Toda promessa precisa de mecanismo ("funciona porque…").
- **Ambientação** (`GTM/Criativos/Ambientação.md`): cenário, cor, luz, ritmo e trilha devem refletir o tom de voz. Tabela com tom sofisticado, inspiracional, casual e educacional. Premium usa ambiente controlado, acessível usa ambiente prático.

---

## 3. Produção passo a passo

### Estrutural vs GTM (`CC/02`)
- **Estrutural** (site, feed, Pinterest): qualifica, câmera profissional, modelos, edição lenta, dura meses, investimento alto.
- **GTM** (anúncio): atrai, celular, clientes, dono ou influencer, edição rápida com gancho, dura dias a semanas.
- Antipadrões:
  - Anúncio com cara de revista de luxo.
  - Site com cara de loja chinesa.
  - Mesmo conteúdo nos dois.
- Estrutural pesa mais em marca premium e high-ticket; GTM pesa mais em operação nova e ticket baixo.
- Catálogo de tipos (`CC/03`): vídeo "muito profissional" gera contraste com o feed orgânico e leva ao "isso é anúncio, pula".

### Captação por celular (`GTM/.../Nativos/Captação por celular/*`)
- **Luz:** natural, sem zoom, evitando reflexo no produto. Se houver equipe com equipamento, vale o profissional.
- **Fotos de produto:** forçar "ensaio" no celular pode prejudicar. Vídeo em iPhone recente não tem esse efeito. O shooting de mídia fixa não é substituível por celular.
- **Estilos que performam:**
  - **POV:** tendência do TikTok Ads, com vídeo do produto e função e uma frase da oferta ou benefício. A nota traz dois links do TikTok como exemplo.
  - **Review:** vídeo avaliação com takes rápidos de unboxing e uso, narrado por cima.
  - **Unboxing:** simula cliente, narrado ou falado, foco em dinamismo.
- **Narração na edição:** gravar takes sem áudio e narrar por cima. É mais fácil acertar o take, e o vídeo é reutilizável se a empresa ou o objetivo mudar.
- **Dois cuidados gerais:** fala curta para a câmera e "nada de citar o preço nos takes falados".
- **Cenário e composição** (`CC/03`):
  - Sol é a melhor luz grátis.
  - iPhone mediano basta.
  - Cenário combina com o produto ("não gravar relógio elegante no quarto").
  - Elementos sazonais ajudam (gorrinho, pisca-pisca).

### Edição dinâmica (`GTM/Criativos/Edição dinâmica.md`)
- Remover pausas entre falas e fazer cortes visuais "no timing exato".
- Equilíbrio entre retenção e absorção: sem frames longos, sem excesso de cortes.
- Efeito atribuído: maior retenção, CPC menor e CTR maior, porque o algoritmo distribui melhor.
- **Não há parâmetros numéricos** de corte, legenda ou música no material BaseX. Os de edição dos vídeos estão na seção 8.
- Ritmo ideal de cortes, fonte de música e estilo de legenda: **não encontrei** definição em `Edição dinâmica.md`.

### UGC com IA (`Sk/31`)
- Requer plano Plus da Higgsfield (US$ 40, cerca de R$ 225 por mês), conector MCP `https://mcp.higgsfield.ai/mcp`, Chrome com ChatGPT logado, foto de base do Pinterest e foto real do produto.
- Passos:
  1. Enviar foto base e do produto pela janela de envio da Higgsfield (não anexar no chat).
  2. ChatGPT escreve o prompt em inglês com tradução (exemplo da aula: homem no carro com relógio).
  3. Gerar **a cena parada primeiro**. O defeito aparece nela, antes de gastar com vídeo.
  4. Animar no **Veo 3** com a fala escrita a cerca de 15 caracteres por segundo.
  5. Ajustar só a cena com defeito.
  6. Legenda e CTA entram no CapCut. Fala estranha segue para a skill 141.
- Cada geração via Claude gasta crédito, mesmo no Plus.
- Defeitos típicos: produto diferente, rosto muda entre cenas (usar a mesma foto base), mão deformada (pulso mais perto da câmera).

### UGC real (`CC/03`)
Quem produz:
- **Cliente** com cashback (exemplo: R$ 100 para gravar com criança): custo baixo.
- **Creator profissional (GC)** pago por vídeo.
- **Influenciador** por permuta, com custo de produto e envio.
- **Dono fingindo cliente** (caso Rafael Paloski, relógios). Esse último é prática de risco, ver seção 9.

### Voz e lipsync (`Sk/141`, `05. Guias/Voz e Lipsync.md`)
- **Pré-requisitos:** ElevenLabs Starter (US$ 5 por mês, libera clone), sync.so (US$ 5, com marca d'água que o motor apaga; o sem marca custa US$ 19), ffmpeg com libass, Shopify CLI para subir trechos aos Files, vídeo de 720p ou mais.
- **Passos:**
  1. Preflight.
  2. Copy com cerca de **15 caracteres por segundo** (20s dá cerca de 310 caracteres).
  3. Escolher ou clonar a voz (1 a 3 minutos de fala limpa, sem música, microfone de celular perto da boca e não lapela).
  4. `voz.mjs falar`: o motor recusa se a fala passar de 15% do tempo do vídeo.
  5. Extrair quadros para marcar os trechos em que a boca fala e a altura da legenda antiga.
  6. `--simular` para ver custo.
  7. Lipsync só nos trechos com rosto falando.
  8. Conferir `-confere.jpg`.
  9. `legenda.mjs`: apaga a faixa da legenda antiga e escreve a nova (cerca de 4,5% da altura, branca, contorno fino, sem caixa).
  10. CapCut: música por baixo da voz (voz sai a -16 LUFS) e CTA.
- **Dublagem** (`dublar --para en`): traduz fiel e mantém a voz. `--trocar "MarcaAntiga=SuaMarca"` troca o nome falado, e também remove enfeites que a dublagem adiciona ("lovely", "absolutely"), que viram promessa na boca de alguém.
- **Custos (dólar a R$ 5,50):**
  - Locução nova de 30s: cerca de R$ 0,35.
  - Dublagem de 30s: cerca de R$ 1.
  - Lipsync sync-3: cerca de R$ 0,87 por segundo de rosto falando.
  - Lipsync lipsync-2: cerca de R$ 0,33 por segundo.
  - Legenda: grátis.
- Rosto calado com voz por cima fica de fora do lipsync, porque o modelo inventa a boca mexendo.
- Área segura: 14% de cima e 20% de baixo ficam sob a interface de Reels e Stories.
- Um lipsync por vez, e a tentativa recusada também gasta crédito.

### Briefings e roteiros-modelo
- **Briefing de vídeo** (`Sk/60`):
  - O `process.mjs` extrai áudio, frames (a cada 2,5s, máximo 24) e transcrição (faster-whisper `medium`, cerca de 1,4 GB). `--words` dá o corte cirúrgico do hook.
  - A análise entrega:
    - Corte **HDC** com segundo exato.
    - Debrief (dor, ângulo, persona, mecanismo, formato).
    - Pontos de atenção (risco de reprovação e encaixe na loja).
    - Mapa de reaproveitamento.
    - **Roteiro adaptado nativo no idioma**.
    - 4 variações de hook (default).
    - Ranking por ângulo.
  - Antes de qualquer análise, pergunta-se a oferta real da loja (produto, preço, moeda, idioma).
  - Atenção a legenda queimada (altura em fração, segundos) e a marca de terceiro na embalagem ou no quadro final.
- **Briefing de imagem** (`Sk/43`, `Sk/108`): ficha com headline, preço riscado, preço atual, tipo de oferta, marca visível, itens, idioma, `formato_lib` e `gancho_lib`.

### Imagens (`Sk/108`, `.claude/rules/formatos-de-criativo.md`)
- Dois formatos obrigatórios: 1080x1080 e 1080x1920 vertical.
- "1920x1080" para story é inversão de números.
- Adaptar é **redesenhar nativo**: sem borda, barra, letterbox nem esticamento. O prompt deve incluir `NO borders, NO bars, no letterbox, no stretching`.
- Peça que já nasce na proporção alvo (0,9 a 1,1 ou 0,5 a 0,62) não passa pelo modelo.
- Motor via ChatGPT no Chrome (porta 9222).
  - **Máximo 2 abas.** Com 3, a conta fica mais de 1 hora bloqueada.
  - Prompt começa com "Use ONLY the image I just attached".
  - Uma regra por assunto no prompt.
  - O modelo devolve cerca de 1024 px, então amplia e corta com `sips -Z` e `-c`.
- Gate de marca bloqueante: preço certo, composição igual, **zero marca de terceiro**, texto não cortado, dimensão final. Conferir em tamanho real e não em miniatura.
- Logo em arquivo: aplicar no editor, ou `aplicar-marca.mjs` (API Gemini, **cobrado por imagem**).
- Dois erros típicos: "€70" sai como "EUR70", e preço que some ou dobra.

---

## 4. Distribuição de formatos por fase e quantos subir

### Distribuição por fase (`GTM/Criativos/Distribuição ideal de formatos.md`)
Quatro tipos de impacto: **UGC, Influencer, Institucional, Estático**. Exemplo da própria nota:

| Tipo | Teste | Otimização | Expansão |
|---|---|---|---|
| UGC | 25% | 40% | 50% |
| Influencer | 25% | 20% | 20% |
| Institucional | 25% | 20% | 15% |
| Estático | 25% | 20% | 15% |

- O texto diz que o peso não é fixo, é baseado em testes.
- O exemplo assume que UGC venceu em tráfego frio e institucional em remarketing.
- Criativos "fracos" **não se desligam**. Institucional reforça a marca, estático dá lembrança no remarketing, influenciador agrega credibilidade. O que mais vende "não trabalha sozinho".
- Sequência no remarketing: UGC, depois institucional, depois influencer para quebrar objeção.

### Quantos criativos subir
Valores dispersos entre as fontes; não há tabela única.

**BaseX:**
- `Sk/139`: matriz com 3 a 5 ângulos × formatos × 3 peças por célula. Por exemplo, 4 formatos × 3 ângulos × 3 peças = 36 peças. Esse exemplo de conta é meu.
- `CC/03`: 1 criativo validado gera 50 variações. Caso One Million Club: 40 ou mais criativos por dia, mas variações de poucos validados.
- `mapas-mentais-meta-ads/analise.md`:
  - **Aquecimento** de 10 dias, cerca de R$ 150:
    - Reconhecimento: ABO 1-1-5, 5 imagens, R$ 10 por dia nos dias 1 a 3 e R$ 6 nos dias 4 a 10.
    - Tráfego: ABO 1-1-5, 3 imagens + 2 vídeos, destino na home, sem preço.
  - **Testes** (campanhas gaveta):
    - Imagens: CBO 1-1-5, R$ 100 em 4 dias.
    - Vídeos: ABO 1-3-1, R$ 20.
    - Matar criativo com CPC acima de R$ 5.
  - **Escala:** 4 a 10 anúncios por conjunto em bid cap, e CBO de R$ 500 com os melhores da semana.
  - O valor em R$ do arquivo pode estar defasado frente a euros (dúvida registrada no próprio arquivo).

**VTURB (infoproduto, não dropshipping):**
- Matheus (2026-09-01): 15 criativos por semana para começar, meta de 60. Leva de validação com **5 corpos × 2 a 3 ganchos**, mais de 4 a 6 ganchos não recomendado. **50 criativos antes de abandonar uma VSL.**
- Tiago Filemon (2024-06-11): 3 a 5 ganchos por corpo, começando com 50 criativos por semana e chegando a 100 ou 200.
- Anthony Carreiro (2025-07-29): leva padrão de 5 corpos e 5 ganchos.

---

## 5. Como testar, ler resultados e iterar

### Do BaseX
- Primeiro lote **fiel ao que já funciona** nas referências (raio-x), com tags de formato e gancho. Sem tag, "o teste seguinte não aprende nada".
- **Variar 1 elemento por vez** (`CC/03`): 1 palavra do hook, 1 cena, 1 ângulo de câmera, 1 CTA, 1 música, 1 trecho de copy. O hook é o que mais multiplica testes (`CC/01`).
- Sazonal: justificar sempre a oferta ("X% off porque é Black, Natal, aniversário da loja"), inclusive criando sazonalidade.
- Métricas do `Doc Criativos`: CPC, CTR, CPM.
- Metas de funil (`analise.md`): conversão 1 a 2%, ATC 10 a 20%, 5 checkouts a cada 15 carrinhos, CPA ideal de 30 a 35% do ticket. Se CPM está muito alto, conferir o aquecimento.
- Analisar em 3, 7 e 14 dias. Testar novos anúncios toda semana.
- **Fadiga:** criativos mudam com o tempo. A distribuição por fase inclui diversidade para reduzir fadiga, mas não há métrica de frequência no material BaseX.

### Dos vídeos VTURB
- **Marconi Romulo (2026-10-27):**
  - Ordem de teste: formato, depois avatar, depois gancho.
  - Métricas por parte:
    - Retenção do gancho nos 3s.
    - Taxa de reprodução.
    - Retenção do corpo.
    - Conversão do corpo = vendas ÷ quem viu 75% do conteúdo.
    - CTR comparado ao gráfico de retenção da VSL, para detectar clickbait.
  - Criativo Campeão = Criativo Validado × (Novo Formato + Teste de Gancho + Teste de Avatar). O resumo avisa que a legenda original está confusa nesse trecho.
- **Matheus (2026-09-01):**
  - Repescagem na quinta: 6 a 8 criativos que passaram da fase 1 e travaram na fase 2, numa planilha com play rate, hook rate, hold rate (75%), CTR, CPM, custo por checkout e CPA.
  - Cada métrica sugere uma causa: CPM = formato, hook = gancho, hold = edição e corpo, CTR = ângulo e CTA.
  - Call de análise às quartas, 40 minutos, com 2 a 3 ações.
  - Protocolo de escala: no mínimo **10 variações verticais** (formato e estrutura, regravadas) e **10 horizontais** (edição, trilha, empilhamento de gancho, que só prolongam a vida útil).
- **Gabriel Figueiredo (2025-12-23):** hook rate acima de 60% é bom. Muito alto demais traz curiosos desqualificados. Teste cru primeiro e variações empilhadas com letras A, B, C, D.
- **Bruna e equipe (2025-09-09):** daily às 8h com hook rate, custo por initiate e custo por clique.

---

## 6. Influenciadores e embaixadores

Fontes: `GTM/Tráfego de influenciadores/*` e `GTM/Tráfego de embaixadores/*`.

### Ordem do caminho (nota-índice)
Encontrar, abordar, critérios de aceite, remuneração, briefing, envio do produto.

### Como encontrar
- Busca manual por palavra-chave e hashtag em Instagram, TikTok e YouTube.
- Quem interage com posts de concorrentes.
- Influenciadores que já trabalharam com marcas similares.
- Preferir **nichos periféricos** ao seu, para aumentar a taxa de fechamento.

### Critérios de aceite
- Excluir de imediato quem tem **saturação de parcerias comerciais** ou ligação com **casas de apostas ou cassinos**.
- Medir engajamento no **Not Just Analytics**, com meta de **cerca de 3% ou mais**.
- O custo total da parceria (produto, embalagem, cartão, frete) não pode consumir todo o caixa do GTM.

### Remuneração
- O ROI é **inversamente proporcional** ao tamanho da base (a partir de 10 mil seguidores). A fonte do estudo é declarada como não encontrada, "mas comprovada na prática".
- Preferir muitos micro e pequenos (10 a 100 mil) por **permuta + comissão**.
- A comissão deve ficar **abaixo do CPA ideal** (precisa do processo de precificação).
- Incluir **pelo menos 5% de desconto** para a base do influenciador, como incentivo e como rastreio.
- Rastreio por cupom ou link.

### Abordagem em 8 passos (`Melhores práticas para abordar o influencer.md`)
1. Primeiro contato: "podemos conversar por aqui ou no WhatsApp sobre uma parceria?" (pergunta de duas opções).
2. Posicionar como convite a "embaixadores do novo posicionamento".
3. Pergunta aberta: "Como você normalmente firma suas parcerias em relação a valores?"
4. Marcar reunião, "confirmando" o valor fixo.
5. Reunião: explicar modelo e briefing de aquecimento e pedir métricas da última parceria no nicho.
6. Sem histórico relevante: propor **período teste de 1 mês** com comissão elevada e valor fixo no mês 2 se der certo.
7. Durante o teste: frequência e recência de posts, métricas transparentes por cupom, suporte da marca.
8. Avaliação: se positivo, avaliar fixo. Se negativo, "não há prejuízo" (menções em stories, credibilidade, vendas eventuais).

A nota descreve explicitamente "persuasão velada" e "falsa confirmação de interesse no valor fixo". Isso é prática de risco, ver seção 9.

### Briefing de 7 dias (micro lançamento, `Briefing influenciadores.md`)
Referência: Virginia Fonseca, que sustenta um problema por cerca de 15 dias e uma solução sutil por cerca de 20, antes de vender. Adaptação em 7 dias:
- **Dias 0-2:** expõe uma dificuldade e engaja a base.
- **Dias 2-3:** conversa sobre como seria bom ter a solução.
- **Dias 3-4:** menciona que "achou uma opção", sem marca.
- **Dias 4-7:** usa o produto em stories e feed, sem menção promocional.
- **Dia 7:** caixinha de perguntas, responde os benefícios e "propositalmente esquece de citar onde comprou".
- **Dia 8:** oferta com cupom e frete grátis.

Também diz que o briefing não deve ser engessado: dar referências de benchmarking sem impor formato.

### Envio do produto
Enviar primeiro para sua casa, montar caixa personalizada com cartão da empresa e ter o produto em mãos antes de prospectar.

### Embaixadores
- **Estratégia de envio e fechamento:**
  - **Clientes que já compraram:** cupom exclusivo por embaixador, custo baixo, aceita menos de 1.000 seguidores, exige volume de vendas e base ativa.
  - **Influenciadores correlacionados de 5 a 100 mil:** permuta + comissão por cupom ou link.
  - Iniciante usa a segunda; base consolidada usa a primeira.
- **Programa de embaixadores:** perfil alinhado, benefícios (produto, desconto, comissão, acesso antecipado), KPIs, kit de materiais, UTM e Trello/Asana.
- **Faixa de seguidores divergente:** a nota de remuneração fala em 10 a 100 mil, a de embaixadores em 5 a 100 mil.
- **Lacuna:** não há percentual de comissão numérico em nenhum arquivo.

---

## 7. Instagram (resumo)

Fontes: `SBX/02. Conhecimento/Instagram/Perfil da Loja/01` e `02`, `Sk/118`, `Sk/119`, `texto/Playbook Instagram Europa, BaseX.md`.

- **Por quê:** na Europa cerca de 10% de quem vê o anúncio vai ao perfil; no Brasil, 35 a 40%. É a fatia em dúvida.
- **PPAR:** Produto, Pessoa usando, Ambiente, Respiro (design).
  - **Respiro desde o primeiro post**, senão o card de desconto de novembro entra como corpo estranho.
  - Mistura **sem padrão previsível**, mas com os quatro tipos em qualquer janela de três rolagens.
  - **Correlação entre vizinhos** (mesmo museu, carro ou xícara, de 2 a 4 posts depois).
- **Mínimo antes de rodar tráfego:**
  - **24 posts** (8 rolagens de 3).
  - Alguns Reels.
  - Destaques temáticos além dos 4 genéricos (feedback, FAQ, rastreio, contato). Temáticos: making of, **produto herói com 8 stories e cupom no último**, coleções, tendências, história da marca.
  - Foto de perfil e capa, bio com link e e-mail, story ativo.
- **Banco de imagens:** alvo de 100 fotos, 30 como piso funcional. Fontes: próprio, Pinterest (recortar, reenquadrar e recolorir), TikTok, IA. Classificar em pastas por P, PP, A e R.
- **Quatro conceitos de feed:** clássico europeu, natural warm, tech moderno, mediterrâneo. Escolher um. A mesma base gera estéticas que comunicam preços diferentes.
- **Respiro aspiracional:** colagem com itens que o público desejaria (relógio de €7.850, tênis de €595) ao lado da sua peça. Referência de estilo, sem sugerir parceria nem que os itens estão à venda.
- **Números do perfil:**
  - Seguir 60 ou mais contas.
  - Story ativo.
  - Volume de posts.
- **Reels:** não republicar o criativo do anúncio. Usar vídeo de outro propósito, cortado para vertical, com música local e localização real.
- **Skill 118:** entrega bio em 3 versões (3 linhas), campo Nome do perfil com palavra de nicho, destaques, posts e legendas. Legenda de produto cita o produto pelo nome.
- **Skill 119:** divisão sugerida de 8 P, 6 PP, 5 A e 5 R, com Produto nunca acima de metade.
  - Aviso de publicação: o mosaico fica espelhado. O post 01 é o primeiro a subir e acaba no canto inferior direito. Publicar de trás para frente ou montar o quadro de baixo para cima.

---

## 8. Técnicas extras dos vídeos VTURB

Todos os resumos têm a ressalva de transcrição automática e fim truncado. Os exemplos e números abaixo são de infoproduto e Nutra, não de dropshipping. A transferência para a BaseX é minha inferência.

**Marconi Romulo, "A Fórmula Dos Criativos Que Vendem Milhões" (2026-10-27):**
- Criativo = gancho, corpo (qualifica) e CTA.
- Ranking de formatos (2026): react com tela verde ou dividida, receita ou faça-você-mesmo, caixa de perguntas, locução com imagens de arquivo, podcast.
- Ranking de ganchos: review/teste, polêmica (com frase de transição), direto.
- Alerta: clickbait visual não funciona mais em vídeo.
- Microlead de cerca de 1 minuto congruente com o início da VSL.
- Manter biblioteca de formatos antigos para reativar.

**Matheus Lourenço, "Criando Criativos Para Infoprodutos" (2026-09-01):**
- Criativo é um setor, não tarefa do copywriter. Passadeira semanal: copy na terça, gravação na quarta, edição até sexta ou sábado, teste na segunda.
- Planilha com nomenclatura V1, V2…
- Três levas: validação, escala e manutenção. Manutenção usa microvariações e voz clonada no ElevenLabs.
- Protocolo de 10 verticais e 10 horizontais.
- O especialista pode notar padrões na própria gravação (óculos retinham mais, por exemplo).

**Guilherme Serraglio, "Criativos White" (2026-07-28):**
- Ordem de decisão: ângulo ou big idea, depois formato, depois estrutura.
- Conteúdo: mecanismo do problema, mecanismo da solução e prova (autoridade é opcional).
- **Nunca encerrar na primeira CTA:** mais argumentos, segunda e terceira chamada e **banner final de 10 segundos**. Ele diz que melhora o CTR sempre.
- Variações em ordem de prioridade: 3 a 5 ganchos novos, adaptação criativa (mesma copy em outro formato, a que "gera mais resultado"), SMDW (same message, different words), copy upgrade.
- Criativos virais saturam em cerca de 2 semanas. Os de prova direta rendem menos por dia e duram meses.
- Formato "guruzão" é "o inimigo" para quem não é conhecido.

**Bruna Campolina, Luísa e Bruna Rodrigues, "Criativos que vendem 1M/dia" (2025-09-09):**
- Pirâmide de variação: big idea, formato, avatar, estrutura invisível e por último CTA.
- "O hook vende a visualização do corpo, o corpo vende a visualização da VSL."
- Criativo sem CTA, terminando em curiosidade, pode funcionar. Mais da metade da leva de teste de oferta deve ser material muito padrão ou validado.
- Ganchos contraintuitivos, polêmicos e de "perrengue cobiçado".
- Trocar apenas o avatar já levou um criativo de 100 mil para 1 milhão por dia (declaração delas).

**Anthony Carreiro, "Fórmula 7D/dia" (2025-07-29):**
- "Bater o controle" em 4 etapas:
  1. Expandir benefícios.
  2. Valor material no CTA, com reason why.
  3. Dois bullets de curiosidade após o primeiro CTA.
  4. Segundo CTA no final.
- "Adicionar em vez de substituir."
- Hook visual é "50% do anúncio".
- Lateralizar na ordem: spammar hooks visuais (5 ou 6 no mínimo), empilhar ganchos, trocar avatar e por último o formato.
- Em teste de oferta: 80% previsibilidade e 20% escala.
- "O volume compensa a qualidade."

**Tiago Filemon, "Criativos Que Vendem Milhões Na Prática" (2024-06-11):**
- Criativo "tem o papel que a headline tinha" e não deve parecer anúncio.
- Lista de ângulos começando por lead, história, mecanismo do problema e da solução.
- Corpo em AIDA e revisão por elementos.
- Três formas de modelar: preguiçosa, estudiosa ("estrutura invisível") e "crazy" (adaptar de outro nicho).
- "A cópia arrogante é a que assume que vai ser lida."
- Testar formato rende mais que trocar aberturas.

**Gabriel Figueiredo, "Edição DR" (2025-12-23)**, o mais próximo de parâmetros de edição:
- Teste cru primeiro: avatar e áudio, no máximo um gancho visual.
- Pré-lipsync no CapCut (cortar mãos na boca, olhares, cortes bruscos) e depois lipsync no Dream Face.
- Áudio em blocos pequenos (ElevenLabs ou MiniMax).
- Táticas de retenção: cronômetro que acelera, empilhar benefícios na tela, ancoragem visual de preço (antigo em vermelho, novo em verde), borrar o "terceiro ingrediente".
- Trilha mais baixa no mecanismo e épica na oferta.
- Proporção de 70% do que já funciona e 30% de novidade (3 ganchos conservadores e 1 arriscado).
- "O editor DR é um copywriter que trabalha com imagem."

---

## 9. Lacunas, contradições e práticas de risco

### Lacunas
- **Edição dinâmica sem parâmetros:** não há ritmo em segundos por corte, estilo de legenda, fonte de música nem ferramenta de edição indicada (CapCut só aparece nas skills 31 e 141 para legenda e música). Os parâmetros mais concretos vêm do vídeo do Gabriel.
- **Sem custos de creator real nem de influenciador:** apenas o exemplo de R$ 100 de cashback e custo de produto e envio. Não há percentual de comissão.
- **Sem exemplos de copy por formato** nem roteiros-modelo prontos por formato. Existe só o template de saída da skill 60.
- **Duas taxonomias paralelas** sem ponte escrita:
  - 4 tipos de impacto (UGC, Influencer, Institucional, Estático) na distribuição.
  - 12 formatos mais 4 ganchos no lote.
  - Falta dizer como "Institucional" e "Estático" se mapeiam nos 12.
- **Definições de Viral, Unboxing e VSL** são curtas ("só quando claramente for isso").
- **Fadiga:** sem critério numérico de fadiga (frequência, queda de CTR) no BaseX.
- **Divergência de limiar de "dias no ar":** ver seção 1.
- **Hook de preço (tensão interna):**
  - `Estrutura Estratégica` mostra "Relógio elegante por menos de R$199!" e "Nautilus 149 + Frete grátis" como bons.
  - `Captação por celular` manda não citar preço nos takes falados.
  - A skill 138 manda que a primeira linha do anúncio não tenha preço nem percentual (o número vai no título do link).
  - A skill 120 manda que a venda esteja nos 125 primeiros caracteres. Falta uma regra que reconcilie as quatro.
- **Instagram, divisões de PPAR diferentes:** o playbook sugere 30/30/20/20 (7-8, 7-8, 4-5, 4-5) e a skill 119 usa 8/6/5/5.
- **Reels:** o playbook diz "recomendado, não obrigatório", e o mínimo da nota 01 lista "alguns Reels".
- **Faixa de seguidores de influenciador:** 10 a 100 mil na remuneração e 5 a 100 mil na nota de embaixadores.
- **Fontes não lidas:**
  - `Sk/114`, `Sk/137` e `Sk/115`.
  - A nota "Processo de precificação" (citada por links).
  - O trecho final do Playbook Instagram (checklist e ferramentas).
  - A maior parte do `Doc Identidade` (PDF visual: arquétipos Criador, Herói e Cuidador, tipografia serifada vs sans, "régua alta vs baixa").
- **Resumos VTURB truncados:** vários terminam no meio de frase antes da parte técnica (ganchos e corpo). Os números vêm de legenda automática e podem estar errados.

### Práticas de risco (marcar antes de usar)
1. **Playbook Instagram (PDF) contradiz as skills e notas internas** (`texto/Playbook Instagram Europa, BaseX.md` contra `Instagram/Perfil da Loja/01`, `Sk/118` e `Sk/119`). O PDF recomenda:
   - Comprar 12 a 15 mil seguidores.
   - Montar reviews e comentários "fake profissional" com foto aleatória do Pinterest e nome inventado, e caixinha de perguntas "auto-respondida" ("você não está enganando ninguém").
   - Simular idade da marca com posts de "Black Friday 2024" e bio "Instagram secundário, antigo tinha 215k".

   As skills 118 e 119 e a nota 01 **excluem** isso. Citam a diretiva Omnibus (UE 2019/2161, aplicável desde 28/05/2022), em que avaliação falsa e endosso comprado são prática comercial enganosa, com teto de multa de pelo menos 4% do faturamento anual no país da infração. Citam também o risco de derrubada da conta ligada ao gerenciador de anúncios. Trate o PDF como não alinhado ao pack atual nesses pontos.
2. **"Dono fingindo cliente"** (`CC/03`, caso Rafael Paloski): endosso simulado, mesma família de risco da Omnibus. O mesmo vale para UGC "mascarado de orgânico" sem identificar a natureza, se o conteúdo fizer afirmações de cliente.
3. **Influenciador e abordagem:**
   - Persuasão velada e "falsa confirmação" no script de abordagem.
   - O "esquecer de citar onde comprou" e o uso do produto "sem menção à marca ou parceria" nos dias 3 a 7 caracterizam publicidade oculta, o que a nota chama de "percepção de uso real e espontâneo". Em UE e Brasil pode exigir sinalização de publicidade. A nota não menciona isso. É uma inferência minha, validar com a regra local antes de executar.
4. **Meta e saúde:** claims de saúde, antes e depois, garantia irreal e atributo pessoal derrubam o anúncio (`Sk/60`, `Sk/120`, `Sk/139`). O copy tem de passar na checagem antes de subir.
5. **Marca de terceiro** na peça refeita: o gate é bloqueante (`Sk/108`, `.claude/rules/formatos-de-criativo.md`). Já houve peça aprovada em miniatura com a marca do concorrente na caixa. A dublagem também pode devolver o nome do concorrente na fala.
6. **Automação:**
   - A Biblioteca de Anúncios devolve 403 no WebFetch, então usa-se Claude Browser.
   - Mais de 2 abas no ChatGPT bloqueia a conta por mais de 1 hora.
   - `aplicar-marca.mjs` e o lipsync são cobrados por uso.
   - Coleta muito rápida em Biblioteca de Anúncios arrisca bloqueio.
7. **Atenção a dados internos:** a skill 43 manda abrir o anúncio pelo link quando o texto do `anuncios.json` vem truncado (guarda só 14 linhas). Briefing raso gera copy "chutada".
8. **Vídeos VTURB:** casos de faturamento (milhões por dia) são autodeclarados, de operações grandes de Nutra e infoproduto. Não substituem teste próprio em dropshipping europeu.
