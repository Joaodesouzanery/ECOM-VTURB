# 06-MARCA: kit de trabalho para construir a marca

Pasta de trabalho do processo descrito em [`00-MANUAL/15-marca-forte.md`](../00-MANUAL/15-marca-forte.md). Os funis estão em [`00-MANUAL/16-funis.md`](../00-MANUAL/16-funis.md).

**Não é parecer jurídico.** Registro de marca, preço de referência, rotulagem de influenciador, dados pessoais e e-mail comercial: confirme com advogado.

## O que há aqui

| Arquivo | Para quê |
|---|---|
| [`template-raio-x-de-referencia.md`](template-raio-x-de-referencia.md) | uma ficha por referência: o que gostei, elemento, função, replicar/adaptar/evitar, risco legal |
| [`template-brand-book.md`](template-brand-book.md) | as decisões da marca em um só lugar (posicionamento até pontos de contato) |
| [`template-tom-de-voz.md`](template-tom-de-voz.md) | guia de tom de voz, por canal, com antes/depois |
| [`referencias/README.md`](referencias/README.md) | como guardar o material de referência que você trouxer |

## Ordem de uso

1. Coloque cada referência em `referencias/` (ver o README de lá).
2. Preencha **uma ficha de raio-x por referência** (copie o template para `referencias/<nome>/raio-x.md`).
3. Com 3 ou mais raios-X prontos, preencha o brand book, seção por seção. Cada decisão aponta para a função (não para a forma) que veio da referência.
4. Escreva o guia de tom de voz.
5. Rode os checklists anti-lookalike e UE (cap. 15, seção 17).
6. Só então produza peças (skills 114, 115, 116, 121, 138; Instagram 118 e 119).

## Regras desta pasta

- **Referência é matéria-prima, não molde.** Replique a *função* de um elemento, nunca a *forma* (cap. 15, seção 18).
- **Nada enganoso:** sem reviews ou seguidores fabricados, sem "idade da marca" simulada, sem urgência ou escassez falsa, sem história inventada. O Playbook Instagram (PDF) tem trechos que recomendam isso; o manual **não** os adota (`00-MANUAL/06-riscos-e-contradicoes.md` §6.1; `00-MANUAL/09-criativos-copy-e-video.md` §9.9).
- **Fonte de cada número:** todo número de mercado vem de uma pasta ou ferramenta, nenhum da memória (skill 138, passo 6).
- **Material de terceiros** (capturas, fotos, anúncios) fica só para estudo, em `referencias/`; não entra em peças suas.
- Skills do repo que alimentam esta pasta: 114 Criar a Marca, 115 Logo, 116 Colocar a Marca na Loja, 118 Perfil Instagram, 119 Posts PPAR, 121 Banners, 136 Minerar Concorrentes, 137 Raio-X do Concorrente, 138 Apresentação da Nova Marca, 82 Raio-X de Loja de Referência (todas em `02-BASEX/sistema/SistemaBaseX/03. Skills/`). Notas: `02-BASEX/sistema/SistemaBaseX/02. Conhecimento/Marca & Identidade/` (arquétipos, identidade vs personalidade) e `02-BASEX/texto/Doc Identidade.md`.

## Consulta rápida no repo

```bash
python3 .rag/busca.py "arquétipos de marca" -k 6
python3 .rag/busca.py "raio-x loja de referência" -k 6
# se faltar .rag/chunks.jsonl:
python3 ferramentas/construir_indice.py
```
