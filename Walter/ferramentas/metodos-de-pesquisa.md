# Métodos de pesquisa que funcionam

Testados entre 10 e 15/12/2026. Use antes de perguntar aos mentores.

## Meta Ad Library (concorrentes e ofertas)
- A interface web da Biblioteca de Anúncios funciona **sem login** no navegador.
- Buscar o nome da marca **entre aspas** ("frase exata"). Sem aspas aparecem marcas grandes.
- Filtrar por país (`country=XX` na URL) e ler o "~N resultados" para contar anúncios por país.
- "Ativo desde" do anúncio mais antigo: quanto mais velho, mais provável que dê lucro.
- Detalhes do anúncio > "Transparência por localização": alcance na UE por país, idade e gênero.
- `view_all_page_id` não funcionou sem login.
- Filtro de oferta (critérios do Aure): ofertas agressivas multilíngues (buy 2 get 3/5, buy 3 get 3), 50-100 anúncios ativos (aceita um pouco mais), sem marcas grandes e sem produto fora do escopo (suplemento, creme, líquido).
- Para dados em massa existe o script `ferramentas/minerador/` do repositório (`meta_adlib.py`), que precisa de token da Meta no `.env` (nunca commitar o token).

## Lojas Shopify de concorrentes
- `https://<loja>/products.json` mostra catálogo, preços e data do primeiro produto (idade da loja).
- Teste de carrinho via `/cart/add.js` mostra se a oferta "leve mais" é aplicada sozinha.

## Frete (YunExpress)
- Tabela pública no Selofy: `selofy.com/zh/tools/shipping/products/yunexpress/BKPHR` (padrão rastreado) e `THPHR` (econômica).
- A API `/api/products/<CODE>/rates?all=true&providerSlug=yunexpress` devolve todos os países (abrir no navegador e rodar `fetch`).
- Preço = kg × tarifa + taxa fixa por pacote.

## Seguidores de criadores
- `hypeauditor.com/pt/instagram/<handle>/` e `/tiktok/<handle>/`; `socialblade.com/youtube/handle/<handle>` e `/tiktok/user/<handle>` (só perfis indexados).

## Skills do repositório que ajudam
`operacao-consulta` (comece por ela), `analista-metricas-meta`, `extrair-anuncios-concorrente`, `analisa-loja-oferta`, `ofertas`, `cotacao-fornecedor`, `criativos-ia`, `compliance-ue`, `suporte-cliente`, `registro-de-erros`, `grisi-conhecimento`.
