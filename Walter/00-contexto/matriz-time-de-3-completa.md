# Time de 3: matriz completa de etapas (v3, 18/12/2026)

**Conclusão primeiro:** esta tabela junta **todas as etapas da operação** (do ambiente ao playbook) e diz **quem faz, quem apoia e com que frequência**. Substitui a lista curta da v2 (`processos-e-papeis-detalhado.md`), que continua valendo para os detalhes de Meta Ads e skills. Foi montada a partir de: etapas 0–13 e fases do `00-MANUAL` (caps. 03, 10, 14, 17, 23), curso **BaseX** (11 áreas de conhecimento e 45 skills), **ECOM** do Guilherme (módulos de oferta, fornecedor e loja), **Grisi** (`07-GRISI`, relatos de aula), **VTURB** (15 temas, em especial Criativos, Recuperação de vendas e Escala), **Gustavo** (`05-GUSTAVO`) e `Walter/` (F0–F7).

**Legenda:** Dono = quem responde pela entrega. Apoio = ajuda ou revisa. Freq.: **D** diária · **S** semanal · **M** mensal · **E** por evento · **U** setup único. 🆕 = skill ou automação sugerida (ainda não criada). Papéis: **A** tráfego e dados (pasta lenta: financeiro e impostos), **B** criativos, oferta e marca (pasta lenta: conteúdo e legal), **C** operação e cliente (pasta lenta: fornecedor, logística e contas).


## 0. Preparar o ambiente

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Obsidian Git, `git pull`, reindexar o RAG em cada máquina | **A** | B,C | U | 00-MANUAL/02 | operacao-consulta |
| Backup do acervo BaseX no Mac **antes de a assinatura acabar** (urgente) | **A** | — | U | 00-MANUAL/12; `ferramentas/backup_acervo.sh` | — |
| Token da Meta (`ads_read`) em `.env`; nunca no repo | **A** | — | U | 00-MANUAL/lacunas/meta-apis | — |
| Enviar `MIRO DESING.pdf`, `doc-instagram.html` e referências de marca | **B** | — | U | 00-MANUAL/17 Parte C | guia-de-estilo |
| Decidir canal do time (Slack/Telegram) e onde roda o n8n | **A** | B,C | U | automacao/ | — |

## 1. Nicho, oferta e países

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Minerar ofertas (Ad Library, `meta_adlib.py`, `minerar.py`), 5 perguntas por nicho | **B** | A | S | BaseX 136/86/113; Grisi (50–200 anúncios); 00-MANUAL/19, 21 | extrair-anuncios-concorrente, analisa-loja-oferta, grisi-conhecimento |
| Raio-X de loja/oferta de referência e catálogo de ofertas | **B** | — | S | BaseX 137/82; 07-GRISI/ofertas-catalogo | analisa-loja-oferta, ofertas |
| Escolher micronicho e tribo; checar saturação | **B** | A | U | 00-MANUAL/07, 20; ECOM | pesquisa-produto-nicho |
| Países: margem por país (frete, imposto, DDP) e ranking | **A** | C | M | Walter/F1; ECOM; BaseX 57 | — |

## 2. Marca e identidade

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Posicionamento, arquétipo, nome (5–8 → 3), mascote, paleta, tipografia, voz | **B** | — | U | 00-MANUAL/15; BaseX 114/115/116/138; ECOM | guia-de-estilo, padrao-de-loja |
| Checar domínio e marca registrada **à mão** (USPTO/EUIPO, registrador); registrar domínio | **C** | B | U | 06-MARCA/projetos; 00-MANUAL/23 | — |
| Brand book em MD e apresentação da marca | **B** | — | U | BaseX 138; 06-MARCA | guia-de-estilo |

## 3. Preço, oferta e produtos

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Fechar os 5 números (preço, margem, CPA ideal, CPA máx, caixa de teste) — **gate preço** | **A** | B | U | 00-MANUAL/05, 32; BaseX 57 | —; `ponto_equilibrio.py` |
| Desenhar a oferta (N+M grátis, packs) com preço efetivo claro | **B** | A | E | 00-MANUAL/28; Grisi; catálogo | ofertas |
| Seleção de produtos, coleções e nomes das peças; tabela de tamanho do anel | **B** | C | U | BaseX 87/107; 00-MANUAL/22 | pesquisa-produto-nicho, padrao-de-loja |
| Simulação de devolução e margem (mix 3 × 5 anéis) | **A** | C | E | 00-MANUAL/18, 32; `simula_devolucoes.py` | — |

## 4. Fornecedor

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Cotar a Ella e outros agentes (custo, peso, frete 15 países); negociar desconto (US$4/US$6) | **C** | A | M | BaseX 117; ECOM Módulo 5; Walter/F2 | cotacao-fornecedor |
| Amostras e controle de qualidade; conformidade de joalheria (níquel, chumbo) | **C** | B | E | 00-MANUAL/08, 20 | cotacao-fornecedor, compliance-ue |
| Integração do pedido com o fornecedor (app dela ou DSers) e planilha de produtos | **C** | — | U | 07-GRISI/relatos-de-aula; Walter F6/grupo | — |
| Prazo, DDP/alfândega e plano B de fornecedor | **C** | A | E | 00-MANUAL/08 | cotacao-fornecedor |

## 5. Empresa, impostos e loja

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Contador: CNPJ/LLC, IVA/OSS/EORI, imposto por país **[verificar]** | **A** | C | E | 00-MANUAL/17 Parte C; ECOM | — |
| Gateway e Shopify Payments (repasse, reserva, taxa real), meios de pagamento por país | **C** | A | U | 00-MANUAL/06; Walter/F4 | — |
| Shopify: tema, apps (Pandectes, Klaviyo, ParcelPanel, Return App), moeda/idioma | **C** | B | U | BaseX 04/110/99; 00-MANUAL/22, 25 | padrao-de-loja |
| Páginas e textos: produto, políticas (envio, devolução, privacidade, termos), sobre, contato, rastreio | **B** | C | U | BaseX Operação Dropshipping (políticas); 00-MANUAL/25 | padrao-de-loja, compliance-ue |
| Confiança: dados da empresa no rodapé, e-mail e domínio profissionais, avaliações **reais**, Trustpilot | **B** | C | U | BaseX 58 (avaliação manual); 00-MANUAL/27 | compliance-ue |
| Kit de revisão manual (Meta, Shopify, gateway): documentos e comprovantes fora do repo | **C** | B | U | 00-MANUAL/27 | — |
| QA funcional e **compra de teste por país** — gate loja | **C** | A | U | BaseX 71/54/08; diagnóstico HellCAT | — |
| Velocidade e imagens (WebP, peso) | **C** | B | S | BaseX 15; PageSpeed | — |

## 6. Funil

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Escolher funil inicial (PDP + pack + e-mail) e o que fica para depois | **A** | B | U | 00-MANUAL/16; VTURB: Recuperação de vendas | — |
| Kit/pack na página do produto e pré-seleção Buy 2 Get 3 (teste) | **B** | A | E | BaseX 80; Walter/F4 | ofertas |
| Klaviyo: carrinho abandonado, boas-vindas, pós-compra | **C** | B | U | BaseX 122 e Automação & Bots/20 | — |

## 7. Criativos, copy e edição

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Briefing do lote: ângulos, 10 ganchos por ângulo, Hook/Body/CTA | **B** | A | S | 00-MANUAL/30; BaseX 60/120; 05-GUSTAVO; VTURB Criativos | criativos-ia |
| Produção: imagem (Claude + Magnific), vídeo, voz/lipsync, UGC com IA | **B** | — | D | BaseX 108/139/141/31 | criativos-ia |
| Fidelidade do produto e revisão legal de cada lote (claims, direitos, IA rotulada) | **B** | A | S | 00-MANUAL/30; compliance | compliance-ue |
| Nome padrão `ADS###-OFERTA-ANGULO-FORMATO` e **banco de criativos** (ciclo de vida) | **B** | A | S | 00-MANUAL/29, 30 | 🆕 banco-de-criativos |
| Aprender com o vencedor: variações do que vendeu | **B** | A | S | 00-MANUAL/26, 29; Track Hunter | criativos-ia |

## 8. Instagram

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Perfil, bio, destaques (Reviews, Ring Size, Returns, Shipping), grade de 9 posts | **B** | — | U | BaseX 118/119; Walter/F5 | guia-de-estilo |
| Calendário e postagem; UGC "Worn by the pack" com autorização | **B** | C | S | Walter/F5; 00-MANUAL/15 | 🆕 instagram-calendario |
| Responder comentários e DMs (dúvida de pedido vai para suporte) | **C** | B | D | 00-MANUAL/08 | suporte-cliente |
| **Decisão pendente:** comprar ~1 mil seguidores (Walter/F5) × manual 15 diz não comprar seguidores | **B** | — | U | Walter/00-contexto/projeto × 00-MANUAL/15 | compliance-ue |

## 9. Conta de anúncios e aquecimento

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Business Manager, conta de anúncios, método de pagamento, limite de cobrança | **C** | A | U | BaseX 111; 00-MANUAL/guias/configuracao-meta | — |
| Domínio verificado, pixel, CAPI, eventos e **UTM `utm_content={{ad.name}}`** | **A** | C | U | BaseX 111; 00-MANUAL/31 | 🆕 rastreio-pixel-capi |
| Aquecimento (10 dias) e políticas de anúncio (revisão do texto) | **A** | B | U | BaseX Tráfego; 00-MANUAL/guias | compliance-ue |

## 10. Testes (campanhas gaveta)

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Alinhar a campanha com os mentores (estrutura, país, orçamento); **não mexer sem alinhar** | **A** | C | S | Walter/00-contexto/projeto; relato Grisi | — |
| Subir criativos em teste (hoje 1-1-10 CBO) | **B** | A | S | 00-MANUAL/guias/distribuicao-e-testes | — |
| **Meta Ads: leitura e decisão diária** (cortar/manter/escalar) | **A** | — | D | 00-MANUAL/05, 26; Walter/processos §5 | analista-metricas-meta, 🆕 meta-ads-diario |
| Lucro por anúncio, hook, fadiga, taxa de acerto | **A** | B | D | 00-MANUAL/29, 31; `lucro_por_anuncio.py` | 🆕 lucro-por-anuncio |
| Teste de países e formato novo de campanha | **A** | — | S | Grisi (16/12); Walter/F1 | 🆕 teste-de-paises |

## 11. CRO e escala

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Diagnóstico do funil (criativo → página → oferta → frete → pagamento → fadiga) | **A** | C,B | S | 00-MANUAL/26; diagnóstico HellCAT | 🆕 auditoria-funil |
| Corrigir um gargalo por vez (loja/oferta/pagamento) | **C** | B | E | BaseX Manutenção/Corretiva | — |
| Escalar +20% até 3×/semana com CPA < máximo (proposta aos mentores) | **A** | — | E | BaseX 75; skill analista | analista-metricas-meta |
| Lateralizar: novos países, idiomas e ofertas | **B** | A,C | M | 00-MANUAL/16; BaseX 05 (traduzir), 104 | padrao-de-loja |

## 12. Pedidos, pós-venda e recompra

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| **Processar e pagar pedido** no fornecedor; conferir endereço e variante | **C** | — | D | 07-GRISI/relatos-de-aula | 🆕 pedidos-e-rastreio |
| Rastreio, prazo (9–14 dias) e livro de pedidos | **C** | — | D | 00-MANUAL/08 | 🆕 pedidos-e-rastreio |
| Suporte e "cadê meu pedido" (resposta em até 24 h) | **C** | — | D | BaseX Atendimento; 00-MANUAL/08 | suporte-cliente, 🆕 wismo-e-reembolso |
| Reembolso, devolução, troca; metas reembolso < 5% e chargeback < 2% | **C** | A | E | 00-MANUAL/18 | suporte-cliente |
| Defesa de chargeback (prova de entrega e políticas) | **C** | — | E | 00-MANUAL/08 | 🆕 chargeback-defesa |
| Pedido de avaliação **real** e coleta de UGC | **B** | C | S | 00-MANUAL/15 | compliance-ue |
| Recompra: segmentação RFM e campanhas de e-mail | **A** | B | M | BaseX Atendimento (RFM); VTURB Recuperação de vendas | — |

## 13. Rotina contínua e gestão

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Diário de 15 min (A traz o número, B o que sobe, C bloqueios) | **A** | B,C | D | Walter/divisao | — |
| Relatório diário e planilha Acompanhamento | **A** | — | D | Walter/F6 | 🆕 meta-ads-diario |
| Revisão semanal 80/20 e `registro-de-erros` | **A** | B,C | S | 00-MANUAL/27 | registro-de-erros |
| DRE mensal, conciliação de repasses, break-even | **A** | — | M | 00-MANUAL/32 | 🆕 financeiro-dre |
| Revisão mensal de políticas, claims e avaliações | **B** | — | M | 00-MANUAL/27 | compliance-ue |
| Revisão mensal de fornecedor, contas, acessos e backups | **C** | — | M | 00-MANUAL/27 | 🆕 contas-e-acessos |
| Levar dúvidas aos mentores (só o que não dá para pesquisar) | **C** | A | S | Walter/00-contexto/perguntas | — |
| Registrar decisões e aprendizados | **A** | B,C | E | Walter/00-contexto/decisoes | — |

## 14. Automação

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Instalar e manter o n8n, credenciais, backup e alerta de erro | **A** | — | M | BaseX Automação & Bots/12, 17; automacao/ | — |
| Montar as automações de Fase 1 e 2 (ver pasta automacao/) | **A** | B,C | E | automacao/ | — |
| Revisar o que cada automação fez (modo "só avisa" → ativo) | **A** | B,C | M | automacao/ | — |

## 15. Playbook e mentoria (F7)

| Tarefa | Dono | Apoio | Freq. | Onde está o how-to | Skill / automação |
|---|---|---|---|---|---|
| Documentar o processo como playbook e régua de preço da mentoria | **B** | A,C | M | Walter/F7; BaseX 56 | processo-de-criacao |

## Equilíbrio de carga (tarefas como dono)

| Pessoa | Diárias | Semanais | Mensais | Por evento | Única | Total |
|---|---|---|---|---|---|---|
| A · Tráfego e dados | 4 | 4 | 5 | 5 | 8 | 26 |
| B · Criativos, oferta e marca | 1 | 9 | 3 | 2 | 9 | 24 |
| C · Operação e cliente | 4 | 2 | 2 | 5 | 8 | 21 |

Tarefas em que cada um **apoia**: A 18 · B 21 · C 20.

## Como ler o equilíbrio
- As tarefas **U** (única) concentram-se no começo: a carga real de cada semana é D + S + M + E.
- A e C têm 4 tarefas diárias cada (A: Meta Ads, lucro por anúncio, relatório e diário; C: pedidos, rastreio, suporte e comentários). B tem 1 diária (produção) e o maior bloco semanal. Quando as automações da Fase 1 estiverem ativas (relatório, alertas), parte do diário de A passa a ser só validar.
- C concentra o diário de operação (pedido, rastreio, suporte): é o papel que mais cresce com o volume de vendas. Se os pedidos passarem de ~5 por dia, dividir C em operação e suporte.
- B é o que mais varia: lote semanal de criativos, que sobe com a taxa de acerto de ~1 em 3.
- **Primeira semana, com poucos pedidos:** A e C podem funcionar como um papel só, com B no ritmo de criativos.

## Pendências de decisão que aparecem na tabela
1. **Seguidores comprados:** `Walter/00-contexto/projeto.md` fala em comprar até ~1 mil seguidores (junto com conteúdo real); o `00-MANUAL/15-marca-forte.md` diz não comprar seguidores nem simular reviews. Decidir e registrar (risco de conta e de prova social falsa).
2. **Avaliações copiadas** da conversa do grupo: não recomendado (`Walter/F6-dados-e-otimizacao/grupo-grisi-2026-12-16.md`, seção 4).
3. **Quem assume cada papel** (A, B, C) e o dia de revisão semanal.
4. **Contador:** IVA/OSS/EORI/LLC e repasse da Shopify Payments seguem **[verificar]**.

Automações que apoiam cada etapa: pasta [`automacao/`](../../automacao/README.md).
