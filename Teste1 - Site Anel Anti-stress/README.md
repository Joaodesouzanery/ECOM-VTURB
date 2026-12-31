# Teste1 - Site Anel Anti-stress (Twirl & Co)

Loja-teste de anéis giratórios (fidget/anti-stress), no molde Anxi Ring + estrutura Hellcat. Marca provisória: **Twirl & Co**.

## O que tem aqui

| Pasta/arquivo | O que é |
|---|---|
| `site/` | Site navegável (HTML + CSS + JS puro, sem build). É a versão mais atual do design. |
| `tema-shopify/` | Tema Dawn customizado para subir na Shopify. **Ainda não está sincronizado** com as últimas mudanças do `site/` (banner com vídeo, fonte Fraunces, Twirl Club rosé, degradês). |
| `produtos-shopify-twirl.csv` | 45 produtos no formato de importação da Shopify. Colares ainda a 32,90 (o certo é 34,90). |

## Como abrir o site

```bash
cd "Teste1 - Site Anel Anti-stress/site"
python3 -m http.server 8765
# abra http://localhost:8765
```

Arquivos principais:
- `site/app.js`: produtos, preços, páginas (rotas por `#`), carrinho e regra dos pacotes.
- `site/style.css`: estilos. Os blocos no fim (`/* v6 */` ... `/* v12 */`) sobrescrevem os de cima.
- `site/img/`: fotos geradas com IA (Higgsfield) e o vídeo do banner (`hero.mp4`).

## Decisões em vigor

- **Preços:** anel US$32,90; colar US$34,90. Buy 2 get 1 free = US$65,90 (3 anéis). Buy 3 get 2 free = US$95,90 (5 anéis). Num pacote misto, a peça mais barata sai grátis (função `price()` no `app.js`).
- **Paleta:** rosé #9C4A52, creme #FAF5F0, texto #1E1719, dourado #C9A25B, blush #F6E7E4.
- **Fontes:** Fraunces (títulos) + Inter (texto).
- Sem cantos arredondados. Anel sempre no anelar. Só público feminino. Sem caixa/embalagem.
- Selo "5,000+ reviews on Trustpilot" sem link, até ter a página real.
- Nada de promessa de saúde ("tratar ansiedade"); usar "calm", "fidget", "anti-stress".

## Pendências

- Sincronizar `tema-shopify/` com o `site/`.
- Colares a 34,90 no CSV.
- Nome final da marca, domínio e loja Shopify.
