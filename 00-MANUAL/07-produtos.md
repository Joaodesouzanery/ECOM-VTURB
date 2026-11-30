# 7. Produtos e nicho: como pesquisar, escolher e validar

Fonte completa e fiel: [fontes/fatos-produtos-nicho.md](fontes/fatos-produtos-nicho.md). Notas-base no vault: `02. Conhecimento/Produtos & Oferta/*`, `Estratégia & Nicho/*`, `Operação Dropshipping/Definição de nicho/**`, skills 86, 87, 113, 136, 137, 43, 57; textos [[Doc Introdução]], [[Doc Conceitos necessarios]], [[Doc Oferta e Precificação]], [[Bloco 06 - Precificacao - Slides]], [[Aula 1 - Mineração e Marca - Passo a passo]].

## 7.0 A tese central
- **Produto/oferta primeiro, nicho depois** ("o primeiro puxa o segundo"). Escolher o nicho antes leva a pegar "o produto menos pior" e a uma loja **semi-genérica**. Exemplo do curso: uma loja de acessórios femininos pronta e sem produto foi apagada quando apareceu a oportunidade de um produto; virou a loja de relógios ("6M em 12 meses").
- **Não validar nicho em loja genérica:** ela impede isolar a culpa do produto (comunicação fraca, ambiente que não converte, falta de domínio do nicho, comparação com marketplace, falta de conteúdo autoral, investimento baixo).
- **Produto × execução:** produto fraco + execução ideal = "0 a 0"; produto forte + execução fraca = negativo; é preciso os dois.
- **Postura do curso:** o esforço é estratégico (nicho, persona, comunicação, oferta). "Você não vende produto, vende **prioridade**"; "o jogo é *vale a pena* × *não vale*, não barato × caro".

```mermaid
flowchart TD
    A[Ideias: 4 fontes + 5ª] --> B[Filtros de produto]
    B --> B1{Estabelecido no<br/>mercado tradicional?}
    B1 -- Não --> X[Descarta]
    B1 -- Sim --> B2{Gap de preço<br/>ou de demanda?}
    B2 -- Não --> X
    B2 -- Sim --> B3{Teste dos 30 s<br/>passou em 2 de 3?}
    B3 -- Não --> X
    B3 -- Sim --> C[Viabilidade do nicho<br/>10+ operações + Moscow]
    C --> C1{Cabe no seu caixa<br/>e no seu alcance?}
    C1 -- Não --> X
    C1 -- Sim --> D[Micronicho + persona]
    D --> E[Seleção de ~6 produtos<br/>com papéis na escada]
    E --> F[Cotação com 3+ fornecedores]
    F --> G{Margem ≥25% e<br/>custo ≤40% do ticket?}
    G -- Não --> H[Renegociar → bundle → subir preço]
    H --> G
    G -- Sim --> I[Loja + criativos + teste]
```

## 7.1 Como achar ideias
**As 4 fontes** (nota `01. 4 Fontes de Ideia de Produto`, Aula 18; **2 h**, nível iniciante). Meta: **5+ candidatos de nicho, com 3+ lojas-modelo cada**, e pré-julgamento de qual tem mais chance.
1. **Loja antiga sua:** produtos que já se destacavam (você já conhece persona e talvez fornecedor).
2. **Loja-espelho:** marca que você admira ou consome (aqui ou fora).
3. **Senso comum / persona próxima:** você, amigos, família; tendências regionais (Natal, volta às aulas, virais).
4. **Mercado puro (cego):** no **"Disparo"**, com filtros **Shopify + 10+ anúncios ativos + last seen recente + idioma EN ou país da UE**; rolar, achar padrão, escolher segmento.
5. **5ª fonte (abordagem Bryan Santos, LATAM):** YouTube **sem premium** (3 pontinhos do anúncio → "ver mais anúncios deste anunciante", com **VPN** do país-alvo) + **gap temporal Brasil–LATAM** (recriar produtos que escalaram no BR 2–3 anos antes).

**Fluxos:** com ideia → GPT (agente de palavras-chave) → palavras **nativas** da UE → Disparo por palavra-chave → 10+ lojas similares → análise. Sem ideia → Disparo com filtros → segmento → volta ao fluxo anterior.
**Palavras-chave:** use o GPT, **não o Google Tradutor** ("o GPT pesquisa como nativo"). Na mineração: termos em inglês e na língua de cada país (exemplo oficial: `men's watch, watches, montre homme, herrenuhr`); termo genérico demais ("watches") traz smartwatch e loja de departamento.
**Ferramentas:** Acervo de Nichos BaseX (skill 113; levantamento de 10/11/2026: **15 nichos, 2.532 lojas, 692 dossiês, sem veredito**; trilhos Descoberta rara, Explodindo agora, Escalando, Perene, Consolidada; 829 lojas sem trilho), Google Trends, SimilarWeb, Semrush/Ahrefs, marketplaces (preço e diferenciação). Observação do autor: saturação é da **comunicação no topo de funil**, não do nicho; para 2025 buscar nicho não convencional com **gap de preço + gap de demanda** (exemplo: miniaturas de carros, camiseta R$ 250 ancorando miniatura R$ 400; o texto avisa que também pode saturar).

## 7.2 Requisitos para o produto
| # | Requisito | Regra e números |
|---|---|---|
| 1 | **Estabelecido** no mercado tradicional | Produto "vencedor"/inovador só atinge os *innovators* (**2,5%**); o estabelecido alcança **81,5%** da base apta (laggards 16% só compram marca muito consolidada). Commodities de consumo (vestuário, acessórios, decoração, utilidades) evitam depender do "próximo gadget" e permitem marca em compra recorrente; o papel muda de "convencer que é necessário" para "convencer que **você é boa opção**" |
| 2 | **Gap de preço** | O **segmento inteiro** cobra caro e você cobra pouco pelo mesmo valor percebido. Válido: colar folheado a €40 × joalheria €200+; berloque €25 × Pandora €55–60. **Não é gap:** vender abaixo de grife (tênis a €60 contra €900). Teste: *tirando a marca, o produto ainda tem preço esperado alto?* Se não, é só produto barato. O que quebra o gap: ser visto como **degrau abaixo** (réplica/bijuteria) — é 100% branding. **Teto = gap; piso = margem** |
| 3 | **Gap de demanda** | Demanda maior que a oferta de quem comunica bem; saturação mede-se pela **forma de comunicar**. Melhor caso: gap de preço + de demanda |
| 4 | **Não ser commodity pura** | Ver 7.3 |
| 5 | **Realidade europeia** | Commodities são muito baratas na Europa; o jogo é "commodity com **experiência premium**"; a diferença de preço precisa compensar (10–20 €) a troca de marca; a Doc Conceitos chama de "mito" o "vou ganhar na diferença de preço" |

## 7.3 Commodity × não-commodity (nota `03. Produto Commodity vs Nao-Commodity`)
**Teste dos 30 segundos** (passar em 2 dos 3): (1) foto ao lado de 5 concorrentes sem logo: alguém acerta a sua? (2) o cliente acha o mesmo item na Amazon/Google Shopping em <1 min? (3) se subir 20%, quantos compram?

| | Commodity | Não-commodity |
|---|---|---|
| Decisão do cliente | preço e prazo | desejo, confiança, encaixe |
| Margem típica | **10–25%** | **45–75%** |
| Vida útil na loja | 3–8 semanas até saturar | meses ou anos |
| Custo de tráfego | sobe todo mês | estabiliza (criativo com ângulo próprio) |

- **Conta que mata:** cabo USB-C (custo €1,80 + frete €2,20; venda €9,90; clique ~€0,45; conversão ~1,2% ⇒ ~€37 por venda) não fecha em nenhum cenário. Como **kit de bancada** (4 cabos + case magnético + garantia 2 anos) a €39,90, custo €9, sobra €30,90.
- **Dois eixos:** comparabilidade × necessidade de educação. **Pior quadrante:** commodity que exige explicar mecanismo (ex.: máscara LED do AliExpress vendida por 200 lojas): você paga a educação do mercado e o cliente compra do mais barato. **Melhor:** não-commodity com mecanismo nomeado + marca + garantia.
- **5 alavancas para sair da commodity:** (1) bundle com lógica; (2) nicho de público; (3) mecanismo nomeado; (4) marca e experiência (embalagem, unboxing, garantia de 30 dias, atendimento em 2 h); (5) exclusividade de sourcing (private label, MOQ 300 com molde alterado — só citada).
- **Exemplo:** copo **Stanley Quencher** a US$ 45 × genérico US$ 15 (cores em coleção limitada, base para porta-copo, criadoras no TikTok; US$ 750 mi em 2023).
- **Quando commodity ainda serve:** produto de entrada com upsell, estoque local em 48 h, item complementar, canal orgânico/SEO.
- **Checklist (falhou em 3 ou mais = descartado):** passou em 2 dos 3 do teste; mecanismo em 1 frase; público nomeável; **margem bruta >60%**; sabe o que vai em volta (bundle/marca/garantia/sourcing); não está na 1ª página da Amazon do país-alvo com entrega em 48 h. ⚠ A margem "bruta >60%" e a "líquida 25–30%" são métricas diferentes e o arquivo não as concilia.

## 7.4 Viabilidade do nicho (**2–5 dias**, ≈ 3 dias por candidato)
Nota `01. Análise de Viabilidade de Nicho`. Princípio: benchmark de **viabilidade** mede o esforço para competir, não é cópia.
1. Coletar **10+ operações**: 3–4 marcas tradicionais + 6–7 digitais bem ranqueadas (Google Shopping, mais anúncios).
2. Capturar: site (print de home e PDP, GoFullPage), Instagram, anúncios (quantidade/formato), oferta (preço/bundles), audiovisual estrutural e de GTM.
3. Achar padrões (ex.: 80% têm fotografia autoral em fundo branco).
4. **Matriz Moscow:** **≥70% = Deve ter**; 30–70% e correlacionado com faturamento = Deveria ter; <30% mas melhora a experiência = Pode ter; ausente nas top = Não deve ter. Exemplo óculos: *deve ter* ensaio dedicado em todos os produtos, múltiplas ambientações com modelos, fotografia conceitual, produtos abaixo de €200, criativos gravados no celular, UGC.
5. **Regra de descarte:** se você não consegue executar **qualquer** item do "Deve ter", descarte o nicho.

**Viabilidade financeira e de execução:** (a) existe fornecedor com custo que permita mark-up saudável dentro do gap? (b) o caminho ideal cabe no caixa? "Mais vale um nicho menos exigente com atuação excepcional." (c) perfil dos sócios (ex.: público feminino com sócios só homens). **Erro "Joãozinho":** kit fitness feminino exigia **R$ 7.500 + tráfego**; ele tinha **R$ 3.000**, cortou ensaio/influenciadores/personalização "como MVP" e não se sustentou: se não há caixa para o caminho ideal, estude um MVP embasado ou escolha oportunidade de menor barreira.

**Graus de nichagem** (nota 03, Aula 22): genérica (não) · macronichada (difícil) · nichada (sweet spot) · **micronichada** (só relógios, só berloques: **melhor para a 1ª operação**) · OneProduct (3ª–4ª operação). 8 benefícios da micronichada: especialista percebido; ecossistema coeso (1 ensaio cobre ~80% do site); investimento menor (10–15 produtos); persona única; reaproveitamento de dados; CPA menor; remarketing/RFM mais simples; GTM mais barato para o produto N+1. Anti-padrão: "loja Frankenstein".

## 7.5 Mineração e raio-X dos concorrentes
| Etapa | Skill / comando | Como e prazo |
|---|---|---|
| Minerar lojas | `/minerar-concorrentes` (136) | termos × países; **máx. 10 lojas**; 5–8 min para 4 termos × 3 países; 4 filtros da casa: **50–200 anúncios ativos** (com 2 mil o volume vende até criativo ruim), **preço mediano 49–79**, **loja de coleção ≥20 produtos**, **oferta com contexto**. 3 lojas passam ao raio-X (as votadas **Usar** na aba Mercado) |
| Raio-X | `/raio-x-concorrente` (137) | coleta 1–4 min (~300 MB por concorrente, `--max 80`); classifica formato (12), gancho (4), funil, oferta, ângulo; 5 perguntas ao dono (formato dominante e mais longevo; peça mais antiga; o que testou e desligou rápido; oferta e motivo do desconto; **o que se repete: "em duas lojas é padrão, em uma é hipótese"**) |
| Raio-X de loja | `/raio-x-loja-referencia` (82) | 8 dimensões (1ª impressão, navegação, coleção, PDP, carrinho/checkout, conteúdo/bandeiras, visual, técnico); bandeiras B1.1–B6.5; pontuação = impacto × confiança × facilidade |
| Dossiê | `/dossie-do-nicho` (86) | HTML/PDF de 15–17 telas; "nada de chute"; **dois arquétipos de oferta que nunca se misturam:** agressiva (preço de 2 dígitos, 50–70% off, riscado ao dobro) × premium (3 dígitos, escada curta 15–25% ou nada) |
| Criativos do concorrente | `/minerar-criativos-fb` (43) | ver [09](09-criativos-copy-e-video.md) |
A Central do nicho (abas Mercado, Referências, Banco, Produtos [mais vendidos, coleções, CSV Shopify], Site, A marca, Criativos, Tráfego, Tasks) guarda tudo. **Dias no ar** é o único sinal público de venda: ≥90 dias = vencedor; 3 dias = teste.

## 7.6 Persona
Fontes: analytics, insights do Instagram/Facebook, relatórios Shopify, SEMrush/Ahrefs/SimilarWeb, **avaliações e comentários**, Reddit, Quora, grupos. Ficha: nome, idade/gênero, profissão/renda, objetivos, dores, comportamento de compra, canais. No curso (Aula 1, parte 3, `/apresentar-nova-marca`): perguntas (para quem vendo, idade e momento, faixa de preço, como quer ser vista, o que teme errar) e fecho com **"e daí?" três vezes até a dor final, o desejo e 3 frases reais de quem compra**, cada ponto com a fonte. Validar por teste A/B e mídia paga.

## 7.7 Seleção de ~6 produtos (skill 87)
- **Gate:** a skill pesquisa e sugere; **você valida** antes do PDF.
- **Papéis na escada de valor:** **Herói** (maior valor percebido, ancora o premium), **Desejo** (o mais fotogênico, aparece no anúncio), **Isca/porta de entrada** (barato, "o primeiro sim"), **Recorrência** (vende o ano todo), **Uso diário** (dá o 2º item no pedido), **Emocional/presente** (data comemorativa).
- **Tese:** o "vão de mercado" — referência aspiracional cara a uma fração do preço, **uma estética só**.
- **Honestidade técnica:** escrever o que o produto realmente é (moissanita × zircônia; prata 925 com banho); "diamante" quando não é gera devolução, contestação e conta bloqueada. **Foto, vídeo e caixa são parte do produto.**
- **Achar o link exato do fornecedor:** busca por imagem do AliExpress peça a peça, comparar lado a lado ("exato" = mesma peça, todo detalhe igual); Google Lens/Bing travam; numa lista de 209 peças ~13% dos "exatos" eram só parecidos.
- **Padrão-ouro — Estudo de Joias** (escada: isca = argolinha com pendente; emocional = colar coração; recorrência = argolas cravejadas; uso diário premium = pulseira flexível; desejo = pulseira riviera; **herói = anel solitário**). Por que joia: peso mínimo (frete barato), margem pela distância custo × valor percebido, calendário previsível (Natal, Namorados, Mães…), baixa troca (anel precisa de tabela de aro). Compradores: presenteador (homem 25–55) e autopresente (mulher 25–50).
- **Quantos produtos:** o curso manda perguntar ao Claude; os números nos arquivos são **~6** (seleção) e **10–15** (micronichada). Próximo passo: cotação.

## 7.8 Preço e margem do produto
| Item | Regra |
|---|---|
| Equação | Ticket 100% = **ads 30% + taxas 10% + custo com frete 30–35% + margem líquida 25–30%** |
| Preço | **Custo ÷ (1 − 0,30 − 0,10 − margem)**: margem 25% ⇒ ×2,86; 30% ⇒ ×3,33; atalho: **×3** |
| Margem Europa × Brasil | 25–30% × 20% (volume menor na Europa; "validado em campo pela equipe"); ~30–50% menos pedidos com o mesmo investimento (skill 57) |
| Se custo >40% do ticket | "o problema é fornecedor, não preço": **renegociar → bundle → subir preço** (aceitar margem de 15% "esperando volume" **não** é saída) |
| Status por margem | <20% reprovado · 20–24,9% só com AOV · 25–29,9% aprovado · 30–34,9% sweet spot · ≥35% premium |
| Gap (skill 57) | preço <60% do senso comum = gap forte; 60–90% moderado; ≥90% sem gap |
| CPA alvo / teste / caixa | **CPA = ticket × 0,30**; teste/dia = CPA × 3; **caixa = CPA × 12 + fixos** (ticket €40 → CPA €12 → €144; €60 → €18 → €216; €90 → €27 → €324) |
| AOV | orderbump (10–30% do ticket; margem 60–80%); cross-sell +10–20%; upsell pós-compra 30–50% off; **bundle 2× ≈ ticket ×1,7–1,8; 3× ≈ ×2,4–2,6** |
| Ancoragem | *compare-at* 150–200% do preço (só se verdadeiro) |
**Casos:** cuecas de bambu (custo €25,29): a €59 reprova (custo 43% do ticket), a **€79,90 com bundle fecha (32%)**; camisa tech (Doc Oferta): fornecedor $9 + CPA $15 = $24, venda $30 (20%), packs 3 por $48 e 5 por $66; berloque (marca R$ 550 × operação R$ 130 por 12 pulseiras). **Missão antes de montar a loja:** fechar 5 números — preço de venda, margem, CPA ideal, **CPA máximo** e caixa de teste. Ticket de €600 exigiria CPA-alvo de €180 e >€2.000 de caixa de teste ("a escolha do produto é sobre o que o seu caixa aguenta testar").

## 7.9 Erros comuns citados
Definir nicho antes de achar produto; validar em loja genérica; analisar 1–2 operações em vez de 10+; não incluir marcas tradicionais; confundir "deveria ter" com "deve ter"; focar numa ideia única sem comparar; pular do Disparo ao cadastro de produto; Google Tradutor; cortar o caminho ideal achando que é MVP; trabalhar produto inovador (2,5%); confundir preço alto com não-commodity (€89 num item de €12); vender abaixo de grife e chamar de gap; margem de 20% na Europa; produto sem conta de CPA e caixa; loja Frankenstein; misturar arquétipos de oferta; copiar criativo de concorrente; segmentar países cedo demais; overselling técnico ("diamante"); anel sem tabela de aro; vestuário **sem tabela de medidas** (gate de bloqueio).

## 7.10 Ferramentas, skills e prazos
| Etapa | Skill / fonte | Prazo |
|---|---|---|
| Ideias | 4 Fontes + Disparo + GPT | 2 h |
| Ver nichos | 113 `ler-acervo.mjs` | minutos |
| Minerar / raio-X / criativos | 136 · 137 · 43 | 5–8 min · 1–4 min · 3–5 min |
| Dossiê / Seleção | 86 · 87 | não informado |
| Cotação | 117 | 2–5 dias |
| Viabilidade manual | nota 01 | 2–5 dias (~3/candidato) |
Decisão registrada em `Minhas Lojas/Meus nichos.md` (entrar / observar / descartar). Skills 03, 05, 06, 47 operam o catálogo (não escolhem produto).

## 7.11 Lacunas e dúvidas
- `Pesquisa ativa e passiva de produtos.md` (linkado no canvas "Ordem de leitura") **não existe** no vault; os "5 critérios finais" e "Critérios de Viabilidade Final" são citados sem arquivo; "Aula 18", "Filosofia de Mineração no YouTube", "Gap Temporal" e "Estrutura Multi-Loja" só aparecem como referência.
- O **"Disparo"** é citado sem tutorial (pode ser o Acervo ou ferramenta externa).
- **Sazonalidade** só com datas do Brasil; sem calendário europeu.
- **Peso, frete e ticket** só têm regra no Estudo de Joias e na faixa de €39–79; sem regra numérica de peso máximo.
- Persona e benchmarking teóricos são genéricos (o método prático está nas skills 136/137 e na Aula 1).
- Não há critério explícito para provar que um produto é "estabelecido" além de a persona entender a necessidade e existir no varejo tradicional.
- Doc Escolha de Países: o OCR mistura as colunas dos países (risco de associar ticket ao país errado).
