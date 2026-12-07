# Análise: o que @gustavorosouza ensina e como executar

Fonte: [[transcricao]] (14 stories do Instagram, 07/12/2026). **Tudo é autodeclarado**: não verificamos faturamento, lucro nem ROAS. Moeda é R$ (operação brasileira, provavelmente infoproduto/saúde, nicho não informado). A nossa operação é dropshipping de marca na Europa; portanto adaptamos, não copiamos.

## 1. Tese
- Escalar é fácil; **o difícil é se manter escalado** (metáfora da mina).
- Duas alavancas: **(1) oxigenar a oferta** (criativos) e **(2) dados** (achar gargalos).
- Declara: 2.226 criativos testados em 2026, 1.184 (53%) nos últimos 5 meses; "10.4M | 20M" (meta, unidade não informada); múltiplos 7 dígitos/mês; sem contratar copy, gestor de tráfego ou editor (provável uso de IA/sistemas).
- Tabela de 12 criativos top: lucro R$ 33,9 mil a R$ 141,8 mil, **ROAS 1,78 a 2,32**. "Outros": lucro R$ 14 a 16,7 mil, ROAS 1,42 a 2,68. (Colunas sem cabeçalho nas imagens "Mais alguns/Outros" foram presumidas como Lucro × ROAS: inferência.)
- Leitura útil: o ROAS dos vencedores é baixo (~2). Lucro vem de **volume de criativos vencedores sustentados**, não de um criativo mágico.

## 2. Ideia → como executar no nosso caso

| # | Ideia | Passo a passo | Ferramenta / custo | Risco | Conecta com |
|---|---|---|---|---|---|
| 1 | Oxigenar a oferta: variar **ângulo, promessa, formato, mecanismo** | 1) Listar 5 ângulos (dor, desejo, status, prova, curiosidade) × 3 promessas × 3 formatos. 2) Testar 1 variável por vez (mesma oferta). 3) Registrar numa planilha: variável, gasto, CPA, ATC, decisão. 4) Do vencedor, criar 3–5 variações | Planilha/Notion grátis; Higgsfield/ElevenLabs conforme `13-ferramentas` | Testar demais sem aprender; claims proibidos na UE | [[../00-MANUAL/09-criativos]] se existir, `01-VTURB/sinteses/criativos-e-hooks`, `escala` |
| 2 | **Volume de testes** (2.226/ano ≈ 6/dia; 1.184 em 5 meses ≈ 8/dia) | Meta nossa realista: 10–20 criativos/semana no início, subir só com orçamento. Regra BaseX: matar CPC > R$5/ajustar equivalente em €; gaveta de teste separada | Meta Ads; orçamento de teste = CPA × 12 | Gastar sem caixa; fadiga de equipe | método BaseX (caixa de teste), `10-gates` |
| 3 | **50 formatos que escalam** (POV, diálogo, meme, UGC 1ª/3ª pessoa, react, depoimento, experimento social, telepatia, análise…) | 1) Baixar a lista no site dvncopy.com (só 10 nomes legíveis no print). 2) Escolher 5 formatos por produto. 3) Roteiro curto por formato (hook 3 s, prova, CTA). 4) Gravar com creator/UGC ou IA | Billo/Insense (UGC), custo em `lacunas/custo-de-creators` | Dependência de terceiro; formatos de nicho BR podem não valer na UE | `01-VTURB/sinteses/criativos-e-hooks` |
| 4 | **Podcast VTurb "Criativos White"** | Procurar nas transcrições VTURB o episódio e ler; "white" = sem promessas agressivas, mais seguro p/ conta | Já temos transcrições | Nenhum | `busca.py "criativos white"` |
| 5 | **Sistema de criativos orgânicos (mentoria M.C.E.)**: ROI 2+ | Replicar versão caseira: postar o criativo como orgânico (Reels/TikTok), manter o que tem retenção, depois pagar | Conta própria; sem custo | Mentoria é produto pago, conteúdo não visto | `04-MARKETING`, manual Instagram |
| 6 | **Dados: achar onde perde dinheiro** | 1) Funil diário: impressão → clique → ATC → checkout → compra. 2) Marcar gargalo (CTR baixo = criativo; ATC baixo = PDP/oferta; checkout baixo = frete/pagamento). 3) Mexer em **uma variável** | `ferramentas/minerador/meta_insights.py`, skill `analista-metricas-meta` | Decidir com amostra pequena | `10-gates-e-metricas`, `04-MARKETING/casos/olucaspinhas-agente-diario` |
| 7 | **Perguntar aos dados em linguagem natural** (story 08: chat de IA contando criativos com gasto) | Exportar insights p/ CSV/SQLite e perguntar ao Claude ("quantos criativos tiveram gasto em 30 dias?"). Automatizar via agente das 6h | Python + Claude; custo de tokens baixo | Dado sujo/mal nomeado | `11-skills-e-automacao` (Agente das 6h) |
| 8 | **Tabela lucro × ROAS por criativo** | Exportar do Gerenciador: por anúncio, lucro estimado = receita − custo − taxas − gasto. Ordenar por lucro. Cortar cauda, dobrar topo | Planilha | ROAS sem margem engana: ROAS 2 só lucra se margem bruta > 50% | equação do ticket do BaseX (CPA ≤ 30%) |
| 9 | **Crescer sem contratar** | Automatizar: briefing do vencedor para editor/IA, roteiro, variações, relatório. Contratar só gargalo comprovado | Skills do repo | Qualidade cai se não houver revisão humana | `11-skills-e-automacao` |

## 3. Limites e ressalvas
- Não sabemos nicho, margem, ticket nem se "lucro" é líquido; **ROAS ~2 pode ser ótimo ou ruim** dependendo da margem.
- Prints de stories: ordem não cronológica, textos cortados, números sem unidade na barra "10.4M | 20M".
- O público dele é BR; leis e plataformas diferem na UE (ver [[../00-MANUAL/lacunas/iva-oss-ddp]] e `compliance-ue`).
- Nada aqui substitui testar com o nosso dinheiro.

## 4. Perguntas abertas (para o usuário)
1. Quer que eu baixe/transcreva a aula do @gui.serraglio quando sair?
2. Você tem acesso à lista completa dos 50 formatos? (o print mostra só ~10).
3. Em qual moeda/mercado vamos medir ROAS alvo? (sugestão: sempre CPA vs 30% do ticket.)
