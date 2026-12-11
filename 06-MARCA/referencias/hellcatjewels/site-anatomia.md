# Anatomia do site da HellCat (leitura dos prints de 11/12/2026)

Evidências: `imagens/site-01` a `site-08` e `perfil.webp`. É marca do grupo do usuário; uso interno. Só vimos a home e a coleção "Ver tudo", em português de Portugal (/pt/). Não vimos a página de produto, o carrinho nem o checkout.

## 1. Seção a seção
| # | Seção | O que tem | Função |
|---|---|---|---|
| 1 | Barra de anúncio (marquee) | "Devoluções até 30 dias · Envio grátis para todo o mundo · Todos os anéis são ajustáveis" | Remove as 3 objeções (risco, frete, tamanho) antes de qualquer coisa |
| 2 | Cabeçalho | Ver Tudo, Mais Vendidos, Novidades, Coleções; logo do lince ao centro; busca; carrinho | Navegação mínima, marca no centro |
| 3 | Hero | Foto lifestyle (mão com 3 anéis + gato preto de olhos roxos + renda e cruz); eyebrow "COMBINA OS ANÉIS QUE QUISERES"; H1 "UM ANEL NUNCA CHEGA."; tabela de oferta; nota do desconto; CTA branco "Escolhe os teus anéis" | Promessa, oferta e ação na primeira tela |
| 4 | Faixa de confiança (4 blocos) | Envio rápido (grátis, seguimento, sai em 24h); Apoio humano (resposta em 24h, seg–sex); Qualidade premium (metal trabalhado, preto profundo, prateado ou vermelho-sangue); Devoluções fáceis (30 dias após a entrega) | Prova de que há uma operação real por trás |
| 5 | Divisor "papel rasgado" | Borda irregular preto/branco | Identidade visual entre seções |
| 6 | Grade de produtos | 4 colunas; foto em fundo branco; "Nome Ring"; US$29,90; selo "ATÉ 3 ANÉIS GRÁTIS"; botão "ADICIONAR AO CARRINHO" | Compra rápida; o selo repete a oferta em cada card |
| 7 | "USADO PELA ALCATEIA" | Carrossel de fotos de clientes (homens e mulheres, estilos diferentes) | Prova social em formato UGC |
| 8 | Newsletter | "JUNTA-TE À ALCATEIA" + e-mail | Captura para o CRM |
| 9 | Rodapé | Tagline "Anéis góticos para corações sombrios"; contato 24h; 5 coleções; Ajuda; Legal; pagamentos; idioma | Confiança e navegação |

## 2. A oferta (construção)
- **Mecânica:** Compra 1 → Leva 2 grátis; Compra 2 → Leva 3 grátis ("em todos os anéis da loja"; o desconto é automático no carrinho).
- **Preço único de US$29,90** por anel, sem tamanhos, sem variantes. Fica fácil de entender e de montar um carrinho.
- **Repetição:** a oferta aparece em 5 lugares (hero, selo de cada card, Instagram, artes de campanha, destaque "Buy 1 Get 2").
- **Valor percebido:** o cliente vê "grátis" e a joia como "peça de coleção" (nomes de personagem), não como commodity.
- **Tamanho ajustável + 30 dias + frete grátis** formam o trio que derruba as objeções.

### Economia (com as premissas do manual: anúncio 30%, taxas 10%, custo ≤35%)
Se o cliente leva **3 anéis pagando US$29,90**, o custo máximo dos 3 anéis + frete + embalagem é **US$10,47** (~US$3,49 por anel). Se leva **5 pagando US$59,80** (compra 2), é **US$20,93** (~US$4,19 por anel). Com o pack de **US$39,90** do Instagram, é US$13,97.

| Pack | Receita | Custo máx. (35%) | Lucro por pedido | Lucro em 500 pedidos, 5% devolução (cenário pior → melhor) |
|---|---|---|---|---|
| 3 anéis por $29,90 | $29,90 | $10,47 | ~$7,47 | $2.990 → $3.326 |
| 3 anéis por $39,90 | $39,90 | $13,97 | ~$9,97 | $3.990 → $4.439 |
| 5 anéis por $59,80 | $59,80 | $20,93 | ~$14,95 | $5.980 → $6.653 |

(`ferramentas/simula_devolucoes.py --ticket X --custo 0.35`; o script imprime € e deve ser lido na moeda do ticket.)
**Inconsistência a esclarecer:** o Instagram diz "3 anéis por $39,90"; o site mostra $29,90 por anel com "leva 2 grátis". Qual é o preço que o cliente paga no carrinho? Isso muda toda a margem.

## 3. Copy
- **Segunda pessoa informal** (tu): "Combina os anéis que quiseres", "Escolhe os teus anéis", "Perdeste-te no escuro?".
- **H1 em frase curta e provocadora**, que vende a oferta sem falar de preço: "Um anel nunca chega."
- **Vocabulário de tribo:** "alcateia", "corações sombrios", "relíquias profanas", "presságios sombrios". Cada palavra reforça a identidade.
- **Verbos de comando** nos botões: Escolhe, Adiciona, Junta-te, Subscreve.
- **Benefício antes de característica:** "Todos os anéis são ajustáveis" (some o medo do tamanho) antes de falar de metal.
- **Microcopy de confiança com número:** 24 horas, 30 dias, seg–sex.
- **Nomes de peça** no padrão "Adjetivo + Substantivo + Ring" (Black Talon, Bleeding Bloom, Crimson Drip, Dark Sun, Raven's Oath, Witching Hour). Nomes de coleção: Romance Sombrio, Criaturas da Noite, Relíquias Profanas, Metal Fundido, Presságios Sombrios.

## 4. Imagens (tipos)
1. **Hero lifestyle**: mão com anéis + elemento de personalidade (gato, renda, cruz) + paleta fechada.
2. **Produto em fundo branco**: limpo, sombra suave; tem cara de foto de fornecedor/render. **[risco]** direitos de imagem e promessa vs. produto real.
3. **UGC de clientes** ("Usado pela alcateia").
4. **Artes tipográficas de oferta** (Instagram): fundo escuro, título serifado/condensado, preço em lilás.
5. **Embalagem** (caixa em forma de caixão).

## 5. Riscos e pontos de atenção
- "Grátis" só é aceitável se o preço efetivo estiver claro no carrinho (FTC/UE). Mostrar a conta final ("3 anéis por $29,90").
- Fotos de produto em fundo branco podem ser de fornecedor: preferir fotos próprias ou amostras; conferir direitos.
- Joias: níquel, chumbo, cádmio; declaração do material.
- UGC deve ser de clientes reais ou creators com parceria declarada.
- Página do produto, carrinho e checkout não foram analisados: pedir prints.

## 6. O que adaptar para outra marca
Ver [[../../../00-MANUAL/22-padrao-de-loja-de-nicho]] (o molde). O que muda: tribo, bordão, mascote, paleta, nomes, fotos, vocabulário, idioma. O que não muda: ordem das seções, oferta repetida, trio de confiança, UGC, grade limpa.
