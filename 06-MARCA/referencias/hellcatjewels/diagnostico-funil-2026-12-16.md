# Diagnóstico do funil HellCat (16/12/2026)

**Situação:** 493 sessões e 1 pedido em 30 dias (0,2%); o funil de 11/12 mostrou carrinho 9,5% e checkout 3,2%. Para pagar o anúncio a CPC US$0,20 seria preciso ~2,2% das sessões comprando. Árvore de causas: [[../../../00-MANUAL/26-quando-as-vendas-param]].

## Checklist (fazer nesta ordem; cada item resolve uma etapa do funil)
| # | Verificar | Como | O que mandar para mim |
|---|---|---|---|
| 1 | **O "grátis" aplica no carrinho?** | adicionar 3 anéis e ver se 2 saem de graça e o total fica US$29,90; repetir com 5 anéis | print do carrinho e do checkout |
| 2 | **Compra de teste por país** | EUA, Portugal/UE e Brasil (endereço real ou de amigo; cartão real e depois reembolso) | onde travou, mensagens de erro |
| 3 | **Pagamento** | Shopify Payments está pendente: qual gateway está ativo? PayPal, Apple Pay, Google Pay e cartão aparecem em cada país? | print de Configurações › Pagamentos |
| 4 | **Funil por país e dispositivo** | Shopify › Análises › Relatórios › "Sessões por país" e "funil de conversão" (30 dias) | os dois relatórios em CSV ou print |
| 5 | **Idioma e moeda certos** | site padrão em inglês/USD; quem vem de anúncio em português cai em /pt? Preço em moeda local? | link do anúncio + print da página aberta no celular |
| 6 | **Velocidade no celular** | PageSpeed Insights da home e de 1 produto | nota e principais avisos |
| 7 | **Meta: cliques × sessões** | cliques no link do Gerenciador × sessões da Shopify no mesmo período; diferença >30% = perda no carregamento | print do Gerenciador (gasto, CPM, CTR, cliques, país, posicionamento) |
| 8 | **Pixel/CAPI** | app Facebook & Instagram na Shopify ligado; no Gerenciador de Eventos, AddToCart, InitiateCheckout e Purchase chegando | print do Gerenciador de Eventos |
| 9 | **O pedido de US$75,31** | o que foi comprado, de qual país, por qual anúncio (UTM) | print do pedido (sem dados do cliente) |
| 10 | **Página de produto** | foto real? preço final visível? guia de tamanho/ajustável? avaliações? | print de 1 produto no celular |

## Leitura provável (hipóteses a confirmar)
- Se o carrinho não mostra os grátis ou o total surpreende → é a causa principal (carrinho → checkout cai).
- Se o tráfego é de países onde o gateway não aceita o meio local → checkout sem compra.
- Se o anúncio fala português e a loja abre em inglês/USD → visita sem carrinho.
Só depois disso mexer em criativo e orçamento. Erros encontrados vão para [[../../../00-MANUAL/registro-de-erros]].
