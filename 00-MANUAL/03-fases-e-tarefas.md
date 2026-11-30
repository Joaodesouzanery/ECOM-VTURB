# 3. Fases e tarefas da operação

Roteiro em 13 fases, com **tarefas**, **entregável**, **quem faz** (Você / Claude+skill) e **fonte**. Os prazos são os que aparecem nos arquivos; onde não há, a estimativa está em [04](04-custos-e-prazos.md). Aprofundamentos: [07 Produtos](07-produtos.md) · [08 Fornecedores e operação](08-fornecedores-e-operacao.md) · [09 Criativos, copy e vídeo](09-criativos-copy-e-video.md) · [10 Fluxograma geral](10-fluxograma-geral.md). Legenda de skills: `/comando` = comando do vault SistemaBaseX.

```mermaid
gantt
    title Cronograma de referência (6 a 8 semanas)
    dateFormat  YYYY-MM-DD
    axisFormat  Sem %W
    section Base
    1 Nicho + países + minerar      :a1, 2026-01-05, 7d
    2 Marca + preço + oferta        :a2, after a1, 7d
    3 Fornecedor + loja + tema      :a3, after a2, 10d
    section Preparação
    4 Criativos + vídeo + Instagram :a4, after a2, 14d
    5 BM + pixel + aquecimento      :a5, after a3, 10d
    section Mercado
    6 Testes (campanhas gaveta)     :a6, after a5, 10d
    7 Otimização CRO + 1ª escala    :a7, after a6, 14d
```

---
## Fase 1 – Nicho, países e mineração
| Tarefa | Detalhe | Quem / fonte |
|---|---|---|
| Entender a regra | **Produto/oferta primeiro, nicho depois**; só produto **estabelecido** no mercado tradicional; ter **gap de preço** e/ou de demanda; **micronichado** para a 1ª operação | Você · `Estratégia & Nicho` |
| Escolher o nicho | Acervo de nichos do repositório (`basex-di3.pages.dev/nichos`, **não disponível aqui**) + 4 fontes de ideia (loja antiga, loja-espelho, senso comum/persona, mercado puro) | `/acervo-nichos`, `/dossie-do-nicho` |
| Países | Rede em inglês (UK/EUA) → FR, DE, ES; tom de copy por país | [[Doc Escolha de Paises]] |
| Minerar | `/minerar-concorrentes Vou vender [nicho] em [países]… máximo 10 lojas` → Central (abas Mercado/Referências/Banco/Produtos/Site/A marca/Criativos/Tráfego/Tasks); votar **Usar/Descartar** | Claude · [[Aula 1 - Mineração e Marca - Passo a passo]] |
| Filtros de loja | 50–200 anúncios ativos, preço mediano 49–79, loja de coleção (≥20 produtos), oferta com contexto | `fontes/fatos-sistema-basex.md` §3.2 |
| Raio-X | `/raio-x-concorrente` nas lojas **Usar**: o que se repete em 2+ lojas = padrão, em 1 = hipótese; conta de anúncios (no ar/desligados); banco de criativos (≥90 dias no ar = vencedor); produtos e CSV | Claude |
**Entregável:** nicho decidido (`Minhas Lojas/Meus nichos.md`), Central montada. **Prazo (fontes):** viabilidade 2–5 dias (cerca de 3 dias por candidato); minerar 4 termos em 3 países 5–8 min; coleta de criativos de um concorrente 1–4 min.

## Fase 2 – Marca e identidade
| Tarefa | Detalhe |
|---|---|
| Persona | Para quem vendo, idade/momento, faixa de preço, como quer ser vista, medo de errar; fecha com a dor principal ("e daí?" três vezes) e 3 frases reais de quem compra |
| Nome | 5–8 candidatos → 3 finalistas; não pode lembrar nenhuma referência; **não confere domínio nem marca registrada** (conferir à mão) |
| Identidade | Arquétipo (Criador/Herói/Cuidador, 1–3 sem opostos); **3 paletas** com 2 fontes e contraste medido (≥4,5 texto, ≥3 título); logo, favicon, símbolo (`/logo-favicon-e-simbolo`); tom de voz |
| Apresentação | `/apresentar-nova-marca` monta a apresentação inteira na aba "A marca" da Central |
**Fontes:** [[Doc Identidade]], [[Aula 1 - Mineração e Marca - Passo a passo]]. O gate de identidade "não pode ser pulado" (custou 3 voltas de tema numa operação real).

## Fase 3 – Preço, oferta e produtos
1. **Precificar antes de montar a loja:** custo com frete × 2,86–3,33; classificação da margem (<20% reprovado; 25–29,9% aprovado; 30–34,9% sweet spot) — `/precificacao-europa`, `fontes/fatos-sistema-basex.md` §3.5.
2. **Oferta com motivo e último dia**; compare-at 150–200% do preço; **AOV obrigatório** (orderbump, cross-sell, upsell, **bundle/kit**: 2 un. a ticket × 1,7–1,8, 3 un. a × 2,4–2,6).
3. **Seleção de ~6 produtos**, cada um com papel na escada de valor (`/selecao-de-produtos`).
4. Calcular **CPA ideal (30% do ticket), CPA máximo e caixa de teste** (CPA × 12 + fixos).
**Entregável:** planilha de preço/margem/CPA por produto.

## Fase 4 – Fornecedor (o curso: Módulo 5)
| Passo | Detalhe |
|---|---|
| Conta nos 4 | **SIHI, FFOrder, FlowBorder, Wiio**: instalar o app na Shopify, liberar acesso, criar a conta, conferir a loja conectada |
| Cotar | Pelo menos **3 fornecedores**, custo **em dólar com frete incluso** na faixa que será comprada (1, 10, 50, 100 un.), só **DDP** fecha custo cheio |
| 1ª mensagem | Às **22h de Brasília** (9h na China): preço de 1, 2 e 3 unidades, frete/prazo por país, dias para despachar, envio **sem nota e sem a marca deles**, melhor preço com volume esperado, link da loja |
| Cobrança | Noite seguinte, mensagem nova; 2 dias depois, pedir só o preço de 1 unidade com frete para o país principal. **Nunca repetir a mesma mensagem** |
| Fluxo de pedido | cliente compra → pedido no painel → **você paga** → fornecedor despacha → rastreio volta para a Shopify. Pedido não pago não sai |
**Fonte:** [[Aula Fornecedor - Slides]], `Fornecimento/*` (AliExpress "não é mais viável"; agentes privados só com escala).

## Fase 5 – Loja Shopify (Aula 2 – Site)
Ordem recomendada (`fontes/fatos-documentos-do-curso.md` §9): pasta da operação no Drive → criar a loja e trocar o nome interno para a marca → ligar o Claude (conector, CLI, navegador; **senha nunca no chat**) → escolher tema (5 prontos: vestuário masc./fem., acessórios masc./fem., coringa) → importar produtos (CSV) → fotos → coleções → **domínio + e-mail (Zoho)** → `/shopify-worldwide-setup` (políticas, 6 mercados, 81 países, 34 zonas de frete; **sem volta, usar `--dry-run`**) → cookies/GDPR (Pandectes), rastreio/FAQ → apps (Meta pixel, Pandectes, Klaviyo, Clarity, ParcelPanel, Upsell) → oferta/kit → página de produto → avaliações → WebP → checkout → **revisão com compra de teste** (o `/cart/add.js` não pode dar "already sold out") → pagamentos e moeda local.
- **Regras duras:** loja de roupa/calçado **não sobe sem tabela de medidas**; confirmar as promessas de exemplo do tema (despacho 48 h, entrega 5–7 dias úteis, devolução 30 dias, nota 4,8 etc.) antes de anunciar; página `/pages/our-story` precisa existir; **direito de arrependimento de 14 dias na UE**.
- **Klaviyo:** checkout abandonado 30 min, carrinho 1 h, boas-vindas 5 min, navegação 4 h, pós-compra 3 dias, reativação 60 dias; desconto só no 4º toque (15%) e 5º (20%).
- **Prazo (fontes):** setup Shopify 2–3 h; clonar tema ≈ 50 min; domínio na Shopify 20–40 min.

## Fase 6 – Criativos, copy e edição de vídeo
**Princípios** ([[Doc Criativos]], [[Doc Copy]], `Go to market/Criativos`):
- **Hook (1–3 s) → Desenvolvimento → CTA.** O 1º take tem movimento; narração e imagem começam juntas; mostrar o produto em uso real e o **resultado**, não o item.
- **Estrutural** (qualifica: site, Instagram, câmera profissional) × **GTM** (atrai: celular, UGC, edição rápida, parece orgânico). Muito produzido como único tipo contrasta com o feed.
- **Copy:** 6 perguntas (o que é, por que importa, como funciona, que prova, que risco removo, por que agora); `/copy-anuncios` gera 5 textos, 5 títulos, 5 descrições (sem inventar prova social; **sem travessão**).
- **Matriz ângulos × formatos:** ângulo = a razão de comprar (preço, presente, status, prova); formato = como aparece (UGC, review, unboxing, imagem com preço cortado). 12 formatos e 4 ganchos na taxonomia da casa.
- **Distribuição por formato** (exemplo): UGC 25%→40%→50%; Influencer 25%→20%→20%; Institucional 25%→20%→15%; Estático 25%→20%→15% (teste → otimização → expansão).

**Edição de vídeo (o que as fontes dizem):**
| Etapa | Como |
|---|---|
| Captação | **Celular**, luz natural, sem zoom; gravar **sem áudio** e narrar por cima (reaproveita); estilos POV, Review, Unboxing; **sem citar preço nos takes falados** |
| Edição dinâmica | Cortar pausas entre falas e cortar no ritmo da informação; destino manual no **CapCut** (legenda e CTA) |
| Briefing a partir de vídeo | `/briefing-criativos`: transcreve (faster-whisper), corta em hook/desenvolvimento/CTA com o segundo exato, devolve 4 variações de hook e roteiro adaptado (precisa Node 20, ffmpeg, Python; modelo médio ≈ 1,4 GB) |
| UGC com IA e voz | `/31 UGC com IA no Higgsfield` (US$ 40/mês), `/141 Voz e Lipsync` (ElevenLabs US$ 5, sync.so US$ 5; lipsync ≈ R$ 0,33–0,87 por segundo de rosto) |
| Variar | Um criativo validado vira "50 variações" (mudar 1 palavra do hook, 1 cena, 1 música); anúncio cansa em 2–3 semanas |
| Reels do Instagram | 1–2 por semana, 1–2 h/semana de edição |
**Lacuna:** não há skill de montagem/edição; "esta skill não gera vídeo" (`/139`). O ensaio com pessoas reais, UGC contratado e modelos **não têm fluxo nem orçamento** nas fontes.

## Fase 7 – Instagram (Playbook Instagram Europa)
- **Por quê:** só ~10% dos leads clicam no perfil antes de comprar (Brasil 35–40%), mas ele precisa passar credibilidade.
- **5 pilares do perfil** e o **modelo PPAR**: Produto 30%, Pessoa usando 30%, Ambiente 20%, Respiro/design 20%.
- **MVP antes do tráfego:** **24 posts** (8 rolagens de 3), banco de **100 imagens** (30 já dão um feed inicial), **1 conceito de feed** escolhido antes, **3 destaques temáticos** (produto herói = 8 stories), foto, capa, bio com link e e-mail, stories ativos, seguir 60+ contas.
- **Ferramentas:** Miro, Canva, Pinterest (stack mínimo < US$ 15/mês); prova social profissional leva 4–6 h no Canva.
- ⚠️ O playbook também trata de seguidores comprados e prova social simulada; **o sistema novo proíbe** e há risco legal (ver [06](06-riscos-e-contradicoes.md)). O caminho seguro é **conteúdo real + clientes reais**.

## Fase 8 – Conta de anúncios, pixel e aquecimento
1. **Estrutura:** perfil pessoal (alguns meses de uso, **verificação em 2 etapas**) → **BM** (nome igual ao da loja; e-mail do domínio) → Página + Instagram profissional → **conta de anúncios** (fuso da **Europa**, moeda **BRL**; não mudam depois) → cartão internacional (Revolut) + 2º meio de pagamento → verificação do negócio e do **domínio**.
2. **Pixel:** **um por loja**; instalar pelo app Meta/Instagram **e** pelo tema (não colar nos dois sem cuidado: duplica eventos); API de conversões; conferir com **Meta Pixel Helper**; `/auditar-pixel`.
3. **Aquecimento de 10 dias (≈ R$ 150):** reconhecimento ABO 1-1-5 (R$10 × 3 dias, depois R$6) + tráfego ABO 1-1-5 (R$15 × 4 dias, depois R$6), sem preço/oferta; objetivo: mostrar a estrutura ao Meta, "bom pagador", baixar o CPM. Detalhe em [mapas-mentais](../02-BASEX/mapas-mentais-meta-ads/analise.md).

## Fase 9 – Testes (campanhas gaveta)
- **Testar é 80/20.** Países-teste: FR/UK/DE/ES com site e criativos **em inglês**.
- **Gaveta de imagens:** CBO 1-1-5, **R$ 100**, 4 dias, mata só o que gasta muito com métrica ruim.
- **Gaveta de vídeos:** ABO 1-3-1, **R$ 20**; mata CPC > R$ 5; 3 dias com CPC bom → joga 1 CPA ideal. Matou 2? Coloca 2 novos de R$ 20.
- **Bid cap** (ECOM/Bid Cap): lance = CPA de empate; orçamento alto com **limite de gasto** (exemplo R$ 5.000/dia, limite R$ 1.000); 3 vídeos + 2 imagens por conjunto; mundo todo **menos 77 países**; novos conjuntos a cada 2–3 dias.
- **Cortes:** CPM "na lua" (250+) → conferir aquecimento → trocar BM/CA/pixel; CPC/CTR ruim → trocar criativos.

## Fase 10 – Otimização do funil (CRO)
Metas: **conversão 1–2%**, **add to cart 10–20%**, **≥ 5 checkouts a cada 15 carrinhos**, 1–2 vendas a cada 10–20 carrinhos. Diagnóstico: CPC bom + ATC ruim → PDP; ATC bom + checkout ruim → bundle/desconfiança; checkout bom + compra ruim → gateway/preço. "Mexer o doce": UX sem bugs, velocidade, gatilhos (urgência, escassez, prova social, autoridade, reciprocidade, segurança), ofertas (progressivo 20/30/40%, sazonal, frete grátis, brinde), ferramentas (Clarity, Upsell, Katching Bundle). `/analisar-operacao` lê o .xlsx do Meta e acha o gargalo.

## Fase 11 – Escala
Só com **funil 100%**. **Vertical** (orçamento) e **horizontal** (criativos, ofertas, países em inglês → FR/ES/DE, lojas). **Conservadora:** CPA 7 dias < CPA máx → +20% até 3×/semana. **Agressiva:** ≥3 vendas → +50%/dobrar; >10 → duplicar 3×/5×/10×; melhores da semana em CBO 1-5-X R$ 500. Tipos: CBO escala, duplicação ABO, **Bid cap**, **Cost cap**. Sempre analisar 3/7/14 dias; testar novos anúncios toda semana. Escala é **margem ≥ 25%**.

## Fase 12 – Primeira venda e suporte
- **Primeira venda** (protocolo): validar (venda real, produto/variante/endereço/e-mail, **risco de fraude**, print) → cotar com FForder/Sihi/Wiio/Flowborder pelo WhatsApp da plataforma → escolher (preço, desconto por quantidade, qualidade, atendimento) → pedir para colocar na plataforma → **pagar** → guardar o agente como fornecedor padrão.
- **Suporte só por e-mail** (12–48 h), e-mail no rodapé e nas políticas; **9 templates**; degraus de negociação (negativa com cupom 60% → reenvio → 30% → 50% → total, cliente fica com o produto); metas: chargeback < 2%, reembolso < 5%; instalar **Return App + Parcel Panel no dia 1**; rotina diária em 3 blocos; revisão semanal na segunda.

## Fase 13 – Rotina e melhoria contínua
Rotina diária: números do Meta (3/7/14 dias), suporte, pedidos a pagar, criativos novos. Semanal: novos anúncios (vídeo, imagem, oferta), revisão de CPA/margem, lateralização. Mensal: DRE e caixa. Use o Claude como **consultor** (`/analisar-operacao`, skill de CPA) e atualize o repositório com o que aprender.
