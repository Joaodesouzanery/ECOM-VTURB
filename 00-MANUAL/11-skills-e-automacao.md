# 11. Skills e agentes para automatizar a operação

## 11.1 O que já existe (no SistemaBaseX, `02-BASEX/sistema/SistemaBaseX/03. Skills/`)
| Etapa | Skills existentes |
|---|---|
| Nicho/produto | 113 Acervo de Nichos, 136 Minerar Concorrentes, 137 Raio-X Concorrente, 82 Raio-X de Loja de Referência, 86 Dossiê do Nicho, 87 Seleção de Produtos |
| Marca/loja | 114 Criar a Marca, 115 Logo, 116 Marca na Loja, 99 Desenhar a Loja, 110 Montar a Loja a partir de Referência, 04 Worldwide, 03/05/06 produtos/tradução/SEO, 10 Tema Dawn, 54 Revisão, 08 QA Visual, 71 QA de Compra, 74 Carrinho, 80 Kit, 107 Tamanho |
| Preço/fornecedor | 57 Precificação Europa, 117 Cotação com Fornecedor |
| Criativos/copy | 43 Minerar Criativos, 108 Refazer Criativo, 120 Copy de Anúncios, 139 Criativos em Lote, 60 Briefing de Vídeo, 31 UGC com IA (Higgsfield), 141 Voz e Lipsync, 121 Banners |
| Instagram/e-mail | 118 Perfil, 119 Posts PPAR, 122 Klaviyo |
| Meta/Google/medição | 111 Auditar Pixel, 13/47 Merchant Center, 75 Analisar Operação |
Motores (Node) em `_engine/`. Registro: `_brain/skills-registry.md`.

## 11.2 Lacunas: nichos de skill a criar/buscar (prioridade)
| # | Skill (função) | Por que | Base no repo |
|---|---|---|---|
| 1 | **Analista de métricas Meta** (CPA, CPM, CTR, ATC, conv; regras de corte/escala; diagnóstico do funil) | maior alavanca diária; só há 75 (planilha) | `05`, mapas Meta Ads |
| 2 | **Edição de vídeo** (roteiro→corte→legenda→export; CapCut/FFmpeg/Whisper) | lacuna declarada no curso | `09`, VTURB Criativos |
| 3 | **Compliance UE** (Omnibus, 14 dias, claims, rotular publicidade, políticas) | risco recorrente | `06`, `lacunas/` |
| 4 | **Suporte** (9 templates, escalas, chargeback) | o vault não tem skill | `08`, playbook Suporte |
| 5 | **Pesquisa de produto/nicho** (4 fontes, gap, 30 s, Moscow) orquestrando 113/136/137/87 | encadear etapas | `07` |
| 6 | **Cotação+fornecedor** (mensagens, tabela, troca) | 117 só cobre cotação | `08`, `lacunas/trocar-de-fornecedor.md` |
| 7 | **Hooks/ângulos/matriz** (12 formatos×4 ganchos) | acelera testes | `09` |
| 8 | **Finanças/capital de giro/IVA** | decisões de caixa | `lacunas/` |
| 9 | **Loja Shopify end-to-end** (tema, apps, políticas, QA) como orquestrador das skills 03–74 | velocidade e validação | `03`, `10` |
Esqueletos criados em `.claude/skills/` (1, 3, 4, 5 e 6): usam o RAG (`operacao-consulta`) e citam a fonte.

## 11.3 Agentes sugeridos
- **Orquestrador de lançamento:** percorre o fluxograma `10` com portões go/no-go e chama as skills de cada fase.
- **Minerador semanal:** roda `backup_acervo.sh` + filtros do curso, entrega 10 lojas e 3 raios-X.
- **Analista diário:** lê export do Meta/Shopify e aplica regras de corte/escala (+20% 3×/semana; matar CPC>R$5).
- **Revisor de compliance:** checa páginas, criativos e políticas contra a lista de riscos.

- **Agente das 6h** (caso @olucaspinhas, ver `04-MARKETING/casos/olucaspinhas-agente-diario.md`): lê Meta, Google, TikTok e Shopify todo dia, separa escalar/observar/cortar e entrega relatório; briefing automático do criativo vencedor; análise diária dos flows de e-mail.

## 11.4 Onde buscar skills prontas
Marketplace de plugins do Claude Code (`SearchPlugins`/`SuggestSkills` — por palavras como shopify, meta ads, copywriting, video editing, ecommerce), MCPs de Shopify/Notion/Drive, `anthropic-skills` (pdf, xlsx, docx), `claude-code` plugins da comunidade. **Verifique a origem** (código aberto, permissões) antes de instalar e nunca dê senhas/tokens no chat.

## 11.5 Como o repositório vira "segundo cérebro" barato
`operacao-consulta` + `.rag/busca.py` (BM25 local): em vez de ler 300 arquivos, 1 busca devolve 6 trechos com fonte (~3 mil tokens). Roteiro manual em `MAPA-DO-CONHECIMENTO.md`.
