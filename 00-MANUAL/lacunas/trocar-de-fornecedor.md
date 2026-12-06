# Como e quando trocar de fornecedor/agente (dropshipping de marca)

Lacuna do manual: o módulo "Fornecimento" promete "como e quando trocar de fornecedor", mas não há conteúdo (ver [08-fornecedores-e-operacao.md](../08-fornecedores-e-operacao.md) §8.3 e §8.9). Este arquivo junta o que o repo já diz e completa com práticas de mercado.

Legenda: **[repo]** = está nos arquivos do curso; **[externo, não do curso]** = pesquisa web, acesso em 2026-12-05, fontes de blog/fornecedor de software (não auditadas); **[sugestão]** = proposta deste arquivo, sem fonte, a validar com seus dados.

## 1. O que o repo já diz

- **[repo]** Pistas de troca: reenvio grátis por defeito recusado = "sinal para trocar de fornecedor antes de escalar" (Playbook de Suporte §12); upgrade de plataforma de agenciamento para agente privado quando há escala, poucos SKUs e alguém na equipe; renegociar quando custo >40% do ticket (saída 1 da precificação).
- **[repo]** Plataformas (SIHI, FFOrder, FlowBorder, Wiio) assumem extravio e barra na alfândega; agentes privados dão qualidade e embalagem, mas comunicação complexa.
- **[repo]** Regra 4 e 5 de relação: "cobrar atraso pelo número" e "documentar tudo (munição para migrar com evidência)". Fornecedor padrão por produto: o vencedor da cotação vira padrão.
- **[repo]** Metas de operação que servem de piso para gatilhos: chargeback <2% (alerta >1%), reembolso <5% do faturamento, processamento interno <3 dias (pedido pago até rastreio ativo), cobrar fornecedor se pedido parado >48 h.
- **[repo]** Prazos de suporte já existentes: "produto não chegou" com rastreio parado: 5 dias úteis e então reenvio; "entregue" sem receber: verificar em 10 dias úteis.
- **[repo, lacuna]** Não há: limiar numérico de troca, procedimento de migração, nem reclamação formal por extravio.

## 2. Gatilhos numéricos

Referência externa (único consenso encontrado): sem limiar oficial de mercado; fontes de blog citam defeito >2% como preocupação significativa, entrega no prazo <95% como risco de reclamações, e pedem julgar por tendência (vários meses) e comparar com baseline antes de trocar. Fontes: [Alidrop, scorecard](https://www.alidrop.co/blogs/aliexpress-supplier-scorecard-keep-watch-drop), [Ecommerce Fastlane](https://ecommercefastlane.com/dropshipping-sourcing-agent-vs-aliexpress/), [Doba](https://www.doba.com/blog/find-products-and-suppliers/finding-suppliers/master-dropshipping-supplier-data-4-metrics-for-2026-growth-39273), [guia de joias Branvas](https://branvas.com/blogs/news/right-dropshipping-supplier-jewelry-brand). Acesso 2026-12-05. [externo, não do curso]

Tabela proposta (valores amarelos/vermelhos são **[sugestão]**, ancorados nas metas do repo e nos 2%/95% externos; ajuste com 30+ pedidos por fornecedor):

| Indicador (por fornecedor, janela de 30 dias, mín. 30 pedidos) | Verde | Amarelo (cobrar, documentar) | Vermelho (iniciar migração) |
|---|---|---|---|
| Atraso: pedidos fora do prazo prometido (ou sem rastreio em >10 dias após pago) | <5% | 5–10% | >10% por 2 janelas seguidas (ou >15% em uma) |
| Tempo até processar pedido pago [repo: meta <3 dias] | ≤3 dias | 4–5 dias | >5 dias recorrente |
| Defeito/errado (tickets de defeito ÷ pedidos entregues) | <2% | 2–4% | >4%, ou 2% com recorrência do mesmo defeito |
| Reembolso total [repo: meta <5% do faturamento] | <5% | 5–8% | >8%, ou fornecedor causa mais da metade |
| Extravio (sem entrega 45+ dias, sem resolução) | <1% | 1–2% | >2%, ou plataforma recusa cobrir |
| Chargeback da loja [repo: <2%, alerta >1%] | <1% | 1–2% | >1% com causa atribuível ao fornecedor (rastreio/defeito) |
| Reenvio por defeito | aceita grátis | aceita com atrito | recusa [repo: trocar antes de escalar] |
| Resposta do fornecedor | <24 h | 24–48 h | >48 h recorrente (repo: cobrar >48 h) |

Regras de leitura **[sugestão]**: (a) um vermelho isolado vira plano de ação com prazo de 7 dias; dois vermelhos, ou o mesmo vermelho por 2 janelas, disparam a migração; (b) separe causa: atraso de transportadora na rota ≠ erro do fornecedor; (c) não troque por um mês ruim em sazonalidade (Black Friday), compare com o baseline; (d) piso de preço: a troca só compensa se custo fechado novo (DDP, frete incluso) + efeito em reembolso melhorar a margem.

Como medir sem painel novo: usar Parcel Panel (rastreio) e tickets categorizados na rotina semanal de segunda-feira [repo]; planilha com colunas fornecedor, pedido, data de pagamento, data de rastreio, data de entrega, ocorrência.

## 3. Quando NÃO trocar (ou trocar de tipo)

- Plataforma de agenciamento é o padrão do iniciante [repo]; migrar para agente privado só com escala, poucos SKUs e pessoa dedicada [repo].
- Problema em um SKU: trocar o fornecedor só daquele produto (fornecedor padrão é por produto [repo]).
- Mercado externo recomenda manter um fornecedor secundário qualificado (backup) para não depender de um só [externo, não do curso; ver Shopify, [strategic supplier management](https://www.shopify.com/ca/enterprise/blog/strategic-supplier-management), acesso 2026-12-05].

## 4. Checklist de migração

1. **Evidência**: exportar 30–90 dias de pedidos, atrasos, tickets, fotos de defeito, conversas (regra 5 do repo). Registrar a causa do vermelho.
2. **Aviso e última chance** (opcional): mandar o número ao fornecedor atual com prazo de 7 dias para corrigir; muitas vezes renegocia (repo: preço melhora com volume).
3. **Nova cotação formal** (skill 117 [repo]): ≥3 fornecedores, as 8 perguntas, tabela com "respondido/não respondido/evasivo", custo fechado em US$ por faixa 1/10/50/100, DDP × DDU, política de quebra, reenvio grátis. Salvar em `06. Saídas/Cotação/{produto}-{data}.md`.
4. **Amostra/pedido-teste** [sugestão]: comprar 1–3 unidades de cada finalista pelo fluxo real (loja → painel), entregues no endereço de um país-alvo; checar prazo real, embalagem sem marca, foto da unidade real (repo §8.6), rastreio. Alguns fornecedores/agentes cobram amostra; valor não consta no repo (04 §4.2 usa suposição R$ 300–600 por amostra).
5. **Negociar reenvio automático por defeito** e prazo de processamento antes de fechar [repo regra 6].
6. **Trocar o fornecedor padrão no app**: instalar/conectar o novo app na Shopify (ele lê os pedidos), conferir loja conectada, mapear produto/variante ao novo SKU e custo, definir o novo como padrão do produto [repo §8.2/8.3]. Mantenha o antigo conectado, mas fora do padrão, até zerar pedidos em andamento.
7. **Atualizar a loja**: custo no cálculo de preço/CPA (precificação), prazo comunicado (um prazo só em tema, política e e-mail [repo]), políticas se a origem/prazo mudou (política é promessa [repo]).
8. **Pedidos em andamento** [sugestão]: pedidos já pagos ao antigo continuam com ele até a entrega; não cancele sem confirmar reembolso; novos pedidos vão ao novo; pedidos pagos e sem despacho em >5 dias: pedir cancelamento/estorno e reprocessar no novo; registrar a lista e acompanhar até zerar.
9. **Comunicar**: ao fornecedor antigo (encerrar com cordialidade, cobrar estornos e extravios abertos) e, se o prazo mudou, atualizar templates de suporte (08 "onde está meu pedido"). Cliente só é avisado se houver impacto de prazo.
10. **Monitoramento reforçado**: 14 dias de acompanhamento diário dos 8 indicadores da tabela; comparar com baseline do antigo.
11. **Rollback** [sugestão]: critérios (ex.: atraso ou defeito do novo pior que o baseline do antigo nos primeiros 20–30 pedidos); manter o antigo conectado e com preço combinado por 30 dias; voltar o fornecedor padrão no app para o antigo; lançar pedidos novos no antigo; registrar o motivo. Se a troca foi de plataforma para agente privado, mantenha o SKU de maior volume no antigo durante o teste (migração por lotes: 10–20% do volume primeiro).
12. **Fechar**: arquivar cotação vencedora, atualizar tabela de fornecedor padrão e a nota de lições.

## 5. Práticas de mercado citadas (resumo, [externo, não do curso])

- Estabeleça baseline de defeitos, tempo de processamento, entrega e reembolso antes de qualquer troca; sem baseline não dá para saber se a troca melhorou ([Ecommerce Fastlane](https://ecommercefastlane.com/dropshipping-sourcing-agent-vs-aliexpress/), 2026-12-05).
- Scorecard com limites "manter/observar/sair"; um sinal isolado deve gerar perguntas, não saída imediata ([Alidrop](https://www.alidrop.co/blogs/aliexpress-supplier-scorecard-keep-watch-drop), 2026-12-05).
- Testar o novo fornecedor com pedidos-teste antes de mover volume ([DHL, como avaliar fornecedores](https://www.dhl.com/discover/en-my/e-commerce-advice/e-commerce-best-practice/how-to-evaluate-suppliers-for-dropshipping), 2026-12-05; resultado da busca resumido, página não aberta; dhl.com fora da lista liberada: **[não verificado]**).
- Limiar numérico oficial de mercado: **não encontrado**. Os 2% e 95% são regras de bolso de blogs.

## 6. Lacunas que continuam

Condições reais do "seguro" de extravio das plataformas; reclamação formal de extravio; MOQ e prazos típicos por país; custo de amostra. Todos **não encontrados** nas fontes pesquisadas.
