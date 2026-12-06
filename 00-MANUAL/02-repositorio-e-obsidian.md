# 2. Como funcionam o repositório, o sistema, o Obsidian e o Claude

## 2.1 O repositório (este GitHub)
```
VTURB/
  00-MANUAL/        Este manual (mapa de tudo) + fontes/ (extrações fiéis)
  01-VTURB/         177 vídeos do canal (transcrição + resumo), temas/, convidados/, INDEX, glossário
  02-BASEX/         Curso: originais (PDF, zips), playbooks, texto/ (PDFs em .md), mapas-mentais-meta-ads/, sistema/SistemaBaseX (vault)
  03-ECOM/          Página ECOM (Notion) completa + cobertura.md
  04-MARKETING/     Casos (ex.: Anthropic) e playbooks de IA para anúncios
  ferramentas/      baixar.py (YouTube) e indexar.py (índices e hubs do grafo)
  .claude/skills/   Skills deste repo (consultar vídeos, BaseX, marketing, resumir, atualizar)
```
- É **privado**. Serve como "segundo cérebro": tudo em Markdown, com `[[links]]` entre notas para o grafo do Obsidian.
- `ferramentas/indexar.py` regenera índices, páginas de **tema** (15) e de **convidado** (158). `baixar.py` baixa legendas e (com `--descricoes`) descrição/capítulos; roda **no Mac**, porque o YouTube bloqueia IPs de nuvem.
- As skills em `.claude/skills/` deixam o Claude responder usando o repositório (ex.: `vturb-conhecimento`, `basex-conhecimento`, `marketing-conhecimento`).

## 2.2 O sistema BaseX (vault `02-BASEX/sistema/SistemaBaseX`)
520 arquivos que funcionam como "o manual da empresa que o Claude lê antes de começar" (slide: o Claude sozinho é "um funcionário brilhante no primeiro dia"). Mapa (fonte: `fontes/fatos-sistema-basex.md`):

| Pasta | O que é |
|---|---|
| `00. Comece Aqui.md`, `CLAUDE.md` | Instalação em 6 passos e as instruções permanentes do Claude (português, ler o registry, regras de tema e de números) |
| `.claude/agents/basex-master.md` | Agente **roteador**: entende pedidos em português e chama a skill certa (9 "squads" são só vocabulário) |
| `.claude/commands/` (45) | Um comando `/slug` por skill (ex.: `/minerar-concorrentes`, `/apresentar-nova-marca`, `/auditar-pixel`) |
| `.claude/rules/` (9) | Regras duras: tema seguro, acesso à loja, loja internacional, idioma, formatos de criativo, copy sem cara de IA, etc. |
| `02. Conhecimento/` (199) | O que a BaseX sabe: Operação Dropshipping (a maior), Estratégia & Nicho, Criativos, Loja & Tema, Tráfego, Produtos & Oferta, Instagram, Marca, Atendimento, Automação & Bots |
| `03. Skills/` (45) | As habilidades, uma por etapa (nicho → anúncio) |
| `04. Templates`, `05. Guias`, `06. Anexos` | Modelos, guias (Domínio e e-mail, Apps da loja, Voz e Lipsync), Tema BaseX Editável v2 e 5 Temas Prontos |
| `_engine/` | Scripts Python/Node que fazem o trabalho pesado (mineração, clonagem de tema, QA da loja, análise de operação) |
| `_brain`, `_env` | Memória do sistema e instaladores (`instalar-mac.command`, `instalar-windows.bat`) |

**Limites declarados do sistema:** não sobe campanha, não aprova o Merchant Center, não tem skill de suporte, logística/IVA europeu nem de **edição de vídeo** (ver [06](06-riscos-e-contradicoes.md)).

### Como o Claude usa o sistema (duas pastas)
```mermaid
flowchart LR
    V[SistemaBaseX<br/>fonte de conhecimento<br/>só leitura] -->|Claude lê| A[Ambiente Claude<br/>pasta de trabalho<br/>conectada na aba Code]
    A --> O[Operação: Minhas Lojas,<br/>06. Saídas, documentos, histórico]
    I[instalar-mac.command] -->|prepara agente, comandos, regras| A
```
1. Baixar o app do Claude (plano **Pro**), o **Obsidian**, e o zip do SistemaBaseX.
2. Descompactar em Documentos (fora de Downloads/OneDrive), criar ao lado a pasta vazia **Ambiente Claude**.
3. No Obsidian: *Open folder as vault* → `SistemaBaseX`.
4. Rodar o instalador (Node ≥ 22, Python, Pillow, Shopify CLI, Chrome).
5. No app do Claude, aba Code, escolher **Ambiente Claude** (não a SistemaBaseX) e pedir para ele ler o SistemaBaseX inteiro (prompt no passo 5 do Comece Aqui).
6. Apresentar a loja ("minha loja é a minhaloja.com, vendo bolsas") e o `basex-master` conduz.

## 2.3 O Obsidian e o grafo
- O Obsidian só **lê e organiza** os `.md`; o Claude faz o trabalho. O vault `SistemaBaseX` tem 319 notas e 571 links `[[ ]]` funcionando (grafo de conhecimento).
- Neste repositório, abra a **pasta inteira** como vault: os hubs `01-VTURB/temas` e `convidados` ligam vídeos, resumos, BASEX e MARKETING. Cores do grafo em `.obsidian/graph.json`.
- Dica: use *Filtros* → `path:"02-BASEX/sistema/SistemaBaseX"` para ver só o sistema.

## 2.4 Como as peças se conectam
```mermaid
flowchart TD
    YT[Canal VTURB<br/>177 vídeos] -->|baixar.py + resumos| VT[01-VTURB]
    C[Curso BaseX<br/>PDFs, slides, mapas] --> BX[02-BASEX]
    EC[ECOM Notion] --> E3[03-ECOM]
    VT --> MAN[00-MANUAL]
    BX --> MAN
    E3 --> MAN
    MK[04-MARKETING] --> MAN
    MAN --> CL[Claude: skills do repo]
    BX --> SYS[Vault SistemaBaseX<br/>no Obsidian + Ambiente Claude]
    SYS --> OP[Sua operação: lojas, criativos, anúncios]
```

## 2.6 Obsidian ↔ GitHub ↔ Claude (sincronização)
O vault **é** a pasta do repositório clonada no Mac. Para o que você escreve no Obsidian chegar aqui, e o que escrevo aqui chegar ao Obsidian:
1. Obsidian → Configurações → Plugins da comunidade → ativar → Procurar **Obsidian Git** → Instalar → Ativar.
2. Nas opções do plugin: *Pull on startup* ligado; *Auto pull interval* 10 min; *Auto commit-and-sync interval* 15 min (faz commit + pull + push). Branch: `claude/awesome-fermat-amq9xk` (ou `main` se unirmos).
3. Fluxo: eu faço commit/push aqui → o plugin traz para o Obsidian em minutos; você escreve notas → o plugin envia → eu faço `git pull` e leio.
4. Sem plugin: no terminal, `git pull` (trazer) e `git add -A && git commit -m "notas" && git push` (enviar).
Alternativas: Obsidian Sync (pago) ou iCloud não versionam nem falam com o GitHub; o Git é a escolha.
Cuidados: não guardar segredos no vault; evitar editar o mesmo arquivo nos dois lados ao mesmo tempo (conflito).
Para consultar: no Claude Code, abra a pasta do repo e use a skill `operacao-consulta`.
