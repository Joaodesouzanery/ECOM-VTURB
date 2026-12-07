# Caso @olucaspinhas: operação com agentes diários (story de 07/12/2026)
Fonte: print de Instagram Story enviado pelo usuário (`imagens/olucaspinhas-story.jpg`). **Autodeclarado**: o número "acertividade de 98%" não tem método nem prova; trate como relato, não como benchmark.

## O que o story afirma (transcrição)
"Depois de 30 dias de muito trabalho a estrutura da minha empresa está 100% redonda e funcional com base em métricas e com acertividade em 98%":
- **Tráfego:** todo dia às 6h, o agente lê Meta, Google, TikTok e Shopify e separa o que escalar, observar e cortar.
- **Criativos:** gera variações a partir do que mais performou, com as fotos reais de cada perfume (forma automática).
- **Briefing** do criativo vencedor direto para o editor e para o designer (variações).
- **CRM:** análise diária dos flows de e-mail e da receita que cada um traz.
- **Lojas físicas na Espanha:** vendas atualizadas sozinhas todo dia; prospecção diária de boutiques, perfumarias e barbearias por DM, com meta e resultado do dia.
Imagens: criativo "The art of the night" (loja de perfumes, mercado espanhol) e um painel em tablet.

## Como reproduzir no nosso repositório
| Peça do story | Como fazer aqui | Ferramenta/arquivo | Estado |
|---|---|---|---|
| Agente das 6h (escalar/observar/cortar) | Rotina diária que lê métricas e aplica as regras do curso (matar CPC>R$5; +20% 3×/semana; CPA < CPA máx.; funil 100%) e escreve um relatório | `ferramentas/minerador/meta_insights.py` (Meta, precisa do token), skill `analista-metricas-meta`, regras em `00-MANUAL/05` e mapas Meta Ads | Meta pronta p/ testar; Google/TikTok/Shopify **a construir** (APIs próprias, ver `lacunas/`) |
| Variações a partir do vencedor | Matriz ângulo × formato; manter o vencedor e variar 1 elemento por vez | `00-MANUAL/09`, skills 120, 139, 108, 31, 141 | Processo existe; automação do gerador a construir |
| Briefing para editor/designer | Skill de briefing de criativo em vídeo | skill 60 e `_engine/briefing-criativos` | Existe |
| CRM/flows | Klaviyo: flows de abandono, pós-compra, recompra; relatório diário por flow | skill 122, `00-MANUAL/16-funis.md` | Config existe; relatório a construir |
| Lojas físicas + DM | Fora do escopo do nosso drop (modelo B2B de revenda) | — | Ideia, não adotar agora |
| Agendamento às 6h | Tarefa agendada (cron) no Claude Code/servidor que roda o agente | `create_trigger`/agendador | A configurar |

## Cuidados
- Dados de uma loja de perfumes na Espanha, não o nosso nicho; teste com a nossa conta antes de confiar.
- Um agente que "decide cortar" deve **recomendar**, e quem aperta o botão é o dono (o próprio SistemaBaseX não sobe campanha).
- Tokens das plataformas só em `.env` local; nunca no chat nem no GitHub.
Relacionados: [[11-skills-e-automacao]] (agentes sugeridos), [[14-plano-30-dias]].
