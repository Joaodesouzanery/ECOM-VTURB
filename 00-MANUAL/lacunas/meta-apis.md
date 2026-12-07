# Lacuna: APIs da Meta (Ad Library e Marketing API)

Fontes lidas por curl em 2026-12-06. A documentação estava na versão v27.0. Onde a página não abriu ou o assunto não apareceu na página lida, está marcado **[não acessível]** ou **[não confirmado]**.

URLs base:
- A = https://developers.facebook.com/docs/graph-api/reference/ads_archive/
- B = https://developers.facebook.com/docs/graph-api/reference/archived-ad/
- C = https://developers.facebook.com/docs/marketing-api/insights/
- D = https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/ad-account/insights
- E = https://developers.facebook.com/docs/marketing-api/overview/authorization/
- F = https://developers.facebook.com/docs/marketing-api/overview/rate-limiting/
- G = https://developers.facebook.com/documentation/ads-commerce/marketing-api/insights/best-practices
- H = https://developers.facebook.com/docs/marketing-api/system-users/

## 1. Meta Ad Library API (`ads_archive`)

### O que cobre
- Retorna anúncios arquivados da Meta Ad Library, por busca de texto, imagens, áudio de vídeo e botão de call-to-action (A, 2026-12-06).
- A busca não é traduzida. Escreva os termos no idioma do anúncio (A).
- O parâmetro `ad_reached_countries` é obrigatório. Aceita `ALL` ou códigos ISO de país (A).
- Nota literal em A: "Ads that did not reach any location in the EU will only return if they are about social issues, elections or politics."
  - Isso se refere a anúncios que não alcançaram nenhum local da UE.
  - Para anúncios comerciais fora da UE, a página A só diz que o retorno fica restrito a temas sociais, eleições e política quando o anúncio não alcançou a UE. **[não confirmado]** Não li uma regra explícita sobre anúncios comerciais ativos no resto do mundo. Teste empiricamente.
- `ad_type` tem padrão `ALL`. Valores: `ALL`, `EMPLOYMENT_ADS`, `FINANCIAL_PRODUCTS_AND_SERVICES_ADS`, `HOUSING_ADS`, `POLITICAL_AND_ISSUE_ADS` (A).

### Parâmetros (A)
- `search_terms`
  - Máximo de 100 caracteres.
  - Um espaço em branco funciona como AND.
  - `search_type` aceita `KEYWORD_UNORDERED` (padrão) ou `KEYWORD_EXACT_PHRASE`.
  - Para várias frases, separe com vírgula.
- `ad_reached_countries`: array de códigos de país ou `ALL`.
- `ad_active_status`: `ACTIVE`, `ALL` ou `INACTIVE`. O padrão é `ACTIVE`.
- `search_page_ids`: até 10 IDs de Página, separados por vírgula.
- Outros: `ad_delivery_date_min` e `ad_delivery_date_max` (YYYY-mm-dd), `publisher_platforms`, `media_type`, `languages`, `unmask_removed_content`.
- Alguns parâmetros valem só para `POLITICAL_AND_ISSUE_ADS`: `bylines`, `delivery_by_region`, `estimated_audience_size_min` e `estimated_audience_size_max`.
- O fim dos resultados é quando `data` vem vazio (A).
- Erros listados em A: 613 (limite de taxa excedido), 100, 2500, 1009, 190 (token inválido).

### Campos retornados (nó ArchivedAd, B, 2026-12-06)
- Gerais:
  - `id`
  - `ad_creation_time`
  - `ad_creative_bodies`
  - `ad_creative_link_captions`
  - `ad_creative_link_descriptions`
  - `ad_creative_link_titles`
  - `ad_delivery_start_time`
  - `ad_delivery_stop_time`
  - `ad_snapshot_url`
  - `languages`
  - `page_id`
  - `page_name`
  - `publisher_platforms`
- `ad_snapshot_url` exibe o anúncio arquivado. Baixar o criativo de um anúncio individual é permitido apenas para análise e sob os termos de armazenamento de dados (B).
- `impressions` e `spend` são faixas (ranges), e só estão disponíveis para `POLITICAL_AND_ISSUE_ADS`.
  - `impressions`: <1000, 1K-5K, etc.
  - `spend`: <100, 100-499, etc.
  - Assim, para anúncios comerciais esses campos não vêm.
- Campos só para anúncios entregues na UE:
  - `eu_total_reach`
  - `beneficiary_payers`
- Campos só para anúncios entregues no Reino Unido e na UE:
  - `age_country_gender_reach_breakdown`
  - `target_ages`
  - `target_gender`
  - `target_locations`
- `total_reach_by_location` suporta UE, Brasil e Reino Unido.
- Campos só para anúncios políticos e de questões sociais:
  - `bylines`
  - `currency`
  - `estimated_audience_size`
  - `demographic_distribution`
  - `delivery_by_region`

### Limites, token, termos
- Limite de taxa: a página A só cita o erro 613. **[não confirmado]** O número de chamadas permitidas para a Ad Library não aparece nas páginas lidas.
- Página oficial https://www.facebook.com/ads/library/api/ (acesso em 2026-12-06): **[não acessível]**. Retornou 403 com desafio JavaScript pelo curl. Por isso não li:
  - verificação de identidade;
  - como obter o token;
  - termos de uso da Ad Library API.

## 2. Marketing API: insights da PRÓPRIA conta

### Endpoint e níveis (C, D, 2026-12-06)
- Para usar é preciso um app e a permissão `ads_read` (C).
- Edges de insights:
  - `/{ad-account-id}/insights`
  - `/{campaign-id}/insights`
  - `/{ad-set-id}/insights`
  - `/{ad-id}/insights`
- O parâmetro `level` aceita `ad`, `adset`, `campaign`, `account` (D).
- Por padrão, o GET retorna métricas básicas dos últimos 30 dias (C). O `date_preset` padrão é `last_30d` (D).
- Exemplo oficial: `GET https://graph.facebook.com/v27.0/<CAMPAIGN_ID>/insights` com `access_token`.
- Parâmetros de tempo:
  - `time_range` no formato `{'since':YYYY-MM-DD,'until':YYYY-MM-DD}`;
  - `time_increment` de 1 a 90 dias, ou `monthly` ou `all_days`.

### Campos (D)
- `spend`: gasto estimado. É um campo padrão.
- `impressions`: campo padrão.
- `clicks`
- `cpm`: custo médio por 1.000 impressões.
- `ctr`: percentual de visualizações que resultaram em clique (todos).
- `actions`: lista de ações atribuídas aos anúncios. É a lista `AdsActionStats`.
- `cost_per_action_type`: custo médio de uma ação relevante.
- Os nomes exatos dos tipos de ação (`add_to_cart`, `purchase` e variantes) **[não confirmado]**. Não os li nas páginas D e C. Confira numa resposta real. Os tipos de ação saem em `action_type` dentro de `actions`.
- `action_breakdowns` tem padrão `action_type`. É preciso incluir `actions` ao usá-lo (D).

### Limites (F, G)
- Os limites são por conta de anúncios, e cada chamada de leitura vale 1 ponto (F).
- App em nível Limited (desenvolvimento):
  - pontuação máxima de 60;
  - decaimento de 300 s;
  - bloqueio de 300 s.
- App em Full access:
  - pontuação máxima de 9000;
  - decaimento de 300 s;
  - bloqueio de 60 s.
- Erros relacionados: 17/2446079 e 613/1487742.
- Em insights, consultas grandes podem dar timeout (G).
  - Há limites de dados por chamada, com o erro 100 e subcódigo 1487534.
  - Use filtros e intervalos menores.
  - Há requisições assíncronas via POST.

### Permissões e acesso (E, 2026-12-06)
- Se o app gerencia apenas a sua própria conta de anúncios, acesso standard a `ads_read` e `ads_management` basta. Para contas de terceiros é preciso acesso avançado (E).
- Marketing API Access Tier:
  - Limited é o padrão e serve só para desenvolvimento.
  - Full access exige pelo menos 500 chamadas bem-sucedidas em 15 dias e taxa de erro abaixo de 15% nas últimas 500 chamadas.
- Usuários de sistema (E):
  - Limited: 1 usuário de sistema e 1 administrador de sistema.
  - Full: 10 usuários de sistema e 1 administrador de sistema.
- Verificação de empresa (Business Verification): exigida se o app acessar dados sensíveis (E).
- Token de sistema e long-lived: H (system-users) abriu e confirma que existe o guia "Install Apps and Generate Tokens". O passo a passo e a validade do token **[não confirmado]**. Não li a página do guia.

## 3. Como o usuário cria app e token com segurança

A criação do app e o fluxo de geração do token não foram lidos nos detalhes **[não acessível]**:
- A página de tokens https://developers.facebook.com/docs/graph-api/overview/access-tokens/ retornou 404.
- O guia de geração de token de usuário de sistema não foi lido.

Pontos verificados nas fontes:
1. Crie o app em https://developers.facebook.com/apps (C).
2. Para a própria conta, peça `ads_read`. Dar acesso à conta e gerar o token é feito no painel (E).

Boas práticas gerais de segurança. Não vêm da documentação da Meta, são orientação genérica:
- Gere o token no navegador, no painel da Meta. Nunca cole o token em chat, e-mail ou commit.
- Guarde em um `.env` local (`META_ACCESS_TOKEN=...`). Coloque `.env` no `.gitignore` antes de criar o arquivo.
- Os scripts devem ler o token da variável de ambiente.
- Se o token vazar, revogue-o no painel da Meta e gere outro.


## 3b. Guia passo a passo do token (07/12/2026)
Ver `ferramentas/minerador/LEIA-ME.md` (criar app, usuário do sistema, atribuir conta, gerar token `ads_read` com expiração de 60 dias, guardar em `.env`). Fonte lida: developers.facebook.com/docs/marketing-api/system-users/install-apps-and-generate-tokens/ (acessado 06/12/2026).
