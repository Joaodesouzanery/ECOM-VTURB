# Automação: ideias, rotinas e propostas (n8n e scripts)

**Status: PROPOSTA (18/12/2026).** Nada abaixo está instalado. É o banco de ideias de automação do projeto HellCAT, montado a partir de 47 templates da comunidade n8n que o Nery trouxe, adaptados à nossa operação (Shopify global em USD, fornecedor Ella, anúncios Meta com os mentores, time de 3). Quando ele aprovar uma ideia, ela vira rotina, skill e fluxo montado.

## Como navegar
| Arquivo | O que tem |
|---|---|
| [00-rotinas](00-rotinas.md) | Rotina diária, semanal e mensal de cada pessoa (A, B, C) e qual automação ajuda em cada tarefa |
| [01-fase-1](01-fase-1.md) | N1–N5 e N13: ler números, alertar, registrar pedidos (só leitura, baixo custo) |
| [02-fase-2](02-fase-2.md) | N6–N12, N14–N17, N19–N22: cliente, reembolso, catálogo, risco de pedido, upsell |
| [03-fase-3](03-fase-3.md) | N18, N23–N33: canais extras, creators, conteúdo, conformidade, backup |
| [04-triagem-dos-47-templates](04-triagem-dos-47-templates.md) | Cada template que veio do n8n: servir ou não, e em qual cartão ele entrou |
| Time de 3 | [matriz completa de etapas](../Walter/00-contexto/matriz-time-de-3-completa.md) e [processos e Meta Ads](../Walter/00-contexto/processos-e-papeis-detalhado.md) |
| Revisão anterior | [proposta n8n (histórico)](../Walter/ferramentas/automacoes-n8n-proposta.md) |

## Regras de ouro (valem para todas)
1. **Meta Ads: só leitura.** Nenhuma automação altera orçamento nem desliga campanha: o combinado com os mentores é não mexer sem alinhar.
2. **Modo "só avisa" primeiro**, depois age.
3. **IA decide pouco, humano aprova** quando envolve dinheiro (reembolso acima do limite) ou cliente em situação delicada.
4. **Regras em um lugar só** (aba `Regras` da planilha): limites e prazos mudam sem mexer no fluxo.
5. **Idempotência:** o mesmo evento duas vezes não gera duas ações (chave = id do pedido, do anúncio, do produto).
6. **Registrar sempre e avisar quando falha** (N5).
7. **Dados de cliente não entram no repositório.** Ficam na planilha/n8n; chaves nas credenciais do n8n, nunca em arquivo versionado ou no chat.
8. **IA nunca inventa:** em respostas ao cliente, só fatos do livro de pedidos (sem data de entrega ou rastreio inventados).
9. **Mensagem de marketing** (e-mail, SMS, WhatsApp) só com consentimento e opção de sair **[verificar regras por país]**.

## Dados compartilhados: planilha "Operação HellCAT" (Google Sheets)
| Aba | Colunas principais | Quem alimenta |
|---|---|---|
| `Acompanhamento` | data, gasto, compras (anúncio/orgânica), CPA, CPA máx, sessões, carrinho, checkout, decisão | N1 |
| `Anuncios` | dia, anúncio (`ADS###-...`), gasto, compras, CPA, lucro, hook, CTR, frequência, fadiga | N1 |
| `Pedidos` (livro) | pedido, data, país, itens/SKUs, total, taxa, custo, margem, anúncio de origem, nº no fornecedor, rastreio, status, prazo | N3/N4 |
| `Produtos` (mapa e catálogo) | SKU loja, SKU Ella, ID DSers, custo, peso, status "pronto", o que falta | N14 |
| `Criativos` | nome ADS, ângulo, formato, data, status (teste/vencedor/fadiga/aposentado), taxa de acerto | B (e N1) |
| `Ofertas` | loja, oferta, preço, mecânica, data, link do anúncio | N13 |
| `Reembolsos` | pedido, motivo, valor, decisão, quem aprovou | N11/N7 |
| `Fiscal` | pedido, país, valor sem imposto, imposto cobrado, moeda | N12 |
| `Regras` | limites e prazos usados pelos alertas e fluxos | A (dono) |

## Infraestrutura (decisão pendente)
- **n8n:** o curso BaseX tem um guia completo para instalar em modo fila (Redis, Postgres, EasyPanel) e para backup automático: `02-BASEX/sistema/SistemaBaseX/02. Conhecimento/Automação & Bots/` (arquivos 12, 13 e 17). Esse guia é feito para agentes de WhatsApp; para o nosso uso (agendas e webhooks) basta uma instalação simples. Preço do n8n Cloud e limites **[verificar no site do n8n]**.
- **Alternativa para começar:** rodar os scripts do repositório por agendamento e mandar o resumo ao canal; o n8n entra para integrações.
- **Nós da comunidade** só rodam em instalação própria; evitar no começo.
- **Canal do time:** Slack ou Telegram (a escolher).

## Quais automações ajudam em cada etapa da operação
| Etapa | Automações |
|---|---|
| 0 Ambiente | N5 (alerta de erro), N32 (backup) |
| 1 Nicho e ofertas | **N13** monitor de ofertas, N22 geradores de variação |
| 2 Marca | N17 (textos), N18 (briefing do vencedor) |
| 3 Preço e produtos | N4 (mapa de produtos), N14 catálogo mestre, N16 regra de preço riscado |
| 4 Fornecedor | N4, N14, N6 (alerta de atraso), N11 (motivo de devolução alimenta a negociação) |
| 5 Empresa e loja | N12 fiscal, N19 velocidade, N27 dados do produto, N17, N30 tradução |
| 6 Funil | N8 carrinho abandonado, N20 tags, N21 upsell |
| 7 Criativos | N18, N22, N26 vídeos IA, N1 (taxa de acerto), N24 creators |
| 8 Instagram | N25 Pinterest/IG, N9 UGC, N24 |
| 9 Conta de anúncios | N2 (alerta de conta/pixel), N1 |
| 10 Testes | **N1**, **N2**, N3 |
| 11 CRO e escala | N1, N2, N15, N21, N19 |
| 12 Pós-venda | **N3, N4**, N6, N7, N9, N10, N11, N15, N20, N23, N33 |
| 13 Rotina | N1, N2, N5, N12, N32 |
| 15 Playbook | N4 e N1 geram os números reais do playbook |
