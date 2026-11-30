# 1. Visão geral do modelo

Fontes: [[Doc Introdução]], [[Doc Conceitos necessarios]], [[Doc Escolha de Paises]], [[Bloco 06 - Precificacao - Slides]], [[Doc Oferta e Precificação]], [[Bid Cap Sem Mistério (Copy)]], `fontes/fatos-documentos-do-curso.md`.

## O que é
Uma operação de e-commerce **sem estoque, sem ponto de venda e sem equipe no começo**. O cliente só tem contato com o **anúncio** e com o **site**; o produto sai do fornecedor direto para ele. O investimento é em **conhecimento e estratégia** (nicho, persona, marca, oferta, criativos), não em capital imobilizado.

```mermaid
flowchart LR
    A[Anúncio<br/>Meta / Google] --> B[Site Shopify<br/>marca + oferta]
    B --> C[Pagamento<br/>Shopify Payments / Stripe]
    C --> D[Você recebe<br/>em ~5–7 dias]
    C --> E[Você paga o fornecedor<br/>na hora do pedido]
    E --> F[Fornecedor despacha<br/>rastreio volta p/ loja]
    F --> G[Cliente recebe]
    G --> H[Suporte por e-mail<br/>reembolso, reenvio]
```

Exemplo numérico do curso (Doc Introdução): venda de 100 €, produto −25 €, anúncio −15 €… o lucro é o que sobra depois de produto, taxas e anúncio.

## Por que funciona, segundo o curso
- **Venda é custo de oportunidade:** o europeu decide entre jantar, roupa, viagem ou poupar; "o jogo não é caro × barato, é vale a pena × não vale".
- **Somos sociais antes de individuais (Durkheim):** o que é "caro/bonito/necessário" depende do grupo de referência.
- **Dialética socrática:** o criativo e a página conduzem o cliente a concluir sozinho ("faz sentido eu comprar isso"), respondendo às quatro perguntas internas: combina comigo? é confiável? vale esse preço? é melhor que o que eu já tenho?
- **Commodities** (vestuário, acessórios, decoração, utilidades) com **experiência premium**; foco nos ~16% abertos a marcas novas.
- **Gap de preço:** parecer do mesmo nível das grandes marcas cobrando menos; "mais barato é diferente de pior". Na Europa a diferença precisa compensar (10–20 €) para o cliente trocar a marca que já conhece.

## Países
- Começar em **inglês** com uma **rede de países** (UK e EUA no topo; França, Alemanha, Espanha depois), validação ampla, sem segmentar demais no início.
- Tickets ideais citados: França 39–69 €, Reino Unido £19–49, Espanha 39–59 €, Alemanha (ticket alto, lógico/técnico). Tom de copy por país: FR curto e direto, DE objetivo e técnico, UK direto e solto, ES emocional.

## A equação do preço (a regra mais importante)
```
Ticket = 100%
  Anúncio (CPA alvo)          30%
  Taxas (gateway + câmbio)    10%
  Custo do produto com frete  30–35%
  Margem líquida              25–30%
Preço de venda = Custo com frete ÷ (1 − 0,30 − 0,10 − margem)   ⇒ custo × 2,86 (margem 25%) a × 3,33 (margem 30%)
```
- **Margem Europa = 25–30%** (Brasil era 20%; o volume na Europa é menor, então cada venda precisa pagar mais). Piso 20%; abaixo disso, reprovado.
- Se o **custo passa de 40% do ticket**, não fecha: ordem de correção = renegociar fornecedor → montar **bundle** → só então subir o preço (Bloco 06).
- Caso real: kit de cuecas (custo 25,29 €): a 59 € reprova (custo = 43%); a **79,90 €** com bundle fecha (32%).
- **CPA ideal = 30% do ticket.** **CPA máximo (empate)** = preço − produto − frete − taxas. Exemplo do Bid Cap: relógio de 79 € − 20 − 8 − 5 = **46 €** (câmbio de referência 1 € = R$ 6,20).
- **Caixa de teste = CPA × 12 + custos fixos do mês** (4 dias de teste): ticket 40 € → 144 €; 60 € → 216 €; 90 € → 324 €.

## Fluxo de ponta a ponta (resumo; detalhe em [03](03-fases-e-tarefas.md))
```mermaid
flowchart TD
    N[1. Nicho e países] --> M[2. Minerar concorrentes + raio-X]
    M --> B[3. Marca e identidade]
    B --> P[4. Preço e oferta]
    P --> F[5. Fornecedor: 4 contas e cotação]
    F --> L[6. Loja Shopify + tema + apps + políticas]
    L --> C[7. Criativos, copy, edição de vídeo]
    L --> I[8. Instagram: 24 posts]
    C --> T[9. BM + pixel + aquecimento 10 dias]
    I --> T
    T --> X[10. Testes: campanhas gaveta]
    X --> O[11. Otimização do funil CRO]
    O --> S[12. Escala: vertical + horizontal]
    S --> U[13. Suporte, 1ª venda, rotina]
```

## O que muda entre Brasil e Europa
Parte do conhecimento do vault é do Brasil (reais, Correios, margem 20%). O próprio sistema avisa: "o que atravessa para a Europa são as **proporções**, não os números". Veja as contradições em [06](06-riscos-e-contradicoes.md).
