# 21. Contexto para mineração e análise de lojas com IA

Pergunta do usuário: temos "um curso de drop jogado na IA" para minerar e analisar lojas? **Temos em parte, espalhado.** Este capítulo junta o que existe e mostra como montar o fluxo "IA gera o relatório → pessoa revisa".

## 21.1 O que já existe
| Fonte | O que tem | Onde |
|---|---|---|
| BaseX, skills | 45 skills: 136 Minerar Concorrentes, 137 Raio-X do Concorrente, 82 Raio-X de Loja de Referência, 86 Dossiê do Nicho, 113 Acervo de Nichos, 43 Minerar Criativos, 75 Analisar Operação, 108 Refazer Criativo com a sua Marca, 138 Apresentação da Nova Marca | `02-BASEX/sistema/SistemaBaseX/03. Skills/` |
| BaseX, comandos e motores | `/minerar-concorrentes`, `/raio-x-concorrente`; `_engine` (concorrente, minerar-criativos-fb, acervo-nichos) | `.claude/commands/`, `_engine/` |
| BaseX, conhecimento | 11 pastas (Estratégia & Nicho, Produtos & Oferta, Marca & Identidade, Loja & Tema, Tráfego...) e `CLAUDE.md` | `02. Conhecimento/` |
| BaseX, acervo | 15 nichos, ~2,5 mil lojas, 701 dossiês (backup) | `02-BASEX/acervo-nichos-backup/` |
| ECOM | Prompts da aula que conduzem a marca inteira passo a passo, critérios de produto/oferta | `03-ECOM/ecom.md` (linhas ~2600–2710) |
| Mentoria Grisi | Princípio: dar contexto de cursos de drop ao Claude para ele analisar a loja | [[../07-GRISI/analise]] (prompts **não recebidos**) |
| Nosso | Minerador (loja, Ad Library, ofertas), simulação, manual | `ferramentas/minerador/`, `ferramentas/simula_devolucoes.py` |

Pergunta aberta: **"o do Guilherme"** (curso ou pessoa?) não está claro; se for outro material (Gui Serraglio?), mande o texto/PDF.

## 21.2 Pacote de contexto
Em `ferramentas/minerador/contexto/`:
- `criterios-loja.md`: sinais de demanda (50–200 anúncios para lojas; >500 só para nichos), oferta, economia, site/funil, marca, riscos.
- `formato-relatorio.md`: relatório padrão com evidência por afirmação.
Skill: `analisa-loja-oferta`. Para aprofundar, a IA lê as skills 136/137/82 do BaseX em vez de reescrevermos.

## 21.3 Fluxo
1. `python3 ferramentas/minerador/meta_adlib.py --termos-oferta --paises US,DE --min-ads 50 --max-ads 100` (precisa `META_TOKEN`; testado só com `--arquivo fixtures/ads_oferta.json`).
2. Para cada loja candidata: `shopify_loja.py` (catálogo, preço, apps).
3. Claude analisa com o pacote de contexto e escreve o relatório.
4. `minerar.py` consolida CSV + Markdown.
5. **Pessoa revisa** e define o status em [[../07-GRISI/lojas-mapeadas]] (Top, Reavaliação, Possibilidade, Reserva, Descartada).

## 21.4 Limites
- A busca por termo só acha anúncios cujo texto tem o termo. A Ad Library comercial só mostra o que alcançou a UE/UK ([lacunas/meta-apis](lacunas/meta-apis.md)).
- O minerador não foi testado com token real.
- Contagens e métricas da mentoria são relato.
- IA pode errar: o relatório é triagem, não decisão.

## Atualização 11/12/2026
- "Guilherme" = professor do curso ECOM (`03-ECOM/`); o tema da Jourmier ("Guilherme Sales") é dele, segundo o usuário.
- Os prompts do Grisi nunca chegaram em texto; os nossos (`ferramentas/minerador/contexto/prompts/01–05`) os substituem e já reúnem as skills 136/137/82 do BaseX.
- Molde de loja: [[22-padrao-de-loja-de-nicho]].
