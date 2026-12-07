# 14. Plano dia a dia: 30 dias para uma loja de dropshipping de marca (Europa)

Plano operacional de 30 dias para uma **marca** (micronicho, loja única, produto com experiência premium) que faz **dropshipping** via plataforma de agenciamento, com Meta Ads. Usa **somente** o que está no repositório; cada decisão cita o arquivo-fonte. Marcações: **[fonte]** = está no repo; **[inferência]** = conclusão minha ao juntar fontes (não está escrita); **verificar** = o repo não traz o valor. Custos em R$ conforme [04](04-custos-e-prazos.md) (€1 = R$ 6,20; US$1 = R$ 5,50).

> **Aviso de realismo [inferência].** O cronograma de referência do repo leva **6–8 semanas** até a 1ª escala ([04 §4.4](04-custos-e-prazos.md)). Em 30 dias dá para chegar ao **fim da fase de teste com uma decisão go/no-go**, não à escala garantida. O aquecimento tem 10 dias fixos ([mapas Meta Ads](../02-BASEX/mapas-mentais-meta-ads/analise.md)); por isso as gavetas começam no **dia 26**, não no 22. Os dias 22–25 são de produção e preparação durante o aquecimento. **Não há garantia de 1ª venda** ([04 §4.4](04-custos-e-prazos.md)).

> **Sem práticas enganosas.** Nada de seguidores ou reviews falsos, "idade de marca" simulada, urgência/escassez falsa, preço riscado inventado, conteúdo de influenciador sem rótulo de publicidade ([09 §9.9](09-criativos-copy-e-video.md), [06 §6.5](06-riscos-e-contradicoes.md), skill `compliance-ue`). Compare-at só se verdadeiro; oferta sempre com motivo e data reais ([07 §7.8](07-produtos.md)). Prova social = clientes reais.

**Skills do repo** usadas (em `.claude/skills/`): `operacao-consulta` (começar sempre por ela), `pesquisa-produto-nicho`, `cotacao-fornecedor`, `compliance-ue`, `analista-metricas-meta`, `suporte-cliente`, `basex-conhecimento`, `marketing-conhecimento`. Os comandos `/minerar-concorrentes`, `/raio-x-concorrente`, `/precificacao-europa`, `/selecao-de-produtos`, `/shopify-worldwide-setup`, `/auditar-pixel`, `/copy-anuncios`, `/analisar-operacao` pertencem ao vault SistemaBaseX ([03](03-fases-e-tarefas.md), [13](13-ferramentas.md)); **verificar** se estão instalados no seu ambiente. Busca no acervo: `python3 .rag/busca.py "tema" -k 6`.

---

## 1. Plano dia a dia

Legenda de custo: valores em R$ **no dia em que saem**; "0" = sem custo novo; "verificar" = o repo não traz o valor. Escolhi **Shopify mensal ≈ R$ 215** e o **domínio ≈ R$ 80/ano** pelo teto das faixas de [04 §4.1](04-custos-e-prazos.md) (há promoção de US$ 1/mês nos 3 primeiros meses em algumas páginas: verificar).

### Semana 1 (dias 1–7): nicho, produto e marca

| Dia | Tarefas (X, Y, Z) | Como / estrutura | Entregável | Custo aprox. R$ | Critério para passar |
|---|---|---|---|---|---|
| 1 | (X) Ler 01, 04 e 10; (Y) escolher cenário (enxuto/recomendado) e **teto de perda**; (Z) assinar Claude Pro e organizar a pasta da operação | [01](01-visao-geral.md), [04](04-custos-e-prazos.md), [10](10-fluxograma-geral.md); skill `operacao-consulta`; "pasta da operação" em [03 Fase 5](03-fases-e-tarefas.md) | Decisão de cenário + teto de perda escrito (só dinheiro que pode perder: [04 §4.3](04-custos-e-prazos.md)) | 100 (Claude Pro) | Teto de perda definido; capital de giro estimado (lacuna [capital-de-giro](lacunas/capital-de-giro.md)) |
| 2 | (X) 4 fontes de ideia; (Y) listar 5+ candidatos de nicho com 3+ lojas-modelo cada; (Z) palavras-chave nativas (EN + idioma de cada país) | [07 §7.1](07-produtos.md) (2 h, meta 5+ candidatos); skill `pesquisa-produto-nicho`; GPT para palavras-chave, não Google Tradutor | Lista de 5+ candidatos com lojas-modelo | 0 | 5+ candidatos com 3+ lojas cada |
| 3 | (X) Filtros: estabelecido, gap de preço/demanda, commodity; (Y) teste dos 30 s; (Z) cortar para 2–3 candidatos | [07 §7.2–7.3](07-produtos.md); skill `pesquisa-produto-nicho` | 2–3 candidatos que passaram em 2 de 3 do teste dos 30 s | 0 | Estabelecido + gap + passou em 2 de 3 (portão 1, [10](10-fluxograma-geral.md)); checklist de commodity: falhou em 3+ = descarta |
| 4 | (X) Minerar concorrentes (máx. 10 lojas) para o candidato líder; (Y) filtros: 50–200 anúncios ativos, preço mediano 49–79, loja de coleção ≥20 produtos; (Z) votar Usar/Descartar | `/minerar-concorrentes` ([07 §7.5](07-produtos.md)); alternativa própria: `ferramentas/minerador/minerar.py` e `shopify_loja.py` ([LEIA-ME](../ferramentas/minerador/LEIA-ME.md)) | Central do nicho com lojas marcadas "Usar" | 0 | 3 lojas "Usar" para o raio-X |
| 5 | (X) Viabilidade: 10+ operações (3–4 marcas tradicionais + 6–7 digitais); (Y) matriz Moscow; (Z) raio-X das 3 lojas (≥90 dias no ar = vencedor) | [07 §7.4–7.5](07-produtos.md); `/raio-x-concorrente`; Biblioteca de Anúncios via `meta_adlib.py` (precisa token e identidade verificada: [lacuna meta-apis](lacunas/meta-apis.md)) | Matriz Moscow + padrões repetidos em 2+ lojas | 0 | Você consegue executar **todos** os itens "Deve ter" (senão descarta o nicho: [07 §7.4](07-produtos.md)). O repo prevê ≈3 dias por candidato; comprimir em 2 é **[inferência]** |
| 6 | (X) Decidir micronicho; (Y) persona (dor principal, 3 frases reais); (Z) países-teste em inglês (UK/EUA → FR/DE/ES) | [07 §7.6](07-produtos.md), [01](01-visao-geral.md) (Escolha de Países); micronichada é a melhor para a 1ª operação ([07 §7.4](07-produtos.md)) | Nicho + persona + países em `Minhas Lojas/Meus nichos.md` | 0 | Cabe no caixa e no alcance (portão 1, [10](10-fluxograma-geral.md)) |
| 7 | (X) 5–8 nomes → 3 finalistas; (Y) conferir domínio e marca registrada **à mão**; (Z) arquétipo, 3 paletas com contraste (≥4,5 texto, ≥3 título), tom de voz | [03 Fase 2](03-fases-e-tarefas.md); `/logo-favicon-e-simbolo`; gate de identidade "não pode ser pulado" | Nome final, paleta, fontes, logo/favicon, tom; domínio comprado | ≈ 80 (domínio .com/ano; [04](04-custos-e-prazos.md)) | Nome não lembra referência existente; domínio livre; identidade fechada antes da loja |

### Semana 2 (dias 8–14): oferta, preço, fornecedor e loja

| Dia | Tarefas (X, Y, Z) | Como / estrutura | Entregável | Custo aprox. R$ | Critério para passar |
|---|---|---|---|---|---|
| 8 | (X) Seleção de ~6 produtos com papéis (herói, desejo, isca, recorrência, uso diário, emocional); (Y) achar o link exato do fornecedor; (Z) **22h de Brasília**: 1ª mensagem de cotação | `/selecao-de-produtos` ([07 §7.7](07-produtos.md)); mensagem em [08 §8.2](08-fornecedores-e-operacao.md); texto honesto do material (moissanita ≠ zircônia) | Lista de ~6 produtos + links + 1ª mensagem enviada | 0 | Cada produto com papel; descrição honesta do material |
| 9 | (X) Criar a loja Shopify com o nome da marca; (Y) instalar os 4 apps de fornecedor (SIHI, FFOrder, FlowBorder, Wiio) e criar contas; (Z) **22h**: cobrança com texto novo | [03 Fases 4–5](03-fases-e-tarefas.md), [08 §8.2](08-fornecedores-e-operacao.md); senha **nunca** no chat | Loja criada; 4 contas ligadas à loja | ≈ 215 (Shopify mensal; verificar plano e promoção) | Loja conectada aos 4 fornecedores; mensalidade dos agentes: verificar ([04 §4.5](04-custos-e-prazos.md)) |
| 10 | (X) Cotação formal a ≥3 fornecedores (1, 10, 50, 100 un.); (Y) 8 perguntas, incluindo **DDP**, envio sem marca, reenvio por defeito; (Z) tabela comparativa | skill `cotacao-fornecedor`; [08 §8.2](08-fornecedores-e-operacao.md); salvar em `06. Saídas/Cotação/{produto}-{data}.md` | Tabela comparativa com custo fechado em US$ (frete incluso) | 0 | ≥3 respostas; respostas "evasivas" marcadas, não estimadas. Espera típica 2–5 dias ([08](08-fornecedores-e-operacao.md)): este dia só dispara |
| 11 | (X) Tema Shopify (5 prontos), importar produtos (CSV), fotos e coleções; (Y) **22h**: 3ª mensagem (só preço de 1 un. para o país principal); (Z) decidir se pede **amostra física** | [03 Fase 5](03-fases-e-tarefas.md); amostra: [04 §4.2](04-custos-e-prazos.md) | Catálogo importado; decisão sobre amostra | Amostra: **[suposição do 04]** 300–600 (só no "recomendado"; prazo de chegada: verificar) | Fotos sem marca d'água de AliExpress/fornecedor (red flag crítico: [08 §8.6](08-fornecedores-e-operacao.md)) |
| 12 | (X) Escolher fornecedor padrão por produto; (Y) planilha de preço: custo ÷ (1−0,30−0,10−margem); (Z) fechar os **5 números** (preço, margem, CPA ideal, CPA máx, caixa de teste) | `/precificacao-europa`; fórmulas em [05 §5.1](05-formulas-e-metricas.md); oferta/AOV/bundle em [07 §7.8](07-produtos.md) | Planilha por produto + fornecedor padrão | 0 | **Gate preço**: margem ≥25% **e** custo ≤40% do ticket; senão renegociar → bundle → subir preço (nunca "aceitar 15%": [07 §7.8](07-produtos.md)) |
| 13 | (X) Domínio + e-mail `suporte@` (Zoho); (Y) `/shopify-worldwide-setup --dry-run` e só então aplicar (políticas, 6 mercados, 81 países, 34 zonas); (Z) revisar políticas com `compliance-ue` | [08 §8.5](08-fornecedores-e-operacao.md), [03 Fase 5](03-fases-e-tarefas.md); skill `compliance-ue`; ação **sem volta**, use `--dry-run` | Políticas no ar (reembolso com **14 dias de arrependimento por extenso**, frete, termos, `/pages/our-story`) | ≈ 0 (Zoho grátis; pago ≈ 5–6/mês) | **Um** prazo de entrega só, igual em tema, política e e-mail ([08 §8.5](08-fornecedores-e-operacao.md)). Revisão jurídica paga: verificar ([04 §4.5](04-custos-e-prazos.md)); IVA/DDP: [lacuna iva-oss-ddp](lacunas/iva-oss-ddp.md) |
| 14 | (X) Apps: Meta pixel, Pandectes (GDPR), Klaviyo, Clarity, ParcelPanel, Return App; (Y) PDP com bundle/oferta; (Z) **compra de teste** por país-alvo | [03 Fase 5](03-fases-e-tarefas.md), [08 §8.7](08-fornecedores-e-operacao.md); `/cart/add.js` não pode dar "already sold out" | Loja revisada, pronta para tráfego | 0 a verificar (Pandectes/Upsell/avaliações: preço não consta; Klaviyo grátis até 250 perfis) | **Gate loja** ([10](10-fluxograma-geral.md)): compra de teste sem erro em cada país; promessas do tema conferidas; tabela de medidas se for roupa/calçado |

### Semana 3 (dias 15–21): criativos, Instagram, BM + pixel + aquecimento de 10 dias

Aquecimento: dias 16–25 (10 dias). Custo diário somado: reconhecimento R$ 10 (dias 1–3) e R$ 6 (4–10); tráfego R$ 15 (dias 4–7) e R$ 6 (8–10); total ≈ R$ 150 ([mapas](../02-BASEX/mapas-mentais-meta-ads/analise.md)).

| Dia | Tarefas (X, Y, Z) | Como / estrutura | Entregável | Custo aprox. R$ | Critério para passar |
|---|---|---|---|---|---|
| 15 | (X) Perfil pessoal com 2FA → **BM** (nome = loja, e-mail do domínio) → Página + Instagram profissional; (Y) conta de anúncios (**fuso Europa, moeda BRL**, não mudam depois) + cartão internacional + 2º meio de pagamento; (Z) verificar domínio, instalar **um** pixel (app + tema sem duplicar), `/auditar-pixel` | [03 Fase 8](03-fases-e-tarefas.md); Meta Pixel Helper | BM/CA/pixel prontos; 5 imagens estilo Instagram (sem CTA/preço) para o reconhecimento | Cartão internacional (Revolut): verificar | Pixel conferido (app + tema) = portão 4 ([10](10-fluxograma-geral.md)). **Depende da Meta** (ver §5) |
| 16 | (X) **Aquecimento dia 1**: campanha de reconhecimento ABO 1-1-5 (5 imagens, sem preço/destino); (Y) conceito de feed (1 de 4) e banco de imagens; (Z) começar rotina diária (§2) | [mapas §1](../02-BASEX/mapas-mentais-meta-ads/analise.md); [09 §9.8](09-criativos-copy-e-video.md) | Campanha ativa; conceito de feed escolhido | 10 | Anúncios aprovados e entregando; sem venda esperada (7 dias sem campanha de vendas) |
| 17 | (X) Instagram: 12 dos 24 posts (PPAR 30/30/20/20); (Y) foto, capa, bio com link e e-mail; (Z) seguir 60+ contas reais | [09 §9.8](09-criativos-copy-e-video.md), [03 Fase 7](03-fases-e-tarefas.md); skills 118/119 do vault | Perfil com metade do feed | 0 a ≈ 80/mês (stack Miro/Canva/Pinterest <US$ 15; opcional) | Só conteúdo real; **sem comprar seguidores** nem simular idade da marca |
| 18 | (X) Gravar/produzir 2 vídeos + 3 imagens para o aquecimento de tráfego; (Y) 2º criativo de tráfego com destino na home, sem preço; (Z) conferir CPM | [mapas §1](../02-BASEX/mapas-mentais-meta-ads/analise.md); celular, luz natural, sem zoom ([03 Fase 6](03-fases-e-tarefas.md)) | 3 imagens + 2 vídeos prontos | 10 (reconhecimento dia 3); IA opcional: Higgsfield ≈ 225/mês | CPM <250 (alarme: conferir aquecimento; [05 §5.2](05-formulas-e-metricas.md)) |
| 19 | (X) **Aquecimento dia 4**: reduz reconhecimento para R$ 6 e liga **tráfego** ABO 1-1-5 (R$ 15); (Y) Instagram: posts 13–24; (Z) 3 destaques temáticos (produto herói = 8 stories) | [mapas §1](../02-BASEX/mapas-mentais-meta-ads/analise.md); [09 §9.8](09-criativos-copy-e-video.md) | 24 posts + destaques; campanha de tráfego ativa | 21 (6 + 15) | Feed completo antes de qualquer campanha de vendas ([03 Fase 7](03-fases-e-tarefas.md)) |
| 20 | (X) Raio-X dos criativos minerados (≥90 dias = vencedor); (Y) matriz **ângulo × formato** com tags de formato e gancho; (Z) planejar 3 vídeos + 2 imagens (1º lote fiel ao que já funciona) | [09 §9.1–9.6](09-criativos-copy-e-video.md); `/briefing-criativos`; [09 §9.5](09-criativos-copy-e-video.md) (distribuição de formatos) | Matriz com roteiros de 3 vídeos + 2 imagens | 21 | Cada criativo com ângulo, formato, gancho (sem tag "o teste seguinte não aprende nada") |
| 21 | (X) Produzir os 3 vídeos (hook 1–3 s → desenvolvimento → CTA) + 2 imagens; (Y) copy: 6 perguntas, 5 textos/títulos/descrições; (Z) **revisão de semana**: custo, pixel, loja | `/copy-anuncios`; [09 §9.3–9.4](09-criativos-copy-e-video.md); skill `compliance-ue` | Criativos de gaveta v1 em pasta + revisão da semana 3 | 21 | Sem claims de saúde, antes/depois ou garantia irreal ([09 §9.9](09-criativos-copy-e-video.md)); sem preço nos takes falados |

### Semana 4 (dias 22–30): gavetas de teste, CRO, primeira escala e suporte

| Dia | Tarefas (X, Y, Z) | Como / estrutura | Entregável | Custo aprox. R$ | Critério para passar |
|---|---|---|---|---|---|
| 22 | (X) Revisar criativos com `compliance-ue`; (Y) legendas e CTA no CapCut; (Z) criar variações (1 elemento por vez: hook, cena, música) | [09 §9.4, §9.6](09-criativos-copy-e-video.md) | Lote final de gaveta (3 vídeos + 2 imagens) | 21 | Todos os criativos com tag de formato/gancho e rotulagem correta de publicidade |
| 23 | (X) Suporte: e-mail `suporte@`, 9 templates, escalada em 3 níveis; (Y) Return App + ParcelPanel ativos (`/rastreio`); (Z) Klaviyo: abandono de checkout 30 min, carrinho 1 h, boas-vindas 5 min | skill `suporte-cliente`; [08 §8.7](08-fornecedores-e-operacao.md), [03 Fase 5](03-fases-e-tarefas.md) | Central de suporte pronta; fluxos Klaviyo | 12 + stack de suporte (começa grátis; teto ≈ 330/mês: [04](04-custos-e-prazos.md)) | Não adotar táticas de "cliente desiste" nem negar arrependimento de 14 dias ([08 §8.8](08-fornecedores-e-operacao.md)) |
| 24 | (X) CRO de base: Clarity, velocidade, WebP, PDP, bundle; (Y) conferir checkout e pagamentos em moeda local; (Z) 2ª compra de teste | [mapas §5](../02-BASEX/mapas-mentais-meta-ads/analise.md); [03 Fase 10](03-fases-e-tarefas.md) | PDP/checkout sem bugs | 12 | Sem erro de compra por país; sem prazo contraditório |
| 25 | (X) **Último dia de aquecimento** (R$ 6 + R$ 6); (Y) revisão pré-gaveta: CPM, pixel, caixa de teste; (Z) montar a campanha de imagens (CBO 1-1-5) **sem ligar** | [mapas §1](../02-BASEX/mapas-mentais-meta-ads/analise.md); [05 §5.2](05-formulas-e-metricas.md) | Aquecimento concluído; campanhas montadas | 12 | **Gate conta** (portão 4): 10 dias cumpridos, CPM <250, pixel ok. CPM "na lua": trocar BM/CA/pixel só depois de aquecer 100% ([06 §6.4](06-riscos-e-contradicoes.md)) |
| 26 | (X) **Gaveta de imagens dia 1**: CBO 1-1-5, R$ 100/dia, 4 dias; (Y) mata só o que gasta muito com métrica ruim; (Z) rotina diária (§2) | [mapas §2](../02-BASEX/mapas-mentais-meta-ads/analise.md), [03 Fase 9](03-fases-e-tarefas.md); países-teste com site/criativos em inglês | Campanha ativa, 5 imagens | 100 | Entrega sem reprovação; CPC e ATC monitorados |
| 27 | (X) **Gaveta de vídeos dia 1**: ABO 1-3-1, R$ 20 por conjunto (≈ R$ 60/dia); (Y) matar vídeo com CPC > R$ 5; (Z) repor 2 mortos com 2 novos de R$ 20 | [mapas §2](../02-BASEX/mapas-mentais-meta-ads/analise.md); [09 §9.5](09-criativos-copy-e-video.md) | Campanha de vídeos ativa | 160 (100 + 60) | Vídeos com CPC ≤ R$ 5 seguem; 3 dias com CPC bom → joga 1 CPA ideal |
| 28 | (X) Ler 3 dias; (Y) funil: ATC 10–20%, ≥5 checkouts a cada 15 carrinhos, conversão 1–2%; (Z) **1ª venda?** aplicar Protocolo da Primeira Venda | `analista-metricas-meta`; [08 §8.4](08-fornecedores-e-operacao.md) (validar fraude → cotar → **pagar** → fornecedor padrão); [05 §5.2](05-formulas-e-metricas.md) | Diagnóstico por etapa do funil | 160 | Venda real validada (variante, endereço, risco de fraude) **antes** de pagar o fornecedor |
| 29 | (X) Cortar/manter por métrica; (Y) corrigir o gargalo (CPC bom + ATC ruim → PDP; ATC bom + checkout ruim → bundle/confiança; checkout bom + compra ruim → gateway/preço); (Z) novas variações do melhor criativo | [03 Fase 10](03-fases-e-tarefas.md); `/analisar-operacao` | Lista cortar/manter/variar + 1 teste de CRO | 160 | Mudar 1 coisa por vez para saber o que funcionou |
| 30 | (X) Fechar gavetas (imagens 4 dias; vídeos 3–4 dias); (Y) **gate de escala**; (Z) revisão do mês: DRE, caixa, suporte, plano do mês 2 | [10 portões 5–7](10-fluxograma-geral.md); escala conservadora +20% até 3×/semana se CPA 7 dias < CPA máx ([mapas §3](../02-BASEX/mapas-mentais-meta-ads/analise.md)) | Decisão: escalar / otimizar / pivotar produto | 60 (4º dia de vídeos; opcional) | Ver gates §3. **Escala só com funil 100% e CPA < CPA máx**; não escalar prejuízo ([06 §6.4](06-riscos-e-contradicoes.md)) |

---

## 2. Checklist diário (rotina inspirada no "agente das 6 h")

**Origem da ideia [fonte]:** no vídeo "Ele Largou Tudo Para Viver De IA…" (Rafael Milagre, #156, `01-VTURB/conhecimento/2026.md`), a IA roda às 6 h da manhã, varre as últimas 24 h e entrega um resumo com o que vale a pena. **A adaptação para Meta/Google/TikTok/Shopify é [inferência]**: o repo não traz esse agente pronto. Para a operação de ads, a rotina diária de [03 Fase 13](03-fases-e-tarefas.md) é: números do Meta (3/7/14 dias), suporte, pedidos a pagar, criativos novos.

### Bloco 1: relatório da manhã (≈ 6 h, 15–20 min; vale desde o dia 16)
| Passo | Como | Fonte |
|---|---|---|
| 1. Puxar Meta | `python3 ferramentas/minerador/meta_insights.py act_SEU_ID --dias 3 --nivel ad` e repetir com `--dias 7` e `--dias 14` (o script aceita 3, 7, 14, 28, 30, 90; outro valor cai em 7). Saída: gasto, CPM, CTR, ATC, compras, CPA por campanha/conjunto/anúncio. Token em `.env`, com `ads_read`, **renovar a cada 60 dias; nunca colar no chat** | [LEIA-ME do minerador](../ferramentas/minerador/LEIA-ME.md), [lacuna meta-apis](lacunas/meta-apis.md) |
| 2. Google / TikTok / Shopify | **O repo não tem leitor desses três** (`shopify_loja.py` lê só loja pública, não seus pedidos). Exporte manualmente (CSV/xlsx) o que for usar. Google só entra se houver caixa (sem Merchant: US$ 10 por campanha; Demand Gen 80%, PMax remarketing 15%, Pesquisa 5%). TikTok: fora do plano de 30 dias [inferência] | [04 §4.2](04-custos-e-prazos.md), `fontes/fatos-sistema-basex.md` §5 (lacunas) |
| 3. Analisar | Colar números + preço/margem na skill **`analista-metricas-meta`**: calcula CPA ideal (30% do ticket) e CPA máx, aplica as regras e devolve diagnóstico e próxima ação. `/analisar-operacao` lê o .xlsx do Meta e acha o gargalo | `.claude/skills/analista-metricas-meta/SKILL.md`, [05](05-formulas-e-metricas.md) |
| 4. Separar em 3 listas | **Escalar / Observar / Cortar** (tabela abaixo) | [mapas §3](../02-BASEX/mapas-mentais-meta-ads/analise.md) |

**Regras para separar [fonte; a divisão em 3 listas é inferência]:**
| Lista | Condição | Ação |
|---|---|---|
| **Escalar** | Fase de escala: CPA 7 dias < CPA máx, funil 100%, margem ≥ 25% | +20% até 3×/semana; ≥3 vendas com CPA bem abaixo do máx: +50% ou dobrar (piorou 2–3 dias, volta) |
| **Observar** | Gasto ainda baixo; 3 dias com CPC bom; CPA próximo do máx; menos de 3 vendas | Esperar 2–3 dias; **não mexer no que não tem dado**; ver 3/7/14 dias, não 1 dia |
| **Cortar** | Vídeo com CPC > R$ 5; imagem que gasta muito com métrica ruim (CBO: só os de gasto alto); CPA 7 dias > CPA máx (−10% até 3×/semana) | Pausar o anúncio; repor com criativo novo; **CPM > 250**: conferir aquecimento, depois BM/CA/pixel |
| **Alarmes** | CTR de link < 1%; frequência > 2,5 em 7 dias; quebra PageView × clique > 30%; ATC fora de 10–20% | Diagnosticar no funil ([05 §5.2](05-formulas-e-metricas.md)) |

Antes do dia 26 (sem campanha de vendas) o relatório serve só para **CPM, CPC e aprovação dos anúncios**; não há CPA para decidir.

### Bloco 2: operação (mesmo dia)
- 9–11 h: ler e categorizar e-mails, aplicar template de `suporte-cliente`. 14–16 h: processar pedidos do dia anterior, **pagar** o fornecedor (pedido não pago não sai), enviar rastreio, cobrar fornecedor se >48 h. 17–18 h: revisar escalados ([08 §8.4](08-fornecedores-e-operacao.md)).
- Pedido novo: validar risco de fraude **antes** de pagar o fornecedor ([08 §8.4](08-fornecedores-e-operacao.md)).
- Anotar o aprendizado (o que cortou/escalou e por quê) no repositório ([03 Fase 13](03-fases-e-tarefas.md)).
- **Segunda-feira:** contar chargebacks, taxa de reembolso, tempo de resposta; feedback ao fornecedor.
- Semanal: novos anúncios (vídeo, imagem, oferta) e revisão CPA/margem. Mensal: DRE e caixa.

---

## 3. Gates go/no-go

Origem: portões do [10 §Portões de decisão](10-fluxograma-geral.md) e fluxograma. A coluna "Dia" é **[inferência]** (onde cada portão cai neste plano).

| # | Portão | Dia | Passa se | Se falhar |
|---|---|---|---|---|
| 1 | **Produto** | 3–6 | Estabelecido; gap de preço/demanda; passou em 2 de 3 no teste dos 30 s; Moscow cabe no seu alcance e caixa ([07](07-produtos.md)) | Volta às 4 fontes (dia 2); não force o produto |
| 2 | **Preço** | 12 | Margem ≥25%; custo ≤40% do ticket; CPA ideal 30% do ticket ([07 §7.8](07-produtos.md), [05](05-formulas-e-metricas.md)) | Renegociar → bundle → subir preço; se nada resolver, trocar produto/fornecedor |
| 3 | **Loja** | 14 | Compra de teste sem erro por país; promessas do tema conferidas; 14 dias de arrependimento (UE); tabela de medidas (roupa/calçado) | Voltar a "Loja Shopify" ([10](10-fluxograma-geral.md)); **não ligar tráfego** |
| 4 | **Conta** | 15 e 25 | Pixel conferido (app + tema); aquecida 10 dias; CPM <250 | CPM "na lua": conferir aquecimento; se estava 100%, trocar BM/CA/pixel ([mapas](../02-BASEX/mapas-mentais-meta-ads/analise.md)) |
| 5 | **Teste** | 28–30 | ≥3 vendas com margem para subir; criativo com CPC >R$ 5 morto | Matar, nova estrutura de criativos e CRO, nova gaveta ([10](10-fluxograma-geral.md)). **Sem venda ao dia 30:** não escalar; reciclar criativos e conferir produto/funil |
| 6 | **Escala** | 30 ou depois | Funil 100% (conversão 1–2%, ATC 10–20%); CPA < CPA máx; margem ≥25% | Voltar ao CRO. **[inferência]** pela cronologia do repo (6–8 semanas), a 1ª escala provavelmente cai **depois** do dia 30 |
| 7 | **Pós-venda** | contínuo | Chargeback <2% (alerta >1%); reembolso <5% | Cobrar/trocar fornecedor ([lacuna trocar-de-fornecedor](lacunas/trocar-de-fornecedor.md)); revisar produto e promessa |

**Regra de parada [inferência a partir do teto de perda do dia 1 e de "o curso trata o teste como investir para saber"** ([04 §4.3](04-custos-e-prazos.md))]: ao gastar a caixa de teste (CPA × 12 + fixos; ticket 60 € = 216 € ≈ R$ 1.340) sem passar o portão 5, pare e revise produto, oferta e funil antes de colocar mais dinheiro.

---

## 4. Gantt

Datas abaixo são **placeholders** (Dia 1 = 04/01/2027, só para o desenho); o que vale é o número do dia.

```mermaid
gantt
    title Plano de 30 dias (dia 1 = 04/01, referência)
    dateFormat  YYYY-MM-DD
    axisFormat  D%d
    section S1 Nicho, produto, marca
    Setup, cenário, teto de perda       :a0, 2027-01-04, 1d
    Ideias e filtros (portão 1)         :a1, 2027-01-05, 2d
    Minerar + viabilidade + raio-X      :a2, 2027-01-07, 2d
    Micronicho, persona, países         :a3, 2027-01-09, 1d
    Marca e identidade                  :a4, 2027-01-10, 1d
    section S2 Oferta, preço, fornecedor, loja
    Seleção de produtos                 :b1, 2027-01-11, 1d
    Cotação (22h) e espera              :b2, 2027-01-11, 4d
    Preço e 5 números (portão 2)        :milestone, b3, 2027-01-15, 0d
    Loja, políticas, apps               :b4, 2027-01-12, 3d
    Compra de teste (portão 3)          :milestone, b5, 2027-01-17, 0d
    section S3 BM, pixel, aquecimento
    BM, conta, pixel                    :c1, 2027-01-18, 1d
    Aquecimento 10 dias                 :crit, c2, 2027-01-19, 10d
    Instagram 24 posts                  :c3, 2027-01-20, 3d
    Criativos de gaveta                  :c4, 2027-01-23, 3d
    section S4 Teste, CRO, escala
    Suporte e CRO de base               :d1, 2027-01-25, 4d
    Gaveta de imagens (4 dias)          :crit, d2, 2027-01-29, 4d
    Gaveta de vídeos (3-4 dias)         :crit, d3, 2027-01-30, 4d
    Gate de escala (dia 30)             :milestone, d4, 2027-02-02, 0d
```

(Mapeamento: dia N = 03/01 + N. Conferir sempre contra a tabela do §1.)

---

## 5. O que depende de terceiros e o que pode atrasar

| Item | Depende de | Risco / efeito no plano | Fonte |
|---|---|---|---|
| Aprovação da conta/BM/anúncios Meta; verificação de negócio e domínio | **Meta** | Reprovação, restrição ou verificação lenta empurra o aquecimento (10 dias fixos) e **todo** o resto. Tempo de aprovação: **verificar**. Anúncio derrubado por claims de saúde/antes-depois/garantia irreal | [03 Fase 8](03-fases-e-tarefas.md), [09 §9.9](09-criativos-copy-e-video.md) |
| Cartão internacional | Banco/Revolut | Pré-requisito do Meta; preço e prazo **verificar** | [04 §4.1](04-custos-e-prazos.md) |
| Token da Meta para `meta_insights.py` | **Meta** (app, usuário do sistema, `ads_read`) | Sem token, a rotina das 6 h é manual (exportar xlsx). Expira em ~60 dias | [LEIA-ME minerador](../ferramentas/minerador/LEIA-ME.md) |
| Respostas dos fornecedores | **SIHI, FFOrder, FlowBorder, Wiio** | Cotação formal leva 2–5 dias; fornecedor pode demorar ~3 dias para processar pedido pago; mensalidade dos agentes: verificar | [08 §8.2–8.3](08-fornecedores-e-operacao.md), [04 §4.5](04-custos-e-prazos.md) |
| **Prazo de frete** | Fornecedor/transportadora | O repo traz **números conflitantes** (despacho 48 h; entrega 5–7 dias úteis; 14 dias úteis; 12–25 dias úteis no template de reenvio; 60 dias para estorno) e **não traz prazo real por rota**. Uma **amostra física** pode chegar só depois do dia 30 **[inferência]**. Um prazo único tem de ser decidido (dia 13) | [08 §8.5](08-fornecedores-e-operacao.md) |
| Repasse do gateway e capital de giro | Shopify Payments/Stripe | Você paga o fornecedor na hora e recebe depois (3 dias úteis mínimos em DE/FR/ES/IT/UK/EUA no Shopify Payments, mais 1–3 dias do banco; primeiro repasse: **não verificado**). Disponibilidade por país da empresa: verificar com contador | [lacuna capital-de-giro](lacunas/capital-de-giro.md) |
| IVA/OSS/IOSS e DDP | Contador, fornecedor | Custo variável pode ir de ~35% para ~45% (ROAS exigido 2,86× → 4×); só DDP fecha o custo cheio | [08 §8.8](08-fornecedores-e-operacao.md), [lacuna iva-oss-ddp](lacunas/iva-oss-ddp.md) |
| Parecer sobre políticas/Omnibus/publicidade | Advogado | Custo não consta; não adotar táticas de suporte que conflitem com os 14 dias | [04 §4.5](04-custos-e-prazos.md), [08 §8.8](08-fornecedores-e-operacao.md) |
| Conteúdo de creator/UGC contratado | Creators | Fora do plano (celular/IA); se contratar: faixas em [lacuna custo-de-creators](lacunas/custo-de-creators.md) (externo), rotular publicidade | [09 §9.7](09-criativos-copy-e-video.md) |
| Ferramentas com limites | ChatGPT/Higgsfield/Biblioteca de Anúncios | >2 abas no ChatGPT bloqueia a conta; a Biblioteca bloqueia varredura rápida; Gemini/lipsync cobram por uso | [09 §9.9](09-criativos-copy-e-video.md) |

**O que pode atrasar (resumo) [inferência, a partir das fontes acima]:**
1. Conta Meta reprovada/restrita ou cartão recusado: cada dia perdido empurra gavetas e gate final.
2. Nenhum fornecedor responder a tempo ou custo >40% do ticket: portão 2 trava o resto da S2.
3. Produto/loja com erro na compra de teste: o portão 3 impede ligar o aquecimento no dia 16.
4. Criativos fracos ou reprovados: a gaveta de vídeos precisa de repor 2 por 2 (R$ 20 cada).
5. **A 1ª venda pode não ocorrer** em 30 dias; o repo não garante ([04 §4.4](04-custos-e-prazos.md)).

---

## 6. Custo total do mês 1 por cenário (coerente com 04)

Base: [04 §4.1–4.3](04-custos-e-prazos.md). Premissas do 04: ticket **60 €**, CPA ideal 18 €, margem 27%, 1 loja, 1 nicho, Meta Ads. Valores em R$, arredondados; somas dos 30 dias são **[inferência]** (o 04 totaliza 6–8 semanas e 2 meses de ferramentas).

| Linha | Enxuto | Recomendado | Observação / fonte |
|---|---|---|---|
| Claude Pro | 100 | 100 | [04 §4.1] |
| Shopify (1º mês) | 160–215 | 160–215 | [04 §4.1, externo]; promo US$ 1/mês: verificar |
| Domínio .com | 60–80 | 60–80 | [04 §4.1] (anual, paga uma vez) |
| E-mail (Zoho) | 0 | 0–6 | [04 §4.1] |
| IA de criativos (Higgsfield US$ 40) + voz/lipsync (≈ US$ 5 + 5) | 0 (celular + IA grátis) | ≈ 225 + 56 | [04 §4.1] |
| Instagram (Canva/Miro/Pinterest) | 0 | ≈ 80 (<US$ 15) | [04 §4.1] |
| Suporte (ParcelPanel/Return App/atendimento) | 0 (grátis) | 0 a ≈ 330 (teto <US$ 60) | [04 §4.1]; Pandectes/Upsell/avaliações: **verificar** |
| **Subtotal ferramentas** | **≈ 320–400** | **≈ 680–1.100** | soma das linhas acima (inferência) |
| Aquecimento 10 dias | 150 | 150 | [mapas], [04 §4.2] |
| Gaveta de imagens (R$ 100 × 4 dias) | 400 | 400 | [mapas] |
| Gaveta de vídeos (R$ 60/dia × 3–4 dias) | 180–240 | 180–240 | [mapas] |
| Amostra física (opcional) | 0 | 300–600 | **[suposição do 04]** |
| Reserva de teste/escala (se passar o portão 5) | ≈ 300–500 | ≈ 1.000 | [04 §4.3] cita 300–500 (enxuto) e 1.000–1.500 (recomendado); usei o piso do recomendado |
| **Total mês 1 (compromisso mínimo, sem reserva)** | **≈ R$ 1.050–1.300** | **≈ R$ 1.700–2.800** | ferramentas + aquecimento + gavetas + amostra |
| **Total mês 1 (com reserva)** | **≈ R$ 1.350–1.800** | **≈ R$ 2.700–3.800** | inclui reserva |
| Referência do 04 (6–8 semanas) | ≈ 2.000–3.000 | ≈ 5.400–6.800 | o mês 1 deste plano é uma fração dessas faixas; o resto é mês 2 (lateralização ≈ 600, escala, 2º mês de ferramentas) |

**Não está nos totais (não entra no 04 como custo fixo):**
- **Capital de giro:** pedido pago ao fornecedor antes do repasse ([lacuna capital-de-giro](lacunas/capital-de-giro.md)); valor **verificar** (depende de CPA e vendas).
- **Reembolsos e chargebacks** (metas: <5% e <2%), IVA/DDP, consultoria jurídica ([04 §4.5](04-custos-e-prazos.md)).
- **Caixa de teste** = CPA × 12 + fixos (ticket 60 € → 216 € ≈ R$ 1.340): é a referência de teto para decidir parar. A gaveta (R$ 580–640) é o gasto planejado; o teto cobre testes extras.
- Cenário **agressivo** (R$ 13.500–22.500 em 6–8 semanas, [04 §4.3](04-custos-e-prazos.md)) fica fora deste plano de 30 dias.

---

## 7. Lacunas e dúvidas

- Não há prazo real de frete por rota, preços de Pandectes/Upsell/avaliações, mensalidade dos agentes, preço do cartão internacional nem tempo de aprovação da Meta no repo: tudo "verificar" ([04 §4.5](04-custos-e-prazos.md)).
- Os comandos `/…` dependem do vault SistemaBaseX; o acervo de nichos (`basex-di3.pages.dev/nichos`) **não está disponível aqui** ([03 Fase 1](03-fases-e-tarefas.md)).
- Leitores de Google Ads, TikTok e Shopify (pedidos) **não existem** no repo; só `meta_insights.py` (sua conta Meta) e `shopify_loja.py` (loja pública).
- Os resultados dos vídeos VTURB (milhões/dia) são autodeclarados e não substituem teste próprio no dropshipping europeu ([09 §9.9](09-criativos-copy-e-video.md)).
- Este arquivo não é parecer jurídico, fiscal nem financeiro.
