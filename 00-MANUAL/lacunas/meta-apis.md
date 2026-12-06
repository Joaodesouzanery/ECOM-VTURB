# Lacuna: APIs da Meta (Ad Library e Marketing API)

Status (acesso em 2026-12-06): **[não acessível]**. Todas as tentativas de leitura falharam com `getaddrinfo ENOTFOUND` para `developers.facebook.com` e `www.facebook.com`. Esses hosts não estão liberados na rede da sessão. Nenhum fato abaixo foi verificado e nada foi inventado. Para completar, libere esses dois hosts e repita a pesquisa.

## URLs que deveriam ser lidas (todas [não acessível] em 2026-12-06)

1. Meta Ad Library API (`ads_archive`)
   - https://developers.facebook.com/docs/graph-api/reference/ads_archive/ [não acessível]
   - https://www.facebook.com/ads/library/api/ [não acessível]
   - Itens a confirmar:
     - Cobertura: UE/UK/todos os países.
     - Campos: `ad_creative_bodies`, `ad_delivery_start_time`, `publisher_platforms`.
     - Para que servem `impressions` e `spend`.
     - Parâmetros: `search_terms`, `ad_reached_countries`, `ad_active_status`, `search_page_ids`.
     - Limites de taxa.
     - Verificação de identidade e criação do app.
     - Termos de uso.
     - O que NÃO é retornado.

2. Marketing API, insights da própria conta
   - https://developers.facebook.com/docs/marketing-api/insights/ [não acessível]
   - https://developers.facebook.com/docs/marketing-api/overview/authorization/ [não acessível]
   - https://developers.facebook.com/docs/marketing-api/overview/rate-limiting/ [não acessível]
   - Itens a confirmar:
     - Endpoint `/{act_id}/insights`.
     - Campos: `spend`, `impressions`, `clicks`, `cpm`, `ctr`, `actions`, `cost_per_action_type`.
     - `level` (campaign/adset/ad).
     - Permissão `ads_read`.
     - Token de usuário de sistema e token de longa duração.
     - Limites de uso.

3. Criar app e token
   - https://developers.facebook.com/docs/development/create-an-app/ [não acessível, não tentado]
   - https://developers.facebook.com/docs/facebook-login/guides/access-tokens/ [não acessível, não tentado]

## Passo a passo seguro de token (boas práticas gerais, SEM fonte da Meta verificada)

Esta seção não vem da documentação. Trate como orientação genérica de segurança, a confirmar nas URLs acima.

1. Crie o app e gere o token no navegador, no painel da Meta. Não cole o token em chat, e-mail ou commit.
2. Guarde o token só em um arquivo `.env` local, por exemplo `META_ACCESS_TOKEN=...`.
3. Adicione `.env` ao `.gitignore` antes de criar o arquivo.
4. Os scripts devem ler o token da variável de ambiente.
5. Se o token vazar, revogue-o no painel da Meta e gere outro.

Os passos de criação do app, a verificação de identidade e a escolha do tipo de token dependem da documentação oficial e ficam [não acessível] até a liberação dos hosts.
