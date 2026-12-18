# Time de 3: divisão de tarefas (proposta, 17/12/2026)

> **Superado em 18/12/2026** pela versão 2, com mais etapas, frequência, pasta lenta por pessoa e skills: [[processos-e-papeis-detalhado]]. Mantido como histórico.

**Conclusão primeiro:** dividir por **três papéis** que casam com as fases do projeto e com as pastas do repositório. Cada papel tem um dono, um ritual diário e uma "dupla" de IA (skills/agentes). Decisões de dinheiro e de campanha ficam no grupo e nos mentores. **Hipótese:** o time tem 3 pessoas e os sócios são Aure, Walter, Caneco e Paraíba; quem assume qual papel é decisão de vocês (abaixo uso A, B e C, sem nomes).

## Os 3 papéis
| Papel | Missão | Fases | É dono de (pasta) | Entrega semanal |
|---|---|---|---|---|
| **A. Dados e anúncios** | Ler o número certo e dizer o que cortar, manter ou escalar; acompanhar o Meta com os mentores | F6 (e F1: países) | `F6-dados-e-otimizacao/`, `F1-concorrentes-e-paises/` | Relatório diário de 1 página (gasto, CPA por criativo, funil) + break-even atualizado |
| **B. Criativos e oferta** | Produzir e testar criativos, ângulos e a oferta; cuidar do Instagram | F3, F5 | `F3-criativos/`, `F5-instagram/` | Lote de 10–15 criativos/semana, nome `ADS###-OFERTA-ANGULO-FORMATO`, planilha de testes |
| **C. Loja, fornecedor e operação** | Loja convertendo, pedidos saindo, dinheiro e legal em ordem | F2, F4 | `F2-oferta-e-fornecedores/`, `F4-loja-conversao/` | Cotações atualizadas, checklist de funil/checkout, pedidos processados, suporte em dia |

Compartilhado por todos: `F0-fundamentos/`, `F7-playbook/`, `00-contexto/`, `README.md` (índice) e `decisoes-e-aprendizados.md`.

## O que cada papel faz no dia a dia
**A. Dados e anúncios**
- Manhã: abrir Meta e Shopify, preencher o relatório diário (gasto, compras, CPA do anúncio, carrinho, checkout). Separar venda do anúncio de venda orgânica.
- Rodar `ferramentas/minerador/lucro_por_anuncio.py` (com pedidos da Shopify quando houver token) e `ferramentas/ponto_equilibrio.py`.
- Garantir **UTM** `utm_content={{ad.name}}` em todo anúncio.
- Propor corte/escala com a regra do cap. 26 e levar aos mentores; **não mexer na campanha sem alinhar**.
- IA: skill `analista-metricas-meta`, `registro-de-erros`.

**B. Criativos e oferta**
- Manter o banco de criativos: ângulo, roteiro Hook/Body/CTA, formato, nome padronizado.
- Produzir com Claude + Magnific (imagem), voz/vídeo quando fizer sentido; validar fidelidade do produto antes de subir.
- Testar oferta (Buy 1 Get 2 / Buy 2 Get 3) com preço efetivo claro; propor testes com hipótese e métrica.
- Instagram: postar conteúdo real + arte de oferta.
- IA: skills `criativos-ia`, `ofertas`, `guia-de-estilo`, `extrair-anuncios-concorrente`, `padrao-de-loja`.

**C. Loja, fornecedor e operação**
- Falar com a Ella: cotações, desconto (US$4/US$6), integração dos produtos, prazos, frete por país.
- Checkout e funil: compra de teste por país, gateway, velocidade, páginas e políticas; checklist `06-MARCA/referencias/hellcatjewels/diagnostico-funil-2026-12-16.md`.
- Processar pedidos (app da fornecedora ou DSers), rastreio, suporte e devoluções (meta: reembolso < 5%, chargeback < 2%).
- Financeiro e legal: imposto por país, LLC, Shopify Payments, avaliações reais, compliance.
- IA: skills `cotacao-fornecedor`, `suporte-cliente`, `compliance-ue`, `operacao-consulta`.

## Rituais (curtos)
- **Diário, 15 min:** A traz o número (o que cortar/manter), B traz o que sobe hoje, C traz bloqueios de loja/fornecedor. Fecha com 1 decisão por papel.
- **Semanal, 45 min:** revisão do `registro-de-erros` (80/20), atualização de `decisoes-e-aprendizados.md`, definir testes da semana (hipótese + métrica + orçamento).
- **Com os mentores:** perguntas urgentes em `perguntas-para-os-mentores.md`; só levar o que não dá para pesquisar.

## Como usar o repositório em 3 sem se atrapalhar
1. **Cada um escreve na própria pasta** (tabela acima). Conhecimento do projeto vai para `Walter/`.
2. Antes de começar: `git pull`. Ao terminar: commit pequeno e claro + push. Obsidian Git ajuda (`00-MANUAL/02-repositorio-e-obsidian.md`).
3. **Fora de `Walter/`** (código, skills, `00-MANUAL`, `ferramentas/`, etc.): só por PR com aprovação do Aure (`REGRAS.md`).
4. Todo teste ou decisão vira linha em `decisoes-e-aprendizados.md`; todo erro vira linha no `registro-de-erros`.
5. **Nunca** token, senha ou dado de cliente no repositório.
6. Um quarto "membro" é o Claude: cada papel usa as skills acima; peça sempre fonte e marque dado × hipótese.

## Tecnologia por papel
| Papel | Ferramentas |
|---|---|
| A | Meta Gerenciador, Shopify Analytics, `lucro_por_anuncio.py`, `ponto_equilibrio.py`, `meta_insights.py` (token pendente), Obsidian/RAG (`.rag/busca.py`) |
| B | Claude + Magnific (imagens), ElevenLabs/sync.so (voz), Higgsfield (vídeo IA), Billo/Insense (creators, depois), skill `criativos-ia` |
| C | Shopify, app da fornecedora ou DSers, planilha de cotações, `simula_devolucoes.py`, skills `cotacao-fornecedor`/`suporte-cliente`/`compliance-ue` |

## Riscos da divisão
- Um papel virar gargalo (A precisa de pedidos da C e de criativos da B): cobrir com o diário de 15 min.
- Todos "mexerem em tudo": definir dono por pasta e por decisão.
- Papel B é o que mais cresce quando os testes aceleram (vida útil de criativo ≈ semanas): reavaliar a divisão em 30 dias.
