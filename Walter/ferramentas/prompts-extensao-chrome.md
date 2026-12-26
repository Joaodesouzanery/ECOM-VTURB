# Prompts prontos para a extensão do Claude no Chrome

Copie, cole na extensão e acompanhe. Os dois só pesquisam: não curtem, não seguem, não compram e não mandam mensagem.

## 1. Avaliar lojas de referência (14/12/2026)
Cole a lista de lojas primeiro e o prompt embaixo. Rode de 3 a 5 lojas por vez: com 10 de uma vez a extensão costuma pular dados. Os critérios são os que o Aure escolheu ([por quê](../F1-concorrentes-e-paises/como-avaliar-oferta-e-nicho.md)).

```
Você é um analista de dropshipping global. Acima estão as lojas de referência. Para CADA loja, pesquise na Meta Ad Library (facebook.com/ads/library, sem login, categoria "Todos os anúncios", país "Todos") buscando pelo nome exato da marca ou pelo domínio, e abra também o site da loja.

Para cada loja, colete:

1. ANÚNCIOS ATIVOS: número total de resultados ("~N resultados") e quantos foram criados nos últimos 7 e 14 dias.
2. TEMPO ATIVO: data do anúncio ativo mais antigo e quantos anúncios estão rodando há mais de 30 dias.
3. DUPLICAÇÕES (sinal mais forte de escala): quantos criativos aparecem repetidos ou com "X anúncios usam esse criativo/várias versões". Liste os 3 criativos mais duplicados (descrição curta + nº de versões + há quanto tempo rodam).
4. COMENTÁRIOS E REAÇÕES: abra os 3 anúncios mais antigos ou mais duplicados e leia os comentários no post. Diga se há comentários de comprador real ("comprei", "chegou", foto do produto, pergunta de tamanho/prazo), reclamações (atraso, golpe, qualidade) e o volume aproximado de reações/comentários.
5. OFERTA (o mais importante): qual é a oferta exata (ex.: Buy 2 Get 3, kit, % off), preço cheio e preço riscado, preço por unidade na oferta, frete grátis ou não, garantia/devolução, se o desconto é aplicado automático no carrinho, upsells/bumps. Dê uma nota de 0 a 10 para a atratividade da oferta para um público global e explique em 1 frase.
6. PAÍSES: quais países aparecem na segmentação dos anúncios e em que idioma está a loja e os anúncios.

Regras: não invente números. Se não conseguir ver um dado, escreva "não encontrado". Não faça login nem compras.

Entregue no final:
A) Uma tabela com uma linha por loja: Loja | Link | Anúncios ativos | Novos 7d | Mais antigo | Duplicações | Qualidade dos comentários (forte/média/fraca) | Oferta | Preço por unidade | Nota da oferta | Países.
B) Uma nota final de 0 a 10 por loja: Duplicações 30%, Oferta 30%, Comentários 15%, Tempo ativo 15%, Anúncios ativos 10%.
C) Ranking das lojas da melhor para a pior, e 3 padrões que se repetem entre as melhores (oferta, ângulo de criativo, países).
```

## 2. Achar influenciadores góticos para a HellCAT (17/12/2026)
A oferta no texto foi atualizada em 26/12. **Confira o preço no site antes de usar.** Já existe uma [lista inicial](../referencias/influenciadores-goticos.md).

```
Você é um pesquisador de influenciadores para a HellCAT (hellcatjewels.com), uma marca de anéis góticos ajustáveis (caveiras, serpentes, cruzes, lua, prata escura). 1 anel por US$34,90, 3 por US$69,90 (Buy 2 Get 1 Free) e frete grátis para o mundo todo. Público: pessoas de 18 a 35 anos que gostam de estética gótica, alternativa, dark, witchy, grunge e metal.

OBJETIVO
Encontrar 30 influenciadores de fora do Brasil que combinem com a marca, de preferência nos EUA, Reino Unido, Canadá, Austrália e Alemanha. Quero micro e pequenos perfis (de 3 mil a 150 mil seguidores), não celebridades.

ONDE PROCURAR (abra cada um em uma aba nova)
1. Instagram: hashtags #gothfashion #gothgirl #alternativefashion #gothjewelry #witchyaesthetic #darkaesthetic #goth #gothstyle. Abra os posts em "Mais recentes" e os perfis que aparecem.
2. TikTok: busque "goth outfit", "goth jewelry haul", "alt fashion", "goth rings" e "witchy style".
3. Veja quem marca ou é marcado pelos concorrentes Mob Dark, The Goth Society, Gthic e Killstar. São criadores que já aceitam parcerias com marcas de joia gótica.
4. Na aba "Sugeridos para você" de bons perfis, siga os parecidos.

CRITÉRIOS (um perfil só entra se cumprir todos)
- Estética gótica ou alternativa de forma consistente, não só um post.
- Mostra mãos, acessórios ou outfits (os anéis precisam aparecer).
- Postou nos últimos 30 dias.
- Engajamento real: os comentários são de pessoas, não só emojis ou bots. Estime curtidas médias ÷ seguidores.
- Mora ou fala para um público dos países-alvo (idioma inglês ou alemão).
- Fica de fora: perfil adulto/explícito, perfil que só reposta, conta de loja.

O QUE ANOTAR DE CADA UM (em uma tabela)
Nome | @ | Rede | Link | Seguidores | Curtidas médias (últimos 6 posts) | Engajamento estimado % | País | Estilo (goth, witchy, grunge, metal...) | Já fez parceria com marca? Qual? | E-mail ou contato na bio | Nota de 1 a 5 de fit com a HellCAT | Por quê.

REGRAS
- Não siga, não curta, não comente e não mande mensagem para ninguém. É só pesquisa.
- Não faça login nem aceite nada em nenhum site.
- Não invente números. Se não conseguir ver algo, escreva "não visível".
- Pare a cada 10 perfis e me mostre a tabela parcial antes de continuar.

NO FINAL
Ordene a tabela pela nota de fit e destaque os 10 melhores para a primeira rodada de contato (envio de anéis grátis em troca de conteúdo).
```
