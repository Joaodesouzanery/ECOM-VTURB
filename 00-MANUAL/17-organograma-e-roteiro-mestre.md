# 17. Organograma e roteiro mestre: tudo que temos e tudo que falta fazer

Visão única. Não repete conteúdo: cada etapa aponta para o manual onde está o "como". Valores e prazos vêm dos manuais 03, 04, 10 e 14; o que não tem fonte está como **[verificar]**.

## Parte A. Organograma

### A1. O que temos (acervo e ferramentas)
```mermaid
flowchart TD
  R[Repositório = Obsidian vault<br/>segundo cérebro + RAG] --> AC[ACERVO]
  R --> FE[FERRAMENTAS]
  R --> MA[00-MANUAL 01–17]

  AC --> V[01-VTURB<br/>177 vídeos, resumos, 15 temas, 6 sínteses]
  AC --> B[02-BASEX<br/>curso, playbooks, mapas Meta Ads,<br/>sistema Obsidian, backup do minerador]
  AC --> E[03-ECOM<br/>87 págs do Notion + conferência]
  AC --> M[04-MARKETING<br/>IA no marketing + casos olucaspinhas]
  AC --> G[05-GUSTAVO<br/>14 stories + análise]
  AC --> MR[06-MARCA<br/>templates + referências a trazer]

  MA --> M1[01–02 visão e Obsidian]
  MA --> M2[03 fases · 04 custos · 05 fórmulas · 06 riscos]
  MA --> M3[07 produtos · 08 fornecedores · 09 criativos]
  MA --> M4[10 fluxograma · 11 skills · 12 minerador · 13 ferramentas]
  MA --> M5[14 plano 30 dias · 15 marca · 16 funis]
  MA --> M6[guias/ 8 temas · lacunas/ 5 · fontes/ 7]

  FE --> F1[RAG: construir_indice.py + .rag/busca.py]
  FE --> F2[Minerador: shopify_loja · meta_adlib · minerar]
  FE --> F3[meta_insights.py<br/>conta própria, precisa de token]
  FE --> F4[backup_acervo.sh · gerar_zip_amigo.sh]
  FE --> F5[12 skills .claude/skills]
```

### A2. O que fazemos (processo e portões)
```mermaid
flowchart TD
  P1[1 Nicho, países, mineração] --> P2[2 Marca e identidade]
  P2 --> P3[3 Preço, oferta, produtos]
  P3 --> G1{Gate produto/preço}
  G1 -->|não| P1
  G1 -->|sim| P4[4 Fornecedor]
  P4 --> P5[5 Loja Shopify + legal]
  P5 --> G3{Gate loja<br/>compra de teste}
  G3 -->|falhou| P5
  G3 -->|ok| P6[6 Criativos, copy, edição]
  P6 --> P7[7 Instagram]
  P5 --> P8[8 Conta Meta, pixel, aquecimento 10 dias]
  P7 --> P9
  P8 --> G4{Gate conta<br/>CPM menor que 250}
  G4 -->|ok| P9[9 Testes: gavetas]
  P9 --> G5{Gate teste<br/>3 vendas, mata CPC alto}
  G5 -->|ok| P10[10 CRO do funil]
  P10 --> G6{Gate escala<br/>funil 100%, CPA menor que máx}
  G6 -->|sim| P11[11 Escala +20%]
  G6 -->|não| P10
  P11 --> P12[12 Suporte e pós-venda]
  P12 --> G7{Gate pós-venda<br/>chargeback menor que 2%}
  P12 --> P13[13 Rotina: agente das 6h, DRE, novos criativos]
  P13 --> P6
```

### A3. Quem apoia cada etapa
| Etapa | Skill / ferramenta | Conhecimento |
|---|---|---|
| Nicho e produto | `pesquisa-produto-nicho`, minerador | 07, 12, backup BaseX |
| Preço | `operacao-consulta` | 05 |
| Fornecedor | `cotacao-fornecedor` | 08, lacunas/trocar-de-fornecedor |
| Marca | `gustavo-conhecimento` (criativos), templates 06-MARCA | 15 |
| Legal UE | `compliance-ue` | 06, lacunas/iva-oss-ddp |
| Criativos | `marketing-conhecimento`, `vturb-conhecimento` | 09, guias, 05-GUSTAVO |
| Métricas e escala | `analista-metricas-meta`, `meta_insights.py` | 05, 10, lacunas/meta-apis |
| Suporte | `suporte-cliente` | 08 |

## Parte B. Lista mestre por etapas

Legenda: **V** = você, **C** = Claude, **T** = terceiro. Dias = [14-plano-30-dias](14-plano-30-dias.md).

### Etapa 0. Preparar o ambiente (antes do dia 1)
- [ ] V: Obsidian Git instalado, `git pull` ok ([02 §2.6](02-repositorio-e-obsidian.md)).
- [ ] V: rodar `ferramentas/backup_acervo.sh` no Mac **antes de a assinatura BaseX acabar** ([12](12-mineracao-propria.md)).
- [ ] V: criar token Meta ([lacunas/meta-apis](lacunas/meta-apis.md)); guardar em `.env`.
- [ ] V: enviar `MIRO DESING.pdf` e `doc-instagram.html` reexportado; trazer referências de marca para `06-MARCA/referencias/`.
- [ ] C: reindexar RAG em cada clone (`python3 ferramentas/construir_indice.py`).

### Etapa 1. Nicho, países e mineração (dias 1–4)
- [ ] Mineração (BaseX/backup, Ad Library, `minerar.py`) → 5 perguntas por nicho → escolher micronicho. Como: [03 Fase 1](03-fases-e-tarefas.md), [07](07-produtos.md), [12](12-mineracao-propria.md). Regra: partir de oferta que já roda, depois diferenciar ([19](19-oferta-validada.md)); minerar ofertas, não produtos ([21](21-contexto-para-mineracao-com-ia.md)); marca de nicho estilo HellCat: [20](20-como-criar-marca-de-nicho-estilo-hellcat.md). **Gate produto.** Molde de loja: [22](22-padrao-de-loja-de-nicho.md).

### Etapa 2. Marca e identidade (dias 5–8, em paralelo com a 3)
- [ ] Posicionamento, arquétipo, nome (5–8 → 3), conferir domínio e marca **à mão**, paleta, tipografia, logo, tom de voz, história. Como: [15](15-marca-forte.md), [03 Fase 2](03-fases-e-tarefas.md), `06-MARCA/`. Entregável: brand book em MD.

### Etapa 3. Preço, oferta e produtos
- [ ] Fechar os 5 números (preço, margem, CPA ideal, CPA máx, caixa de teste); margem ≥25% e custo ≤40%. Como: [05](05-formulas-e-metricas.md), [guias/precificacao](guias/precificacao.md). **Gate preço.**

### Etapa 4. Fornecedor
- [ ] Cotar 2–3 por produto, pedir amostra, definir DDP/prazo, plano B. Como: [08](08-fornecedores-e-operacao.md), skill `cotacao-fornecedor`.

### Etapa 5. Empresa, impostos e loja
- [ ] V/T: contador (CNPJ/IVA/OSS/EORI) **[verificar]**; gateway (prazo do 1º repasse e reserva **[verificar]**).
- [ ] Shopify, tema BaseX, apps (pixel, Pandectes, Klaviyo, Clarity, ParcelPanel, Return App), políticas, 14 dias de arrependimento, PDP com bundle. Como: [03 Fase 5](03-fases-e-tarefas.md), [06](06-riscos-e-contradicoes.md), skill `compliance-ue`. **Gate loja: compra de teste por país.**

### Etapa 6. Funil
- [ ] Escolher funil inicial (PDP + bundle + e-mail) e deixar os demais para depois. Como: [16](16-funis.md).

### Etapa 7. Criativos, copy e edição
- [ ] Ângulos × promessas × formatos, roteiros, UGC/IA, edição. Como: [09](09-criativos-copy-e-video.md), `guias/criativos-hooks-angulos-formatos`, [05-GUSTAVO/analise](../05-GUSTAVO/analise.md). Sem claims falsos.

### Etapa 8. Instagram
- [ ] Perfil, bio, 9 posts, rotina. Como: [03 Fase 7](03-fases-e-tarefas.md). **Não** comprar seguidores nem simular reviews ([15](15-marca-forte.md)).

### Etapa 9. Conta de anúncios e aquecimento (10 dias)
- [ ] BM, conta, pixel, aquecimento. Como: [03 Fase 8](03-fases-e-tarefas.md), [guias/configuracao-meta](guias/configuracao-meta.md). **Gate conta.**

### Etapa 10. Testes (gavetas)
- [ ] CBO/ABO, imagens 4 dias e vídeos 3–4; matar CPC alto; ≥3 vendas. Como: [guias/distribuicao-e-testes](guias/distribuicao-e-testes.md). **Gate teste.**

### Etapa 11. CRO e escala
- [ ] Corrigir um gargalo por vez; escalar +20% até 3×/semana com CPA < máx. Como: [guias/metricas-e-escala](guias/metricas-e-escala.md), [10](10-fluxograma-geral.md). **Gate escala.**

### Etapa 12. Pós-venda
- [ ] Templates, 3 níveis, chargeback <2%, reembolso <5%; política de devolução e logística reversa ([18](18-devolucoes-e-reembolsos.md)). Skill `suporte-cliente`. **Gate pós-venda.**

### Etapa 13. Rotina contínua
- [ ] Diário: checklist das 6h ([14 §2](14-plano-30-dias.md)). Semanal: DRE, novos criativos, funil. Mensal: revisão e plano do mês 2.

## Parte C. Pendências e lacunas abertas
| Item | Quem | Situação |
|---|---|---|
| Backup do acervo BaseX | V | rodar no Mac **[urgente]** |
| Token Meta | V | não criado |
| MIRO DESING.pdf, doc-instagram.html | V | não enviados |
| Referências de marca | V | pasta vazia |
| Contador: IVA/OSS/IOSS, EORI | V/T | **[verificar]** |
| 1º repasse e reserva Shopify Payments | T | **[verificar]** |
| Verificação de identidade da Ad Library | V | passo exato **[não confirmado]** |
| Frete por rota, aprovação Meta, cartão internacional | V | sem dado no repo |
| Custo de creator, advertorial/quiz, preço de referência na UE | V/T | lacuna ([15](15-marca-forte.md), [16](16-funis.md)) |
| Leitores Google/TikTok/pedidos Shopify | C | não existem; só `meta_insights.py` |
| Resultados de Gustavo e Lucas | — | autodeclarados, não verificados |
| Mermaid renderiza no seu Obsidian? | V | confirmar |
