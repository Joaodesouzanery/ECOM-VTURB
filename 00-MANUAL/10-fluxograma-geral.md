# 10. Fluxograma geral da operação (mapa mestre)

Um diagrama único, do primeiro dia à escala, com as **decisões go/no-go** e o arquivo do manual onde cada etapa está detalhada. Leia junto com [03-fases-e-tarefas](03-fases-e-tarefas.md) e [04-custos-e-prazos](04-custos-e-prazos.md).

```mermaid
flowchart TD
    subgraph PESQ[1. Pesquisa e decisão — doc 07]
        P1[Ideias: 4 fontes + Disparo/Acervo] --> P2[Filtros: estabelecido · gap · commodity]
        P2 --> P3{Teste dos 30 s<br/>e gap OK?}
        P3 -- Não --> P1
        P3 -- Sim --> P4[Viabilidade: 10+ operações + Moscow]
        P4 --> P5{Cabe no caixa<br/>e no alcance?}
        P5 -- Não --> P1
        P5 -- Sim --> P6[Micronicho + persona + países em inglês]
    end

    subgraph OFERTA[2. Oferta e preço — docs 01, 07]
        O1[Seleção de ~6 produtos com papéis] --> O2[Cotar 3+ fornecedores]
        O2 --> O3{Margem ≥25% e<br/>custo ≤40% do ticket?}
        O3 -- Não --> O4[Renegociar → bundle → subir preço]
        O4 --> O3
        O3 -- Sim --> O5[Fechar 5 números: preço · margem ·<br/>CPA ideal · CPA máx · caixa de teste]
    end

    subgraph OP[3. Operação e loja — docs 02, 08]
        L1[Marca: nome · paleta · tom] --> L2[Shopify + tema + apps + políticas]
        L2 --> L3[Fornecedor ligado pelo app<br/>4 contas · fornecedor padrão]
        L3 --> L4[Worldwide setup --dry-run<br/>QA de compra por país]
        L4 --> L5{Compra de teste OK?<br/>tabela de medidas · 14 dias UE}
        L5 -- Não --> L2
    end

    subgraph MKT[4. Marketing — doc 09]
        M1[Raio-X + minerar criativos] --> M2[Matriz ângulo × formato]
        M2 --> M3[Produção: celular · IA · voz · edição]
        M3 --> M4[Instagram: 24 posts + destaques]
        M4 --> M5[BM · pixel app+tema · aquecimento 10 dias ≈ R$150]
    end

    subgraph MERC[5. Mercado — mapas Meta Ads]
        T1[Gaveta: imagens CBO R$100/4d · vídeos ABO R$20] --> T2{Vendeu ≥3 com margem?}
        T2 -- Não --> T3[Mata · nova estrutura de criativos · CRO]
        T3 --> T1
        T2 -- Sim --> T4{Funil 100%?<br/>conv 1–2% · ATC 10–20%}
        T4 -- Não --> T3
        T4 -- Sim --> T5{CPA < CPA máx?}
        T5 -- Não --> T3
        T5 -- Sim --> T6[Escala: +20% 3×/sem · duplicar · bid/cost cap]
        T6 --> T7[Lateralizar: países EN→FR/ES/DE · lojas · ofertas]
    end

    subgraph POS[6. Pós-venda — doc 08]
        S1[1ª venda: validar fraude → pagar → rastrear] --> S2[Suporte por e-mail · 9 templates]
        S2 --> S3[Metas: chargeback <2% · reembolso <5%]
        S3 --> S4[Rotina diária + revisão semanal]
    end

    P6 --> O1
    O5 --> L1
    L5 -- Sim --> M1
    M5 --> T1
    T2 -- Sim --> S1
    T7 -.novos produtos.-> P1
    S4 -.aprendizado.-> M1
```

## Linha do tempo e custo (resumo)
| Semana | Foco | Custo aproximado (R$) | Doc |
|---|---|---|---|
| 1 | Nicho, países, mineração, instalar sistema | Claude Pro ≈100 | 07 |
| 2 | Marca, preço, oferta, 6 produtos | — | 07, 01 |
| 3 | Fornecedor, loja, tema, apps, políticas | Shopify ≈160–215/mês, domínio ≈5–7/mês | 08 |
| 3–4 | Criativos, Instagram, BM, pixel | IA opcional ≈250/mês | 09 |
| 4–5 | Aquecimento 10 dias | ≈150 | 09 |
| 5–6 | Gavetas de teste | ≈650–1.350 (caixa CPA×12) | 09 |
| 6–8 | CRO e 1ª escala | +20%/semana | mapas |
Totais por cenário: **enxuto ≈ R$ 2.000–3.000**, **recomendado ≈ R$ 5.400–6.800**, **agressivo ≈ R$ 13.500–22.500** ([04](04-custos-e-prazos.md)).

## Portões de decisão (resumo)
1. **Produto:** estabelecido? gap? passou no teste dos 30 s? Moscow cabe no seu alcance?
2. **Preço:** margem ≥25%; custo ≤40% do ticket; CPA ideal 30% do ticket.
3. **Loja:** compra de teste sem erro em cada país; promessas do tema conferidas; 14 dias de arrependimento (UE).
4. **Conta:** aquecida 10 dias; CPM <250; pixel conferido (app + tema).
5. **Teste:** ≥3 vendas com margem para subir; matar criativo com CPC >R$5.
6. **Escala:** funil 100% (conversão 1–2%, ATC 10–20%); CPA < CPA máximo; margem ≥25%.
7. **Pós-venda:** chargeback <2%, reembolso <5%.

## Onde cada coisa está
| Tema | Documento |
|---|---|
| Visão do modelo e equação do preço | [01](01-visao-geral.md) |
| Repositório, sistema BaseX, Obsidian | [02](02-repositorio-e-obsidian.md) |
| Fases e tarefas | [03](03-fases-e-tarefas.md) |
| Custos e prazos | [04](04-custos-e-prazos.md) |
| Fórmulas e metas | [05](05-formulas-e-metricas.md) |
| Riscos e contradições | [06](06-riscos-e-contradicoes.md) |
| Produtos e nicho | [07](07-produtos.md) |
| Fornecedores, logística, suporte | [08](08-fornecedores-e-operacao.md) |
| Criativos, copy, vídeo, influenciadores, Instagram | [09](09-criativos-copy-e-video.md) |
| Mapas de Meta Ads (44 prints) | [../02-BASEX/mapas-mentais-meta-ads/analise.md](../02-BASEX/mapas-mentais-meta-ads/analise.md) |
| ECOM e cobertura | [../03-ECOM/cobertura.md](../03-ECOM/cobertura.md) |
