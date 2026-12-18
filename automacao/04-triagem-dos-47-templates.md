# Triagem dos 47 templates do n8n (lote 1: a–w, lote 2: a–x)

Cada linha: o template, a decisão e em qual cartão ele entrou. "Lógica" = aproveitei a ideia, não a ferramenta. Não testei nenhum template; li as descrições que o Nery colou.

## Lote 1 (23)
| Código | Template (resumo) | Decisão | Cartão |
|---|---|---|---|
| L1-a | UnoPim → Shopify + Sheets/Slack/Jira | Lógica | N14 (catálogo mestre, regra "pronto") |
| L1-b | Produto → blog SEO (Perplexity + Gemini) | Não agora | — (fase 3 se houver SEO) |
| L1-c | Fotos de estúdio/modelo com IA (Dreem) | Depois | N26 (cuidado com fidelidade) |
| L1-d | Cliente novo → Odoo + e-mail/SMS/WhatsApp/Telegram | Lógica | N20 (tags), N3 (alerta de valor alto) |
| L1-e | Foto → listagem (GPT-4o, UploadToURL) | Lógica | N17, N18 |
| L1-f | Carrinho abandonado multicanal + público no Facebook | Fase 2 | N8 |
| L1-g | Raspar site e importar com variantes (BrowserAct) | Lógica (sem copiar terceiros) | N14 (importação do nosso catálogo), N13 (monitor de ofertas) |
| L1-h | Consultar pedidos pelo Telegram | Fase 1 | N3 |
| L1-i | Carrinho abandonado (e-mail, 1 h) | Fase 2 | N8 |
| L1-j | Agregador de avaliações Trustpilot/Google/Facebook | Fase 2 (invertido: pedir reviews) | N9 |
| L1-k | Marcar pedido como "fulfilled" | Adaptar | N4 (rastreio do fornecedor no pedido) |
| L1-l | Pedido pago → contato no Odoo, sem duplicar | Lógica | N4 |
| L1-m | Produto Shopify → produto no Odoo | Lógica | N14 |
| L1-n | Cliente Shopify → contato no Odoo | Lógica | N4, N20 |
| L1-o | Carrinho abandonado (Gmail + Sheets + Twilio) | Fase 2 | N8 |
| L1-p | Triagem de WISMO e abuso de reembolso | Fase 2 | N6, N7, N10 |
| L1-q | Tradução de produto com Gemini + aprovação | Fase 3 | N30 |
| L1-r | Alerta de estoque baixo | Adaptar | N14 (disponibilidade do fornecedor) |
| L1-s | Proteger webhooks (HMAC + idempotência) | Boa prática | Regra de ouro 5 do [README](README.md) |
| L1-t | Atualizações de pedido por WhatsApp + enquete | Fase 3 | N23, N9 |
| L1-u | Risco de COD (Índia) com Google Sheets | Lógica | N15 |
| L1-v | Carrinho abandonado com OpenAI + SMTP | Fase 2 | N8 |
| L1-w | Estoque parado e oportunidade de preço | Adaptar | N1 (criativos e produtos parados), N2 |

## Lote 2 (24)
| Código | Template (resumo) | Decisão | Cartão |
|---|---|---|---|
| L2-a | Confirmação e envio por WhatsApp (SyncMate) | Fase 3 | N23 |
| L2-b | Comissão de creators + extrato em PDF | Fase 3 | N24 |
| L2-c | Nota GST/e-way bill da Índia | Lógica | N12 |
| L2-d | Triagem de reembolso/fraude com formulário e foto | Fase 2 | N11, N7 |
| L2-e | Pedido → fatura no Xero | Depois | N31 |
| L2-f | Postar produtos no Pinterest/Instagram (SocialRobot) | Fase 3 | N25 |
| L2-g | Lista de espera "avise quando voltar" | Fase 3 | N29 |
| L2-h | Auditoria de dados do produto (JSON-LD) + reescrita com checagem | Fase 3 + padrão | N27, N17 |
| L2-i | Triagem de devolução (RMA) com motivo | Fase 2 | N11 |
| L2-J | Risco COD com Shiprocket | Lógica | N15 |
| L2-K | Vídeo de anúncio a partir da foto (Sisif) | Fase 3 | N26 |
| L2-L | Alerta de pedido B2B/atacado | Não | N3 já cobre valor alto |
| L2-M | Vídeo vertical com Veo → TikTok/Reels/Shorts | Fase 3 | N26 |
| L2-N | Regra de preço riscado da UE (30 dias) | Fase 2 (se houver preço riscado) | N16 |
| L2-O | Radar de recall (CPSC/FDA) | Fase 3 | N28 |
| L2-P | Confirmar COD por WhatsApp + Shiprocket | Lógica | N15 |
| L2-Q | Produtos Shopify → Pinterest (PinBridge) | Fase 3 | N25 |
| L2-R | Estoque baixo por e-mail | Não | — |
| L2-S | Blog SEO com WordPress | Não agora | — |
| L2-T | Auditoria de imagens (peso/formato) | Fase 2 | N19 |
| L2-U | Pedido pago → pedido de venda no Odoo | Lógica | N4 |
| L2-V | Confirmação com sugestão de upsell (Claude) | Fase 2 | N21 |
| L2-W | Variações de anúncio a partir da URL (Canvora) | Teste | N22 |
| L2-X | Foto de upsell com Dreem | Não | — |

## Ideias que não vieram dos templates
- **Backup do n8n** e **agente de WhatsApp** vêm do curso BaseX (`Automação & Bots`): N32 e N33.
- **Monitor de ofertas** (N13) e **relatório diário** (N1) vêm do que já temos em scripts e do "agente das 6h".
