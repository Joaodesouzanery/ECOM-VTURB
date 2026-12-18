# Fase 2: cliente, reembolso, catálogo e risco (quando houver ~5+ pedidos por dia)

Antes disso o volume não paga a montagem. Cada cartão diz como será feito e como ajuda na etapa. Regras gerais em [README](README.md).

---
## N6 · "Cadê meu pedido?" (WISMO) e alerta de atraso
- **Etapas:** 12 · **Dono:** C · **Origem:** template p (triagem WISMO), t, V (regra "nunca inventar data").
- **Como será feito:** (1) gatilho: e-mail de suporte (Gmail) ou formulário "Onde está meu pedido?"; (2) extrai nº do pedido e e-mail; (3) busca no `Pedidos` (status, rastreio, dias desde o despacho); (4) Claude redige a resposta **só com fatos do livro**, no idioma do cliente; (5) salva como **rascunho** (no começo, o humano envia); (6) tarefa diária: pedidos com 4+ dias sem movimento geram rascunho proativo ao cliente; com 8+ dias, alerta ao canal e pedido de posição à Ella.
- **Como ajuda:** "onde está meu pedido" é o maior volume de suporte em dropshipping com prazo de 9–14 dias; resposta em até 24 h (promessa da loja) sem abrir o admin. Diminui reembolso e chargeback por desinformação.
- **Cuidados:** nunca prometer data que o livro não tem; rastreio exige dado do fornecedor.

## N7 · Reembolso com regra
- **Etapas:** 12 · **Dono:** C (aprovação: A/grupo) · **Origem:** templates p, d, i.
- **Como será feito:** recebe o pedido de reembolso (e-mail ou N11); aplica a aba `Regras` (valor máximo, cliente sem histórico, motivo): pequeno e simples → rascunho da resposta com a escada do `suporte-cliente` (reenvio, parcial, total); acima do limite, 2º pedido ou sinal de risco → mensagem no canal com botões **Aprovar / Negar**; registra a decisão em `Reembolsos`. O reembolso na Shopify continua manual no começo.
- **Como ajuda:** padroniza decisões, protege a meta de reembolso < 5% e chargeback < 2%, e deixa trilha para disputa.
- **Cuidados:** na UE o direito de arrependimento de 14 dias é do consumidor (não impor reembolso parcial); rever texto com `compliance-ue`.

## N11 · Formulário de reembolso/devolução com motivo
- **Etapas:** 12, 4 · **Dono:** C · **Origem:** templates d (formulário + triagem), i (classificação do motivo).
- **Como será feito:** página com formulário (nº do pedido, e-mail, motivo em lista, foto opcional); só aceita se o e-mail bater com o pedido no livro; Claude classifica o motivo (defeito, tamanho, atraso, mudou de ideia, outro) com nota de confiança; grava em `Reembolsos`; alimenta N7. Opcional: checar se a foto é gerada por IA **[verificar serviço e custo]**.
- **Como ajuda:** transforma devolução em dado: mostra se o problema é o produto (negociar com a Ella), o tamanho (melhorar a tabela), o prazo (texto/envio) ou a oferta. Relatório mensal de motivos para a revisão 80/20.
- **Cuidados:** minimizar dados pessoais; foto do cliente só para análise.

## N8 · Carrinho abandonado (e-mail)
- **Etapas:** 6, 12 · **Dono:** C (config) + B (texto) · **Origem:** templates f, i, o, v.
- **Como será feito:** **primeiro** o fluxo nativo do Klaviyo (curso BaseX: skill 122 e `Automação & Bots/20`) ou da Shopify **[verificar]**; o n8n só entra se faltar lógica. Sequência de 2 e-mails (≈1 h e 24 h) com itens do carrinho e link; idioma do cliente; sem escassez falsa; só para quem aceitou receber; grava toques em `Pedidos/Acompanhamento`.
- **Como ajuda:** recupera parte do abandono (checkout iniciado sem compra, ver funil do cap. 26) sem custo de anúncio.
- **Cuidados:** consentimento e opção de sair; SMS/WhatsApp só depois.

## N9 · Pedido de avaliação real
- **Etapas:** 5, 8, 12 · **Dono:** B · **Origem:** adaptação do template j (agregador de avaliações), t (pesquisa pós-entrega).
- **Como será feito:** quando o rastreio marca "entregue" (ou X dias após o despacho), envia e-mail pedindo avaliação (Shopify/Trustpilot) e foto "Worn by the pack" com termo de autorização; **sem pagar por avaliação positiva**; avaliação negativa gera alerta para C responder; registra.
- **Como ajuda:** cria prova social **real** (não copiada), requisito de confiança e de revisão manual da loja; abastece o Instagram com UGC autorizado.
- **Cuidados:** não filtrar só as positivas; regras de endosso/avaliação de EUA e UE **[verificar]**.

## N10 · Pacote de prova para chargeback
- **Etapas:** 12 · **Dono:** C · **Origem:** template p (defesa com prova de entrega).
- **Como será feito:** ao abrir a disputa (aviso do gateway ou manual), junta pedido, rastreio com datas, política aceita no checkout, conversa com o cliente e endereço; gera um PDF/rascunho e lembra o prazo da disputa; o humano envia.
- **Como ajuda:** protege a meta de chargeback < 2% e a conta do gateway.

## N12 · Registro fiscal por pedido
- **Etapas:** 5, 13 · **Dono:** A · **Origem:** ideia do template c (GST) sem a parte da Índia.
- **Como será feito:** a cada pedido pago, grava em `Fiscal`: país, valor sem imposto, imposto cobrado, moeda e câmbio, método de pagamento; mensal: relatório para o contador (OSS/imposto por país **[verificar com contador]**).
- **Como ajuda:** deixa o fechamento mensal e a conversa com o contador prontos.

## N14 · Catálogo mestre e "produto pronto"
- **Etapas:** 3, 4, 5 · **Dono:** C (apoio B) · **Origem:** template a (PIM + regra de pronto), g (importação em lote), e.
- **Como será feito:** a planilha da Ella vira a aba `Produtos` (fonte única). Regra de "pronto" (nome, descrição, preço, foto, peso, custo, tamanho): semanalmente, lista o que falta de cada produto no canal. Quando "pronto", exporta CSV (ou usa a API) para a Shopify **como rascunho**.
- **Como ajuda:** evita publicar produto incompleto e mantém o mapa SKU loja ↔ Ella ↔ DSers usado por N4.
- **Cuidados:** nada de catálogo copiado de terceiros.

## N15 · Checagem do pedido antes de pagar o fornecedor
- **Etapas:** 11, 12 · **Dono:** C (apoio A) · **Origem:** templates u, J, P (risco de pedido), adaptado: não é COD, é pedido pago.
- **Como será feito:** `orders/create` → sinais objetivos: endereço (campos faltando, formato por país, apartamento/CEP) com regras e Claude; país do IP × país de envio; e-mail descartável; cliente com disputa antes (pelo `Pedidos`); valor alto; pontua baixo/médio/alto. **Modo "só avisa"** por 2 semanas; depois marca a ordem com tag "revisar" e **não pagamos o fornecedor até conferir**; rascunho ao cliente pedindo confirmar endereço.
- **Como ajuda:** corta reenvio, devolução e chargeback na origem, e reduz "cadê meu pedido" causado por endereço errado.
- **Cuidados:** falso positivo gera atraso: janela curta (12–24 h); não discriminar por nome ou origem; sinais só objetivos; a Shopify já tem análise de fraude nativa **[verificar]**.

## N16 · Regra de preço riscado (UE: menor preço dos últimos 30 dias)
- **Etapas:** 3, 5, 6 · **Dono:** B (apoio A) · **Origem:** template N.
- **Como será feito:** só se passarmos a mostrar preço "de/por": guarda o histórico de preço por variante, calcula o menor preço dos 30 dias anteriores à promoção e avisa quando o "de" é maior (ou sugere corrigir).
- **Como ajuda:** evita risco legal em vendas para a UE. Hoje a HellCAT usa preço único (US$29,90): até lá, vale a **regra manual**: não riscar preço sem checar.
- **Cuidados:** conferir o texto oficial da regra e se vale para nós **[verificar]**; não é parecer jurídico.

## N17 · Textos de produto em lote (rascunho)
- **Etapas:** 2, 3, 5 · **Dono:** B · **Origem:** templates e (listagem por foto), q (tradução), h (checagem de claims).
- **Como será feito:** a partir da aba `Produtos` (foto, atributos, tamanho), o Claude gera título, descrição, bullets, alt text, SEO e traduções; um passo de **código** rejeita número ou afirmação que não está nos dados (claims); sai como rascunho com nota de confiança; revisão humana; publica via CSV/API. Reaproveita as skills BaseX 03 (editar produtos), 05 (traduzir), 06 (SEO) e 104 (varredura de idioma).
- **Como ajuda:** poupa horas nos 41 produtos e em cada idioma, com tom único.

## N19 · Checagem semanal de velocidade e imagens
- **Etapas:** 5, 11 · **Dono:** C · **Origem:** template T (auditoria de imagens).
- **Como será feito:** semanalmente consulta o PageSpeed (API pública, precisa de chave **[verificar]**) das páginas principais e lista imagens pesadas; avisa se piorar. Primeiro, fazer à mão (BaseX 15: converter para WebP).
- **Como ajuda:** página lenta derruba conversão e encarece o clique (diagnóstico do cap. 26).

## N20 · Tags de cliente (novo, recorrente, alto valor) e RFM
- **Etapas:** 6, 12 · **Dono:** A (apoio B) · **Origem:** templates d, T; BaseX Atendimento (RFM).
- **Como será feito:** a cada pedido, tag na Shopify (1º pedido, 2+ pedidos, ≥ valor X); mensalmente calcula RFM (recência, frequência, valor) para listas de recompra e públicos da Meta.
- **Como ajuda:** prepara recompra e remarketing com dado real.

## N21 · Upsell pós-compra (pack de 3 para 5)
- **Etapas:** 6, 11, 12 · **Dono:** B · **Origem:** template V.
- **Como será feito:** no e-mail de pós-compra (Klaviyo/Shopify) uma oferta do próximo pack; mede % de pedidos de 5 anéis (alavanca de margem da F0). Texto fixo primeiro; IA só depois.
- **Como ajuda:** sobe o ticket médio sem pagar mais anúncio.
- **Cuidados:** sem escassez falsa, sem inventar data; "grátis" sempre com preço efetivo.

## N22 · Teste de gerador de variações de anúncio
- **Etapas:** 1, 7 · **Dono:** B · **Origem:** templates W, K.
- **Como será feito:** experimento de 1 semana com um gerador (a partir do link do produto) contra os nossos criativos; compara taxa de acerto e CPA; decide manter ou descartar.
- **Cuidados:** produto fiel, sem enganar.
