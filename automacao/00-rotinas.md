# Rotinas por pessoa (e o que cada automação tira da mão)

Tempos são **estimativas (hipótese)** para dimensionar a carga; ajustar depois de 2 semanas de uso. Papéis: **A** tráfego e dados · **B** criativos, oferta e marca · **C** operação e cliente. Tabela completa de etapas: [matriz do time](../Walter/00-contexto/matriz-time-de-3-completa.md).

## Diária
| Quando | Pessoa | Rotina | ~Tempo | Automação que ajuda | Sem automação |
|---|---|---|---|---|---|
| Manhã | **A** | Conferir conta saudável, gasto, funil, CPA por criativo e país; decidir cortar/manter/escalar; preencher `Acompanhamento` | 20–30 min | **N1** (relatório já pronto), **N2** (alertas) | Abrir Meta e Shopify, calcular à mão |
| Manhã | **C** | Processar e pagar pedidos novos no fornecedor; conferir endereço; lançar nº do pedido e rastreio | 20–40 min | **N3** (aviso), **N4** (livro), **N15** (checagem de endereço) | Olhar o admin e copiar dados |
| Manhã | **C** | Responder suporte e "cadê meu pedido" (24 h) | 20–40 min | **N6** (rascunhos), **N11** (formulário) | Responder um a um |
| Manhã | **B** | Produzir criativos do dia; checar fidelidade do produto | 60–120 min | **N17**, **N22**; skill `criativos-ia` | — |
| 10:00 | Todos | **Diário de 15 min:** A traz o número, B o que sobe hoje, C bloqueios | 15 min | N1 (pauta pronta) | — |
| Tarde | **A** | Atualizar `Criativos` com resultado; ver fadiga; avisar B | 10 min | **N1** (coluna de fadiga) | — |
| Tarde | **C** | Comentários e DMs do Instagram; avisar B de dúvidas recorrentes | 10 min | — | — |
| Sempre | Todos | Alerta de falha de automação | — | **N5** | Descobrir tarde |

## Semanal
| Dia | Pessoa | Rotina | Automação |
|---|---|---|---|
| Seg | A | Planejar a semana: metas de gasto, países, testes; revisar regras (`Regras`) | N1 (semana anterior) |
| Seg | B | Briefing do lote (ângulos, ganchos, formatos) | N18, `criativos-ia` |
| Seg | C | Cotações e fornecedor: prazo, preço, estoque | N4/N14 (mapa) |
| Ter | B | Subir lote em teste; compliance do lote | N22 (teste de gerador) |
| Ter | C | Checkout/pagamento: compra de teste por país | N19 (velocidade) |
| Qua | A | Países, break-even, mix 3 × 5 anéis | N1, `ponto_equilibrio.py` |
| Qua | B | Aprender com o vencedor; variações | N1 (Criativos) |
| Qua | C | Contas e acessos; checagem de pagamento e conta | — |
| Qui | A | Atribuição: UTM e eventos do pixel | N2 (alerta de pixel) |
| Qui | B | Revisar páginas e copy; avaliações reais | N9 |
| Qui | C | Alfândega/DDP, prazo por país | N6 (atrasos por país) |
| Sex | Todos | **Revisão 80/20** + `registro-de-erros` + decisões da semana | N5, N11 (motivos de reembolso) |
| Sex | B | Instagram da semana | N25 (fase 3) |
| Sex | C | Devoluções e disputas | N7, N10 |
| Semanal | A | Monitor de ofertas dos concorrentes (atualizar `Ofertas`) | **N13** |

## Mensal (1ª semana)
| Pessoa | Rotina | Automação |
|---|---|---|
| A | Fechar DRE; conciliar repasses; entregar relatório ao contador; retro de CPA por país | **N12**, N1 |
| A | Segmentação RFM (recompra) | N20 |
| B | Revisar políticas, claims e avaliações; reciclar criativos aposentados | N27 (fase 3) |
| C | Revisar fornecedor, contas, acessos, backup | N32 |
| Todos | Revisar o que cada automação fez; trocar "só avisa" por "ativa" quando confiável | N5 |

## Por evento
- Venda grande, disputa, atraso de 8 dias, anúncio reprovado, conta com limite: avisos de **N2/N3/N6/N10** vão ao canal; o dono do papel responde no mesmo dia.
- Decisão relevante: registrar em `Walter/00-contexto/decisoes-e-aprendizados.md`.
