# Mapa dos anúncios da HellCAT

O passo a passo dos mentores no Meta Ads desde 11/12, para repetir em lojas próprias. Lido em 30/12/2026, só leitura. Números que se atualizam sozinhos: [dados-automaticos.md](../ferramentas/mapa-anuncios/dados-automaticos.md). Versão com imagens e a operação completa: [Página central](https://claude.ai/artifact/Vcu6bvkatxbGEJEpFRViWd), abas "Mapa da operação" e "Mapa dos anúncios".

**Em uma frase:** eles testam uma pergunta por vez, primeiro qual arte vende, depois em qual país. De 11 a 29/12: R$2.780, 12 vendas creditadas pelo Meta. O custo por venda (CPA) foi de R$242 na 1ª semana para R$89 na última (amostra pequena).

## As 3 campanhas
| Campanha | Pergunta | Verba por dia | Estrutura | Resultado até 30/12 de manhã |
|---|---|---|---|---|
| Ads 01 (WW) | Qual arte vende? | R$100, depois R$50 | 1 público aberto, mundo todo menos 16 países, 10 artes | R$1.593, 9 vendas, CPA R$177 |
| Ads 02 (Teste de Países) | Qual região vende? | R$180 | 5 regiões, as mesmas 5 artes em cada | R$757, 0 vendas |
| Ads 03 (Teste de Países) | O mesmo, com artes novas | R$100, depois R$50 | As mesmas 5 regiões, outras 5 artes | R$462, 3 vendas, CPA R$154 |

Todas: objetivo Vendas, otimização para Compra, CBO, menor custo sem teto, público aberto de 18 a 65 anos.

## Quando desligam
| O que | Dias | Gasto | Carrinhos | Checkouts | Vendas |
|---|---|---|---|---|---|
| 4 regiões da Ads 02 | 2 | R$18 a R$119 cada | 0 | 0 | 0 |
| CTV-25 + 26 (Nórdicos) | 3 | R$184 | 8 | 0 | 0 |
| AD7 | 4 | R$87 | 26 | 0 | 0 |
| AD1 | 5 | R$143 | 34 | 1 | 0 |
| AD5 | 5 | R$52 | 41 | 1 | 0 |
| Região Inglês, Japão e Israel (Ads 03) | 7 | R$76 | 0 | 0 | 0 |
| AD10 | 10 | R$259 | 147 | 9 | 1 |
| AD3 | 12 | R$250 | 97 | 6 | 0 |
| AD2 | 13 | R$374 | 197 | 13 | 2 |
| AD6 | 16 | R$160 | 11 | 0 | 0 |
| AD9 | 19 | R$78 | 27 | 2 | 0 |

- Quase todas as mudanças são entre 22h e 1h30.
- **Lição do AD2:** desligado em 23/12 com 2 vendas, religado em 27/12, vendeu mais 4 em 3 dias. Hoje tem 7 vendas a R$78.

## Como nascem os criativos
Sempre imagem, nunca vídeo. Na mesma leva, texto igual: só a imagem muda.

| Leva | Artes | De onde veio (inferência nossa, pelas imagens) | Resultado |
|---|---|---|---|
| 1, 11/12 | AD1 a AD10, em feed e stories | Vitrines, mãos e anel em destaque | AD2: 7 vendas. AD8: 1. AD10: 1 |
| 2, 18/12 | CTV-21 a 30 (5 artes em 2 formatos) | 5 variações do AD8 (mão, fundo preto) | 0 vendas |
| 3, 22/12 | CTV-32 a 40 (5 artes, só stories) | CTV-32 repete o AD2 com a oferta nova; as outras são ideias novas | CTV-34: 2. CTV-36: 1 |

## Como ler os nomes
`[CBO]` verba na campanha · `[Teste]` a pergunta · `[Ads 01]` ordem da campanha · `[Estáticos]` imagem · `[WW]` mundo todo · `[Aberto]` sem interesses · `AD1` anúncio da 1ª leva · `CTV-21 + CTV-22` a mesma arte em feed (ímpar) e stories (par) · `STORYS` só stories · `Cópia` mesmo anúncio em outra região.

## Passo a passo para a próxima loja
1. Antes: compra de teste, anúncio com a mesma oferta do site, CPA máximo calculado.
2. Dia 1: 1 campanha CBO, 1 público aberto, 10 artes, mesmo texto e link. Verba perto de 1 CPA ideal por dia.
3. Dias 1 a 3: não mexer. Só excluir país com muito carrinho e nenhum checkout.
4. Dias 4 e 5: desligar a arte que gastou metade do CPA ideal sem carrinho, ou 1 CPA ideal sem checkout.
5. Dia 7: separar o que vendeu. Quem vendeu 2 vezes ou mais não sai por um dia ruim: olhar 4 e 7 dias somados.
6. Dia 8: 5 variações do formato que mais vendeu, não do que vendeu uma vez.
7. Depois: testar países em outra campanha, até 5 regiões, CPA ideal ÷ 3 para cada. Com pouca verba, 2 ou 3 regiões.
8. Achou arte + região: subir no máximo ao dobro e esperar 4 dias.
9. Anotar todo dia o que mudou, o gasto e o motivo.

**Onde faríamos diferente:** campanha própria para o vencedor. De 18 a 22/12, AD10 e AD3 ficaram com quase toda a verba e o AD2 recebeu R$19.

## O que ainda não sabemos
- A regra exata de corte dos mentores (dias, gasto ou falta de checkout).
- País vencedor: as 9 vendas da Ads 01 vieram de 9 países. R$10 por dia por região é pouco para concluir.
- Qual imagem é a CTV-34 (provável: manequim) e quais são a CTV-38 e a CTV-40.
