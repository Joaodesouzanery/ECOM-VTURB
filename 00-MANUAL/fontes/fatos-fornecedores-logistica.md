---
tags: [fonte, analise]
---
# Relatório: Fornecedores, cotação, logística, pedidos, pós-venda e operação de loja (BaseX)

Todos os caminhos abaixo partem de `/home/user/VTURB/02-BASEX/`. Abreviações usadas:
- **SBX** = `sistema/SistemaBaseX/`
- **OD** = `SBX/02. Conhecimento/Operação Dropshipping/`
- **T** = `texto/`
- **Sk** = `SBX/03. Skills/`

Os trechos citados entre aspas vêm dos arquivos. Quando algo não está nos arquivos, está marcado como lacuna. As contradições estão marcadas com "CONTRADIÇÃO" e reunidas na seção 10.

---

## 1. Tipos de fornecedor e quando usar cada um

Fonte principal: `OD/Fornecimento/` (4 arquivos), `OD/dropshipping.md` e `T/Aula Fornecedor - Slides.md`.

**Premissa do módulo** (`OD/Fornecimento/Fornecimento.md`): lucra mais quem compra mais barato, e o mercado chinês "continua sendo a opção mais vantajosa, mesmo com as eventuais taxações". O módulo promete três tópicos: os tipos de fornecedor, as opções de fornecimento e "como e quando trocar de fornecedor". O terceiro tópico é só prometido; não há conteúdo sobre ele no arquivo (ver seção 10).

**a) Plataformas de agenciamento** (`OD/Fornecimento/Plataformas de agenciamento.md`)
- **Quando usar:** é a "escolha mais segura" para quem está começando. Também serve para avançados "até que você encontre um fornecedor privado" melhor.
- **Exemplos citados no arquivo:** Fforder, Sihi, Wio, Sanyu e DV Shipping.
- **Prós:**
  - suporte proativo e contato direto com representantes;
  - a maioria cobre ICMS e imposto de importação;
  - assumem o prejuízo de extravio e de produto barrado na alfândega;
  - condições de preço e prazo padronizadas e previsíveis;
  - preços negociáveis conforme o volume.
- **Critérios para escolher a plataforma:** menor preço inicial, tempo de entrega para o seu mercado e garantias (suporte ativo e solução rápida para problema logístico).

**b) Agentes privados** (`OD/Fornecimento/Agentes privados.md`)
- **O que são:** intermediários que negociam com várias fábricas, consolidam pedidos e fazem inspeção de qualidade.
- **Quando usar:**
  - a operação já está em escala, com volume alto e poucos SKUs;
  - a qualidade pesa mais que o menor preço;
  - existe alguém na equipe para gerenciar o agente: processar pedidos, cobrar e conferir rastreio, conferir remessas.
- **Prós:** controle de qualidade, embalagem personalizada, negociação direta com a fábrica e flexibilidade.
- **Contras:** comunicação mais complexa e "preço nem sempre mais baixo" que o das plataformas.

**c) AliExpress** (`OD/Fornecimento/Aliexpress.md`)
- **Veredito:** "em sua maioria, não". Já foi bom, mas hoje o ICMS e a taxa de importação "muitas vezes dobram ou até triplicam" o custo. Produtos abaixo de R$99 também sofrem taxação. O frete subiu, e o preço final fica acima do de agentes e plataformas.
- **Uso residual:** o AliExpress aparece como catálogo de referência. Isso conflita com a skill 117 (ver seção 10).

**d) Catálogo versus fornecedor** (`T/Aula Fornecedor - Slides.md`, slide 2)
- **Catálogo** é a vitrine: AliExpress ou a loja concorrente, com foto, vídeo, variante e preço de referência.
- **Fornecedor** é a entrega: compra, embala e despacha, com preço fechado e prazo combinado.
- A regra é: "O catálogo monta a loja. O fornecedor manda a caixa."

**e) Os quatro fornecedores do curso** (`T/Aula Fornecedor - Slides.md`, slides 3-4)

| Fornecedor | App na Shopify |
|---|---|
| SIHI | SIHI Dropshipping Fulfillment |
| FFOrder | FFOrder Dropshipping |
| Flowborder | FlowBorder |
| Wiio | Wiio Dropshipping Fulfillment |

A orientação é abrir conta nos quatro: o mesmo produto sai com preço e frete diferentes, e "quem cotar mais barato para o país do pedido fica com ele".

**f) Exclusividade de sourcing** (`SBX/02. Conhecimento/Produtos & Oferta/03. Produto Commodity vs Nao-Commodity.md`, alavanca 5)
- "Private label, agente próprio, MOQ de 300 unidades com molde alterado" é a alavanca mais cara e a mais difícil de copiar.
- É só uma menção. Não há passo a passo de private label nem de MOQ em nenhum outro arquivo.

---

## 2. Abrir conta, conectar o app e cotar

### 2.1 Conectar o app (`T/Aula Fornecedor - Slides.md`, slide 4; `SBX/05. Guias/Apps da Loja - Pacote Base.md`, seção 0)
1. Na Shopify, vá em Apps e busque o fornecedor pelo nome do app.
2. Instale e libere o acesso. O app passa a ler os pedidos da loja.
3. Crie a conta no painel que abre.
4. Confira se a loja aparece conectada no painel do fornecedor.

Com mais de um fornecedor, o passo é o mesmo em cada um. Depois disso, "cada pedido avisa o fornecedor" e os dados sincronizam sozinhos.

A skill 04 (`Sk/04. Configurar a Loja para Vender no Mundo.md`) também instala os apps:
- Lista três fornecedores como "essenciais": SIHI (`sihi-dropshipping-fulfillment`), FFOrder (`fforder-dropshipping`) e FlowBorder (`hsdsfulfill`).
- Diz que ficam juntos "para comparar a cotação a cada pedido".
- O `instalar-app.mjs` faz o clique de instalar e de permissões, mas a cobrança é sempre aprovada por você.

### 2.2 Primeira mensagem de cotação (`T/Aula Fornecedor - Slides.md`, slides 7-8)
**O que pedir:**
- preço de 1, 2 e 3 unidades no mesmo pedido;
- frete e prazo para cada país que a loja atende;
- quantos dias leva para separar e despachar;
- envio sem nota e sem a marca do fornecedor na caixa;
- o melhor preço, informando o volume esperado.

Mande junto o link da loja, "a primeira coisa que o agente pede".

**Mensagem modelo completa, a enviar às 22h de Brasília:**
> "Oi, tudo bem? Aqui é o [seu nome]. Tenho uma operação de lojas que vende para a Europa e os Estados Unidos, com pedido todo dia, e estou procurando um fornecedor fixo. Quero cotar este produto: [link do produto]. Minha loja: [link da loja]. Pode me passar o preço de 1, 2 e 3 unidades no mesmo pedido, o frete e o prazo para [Reino Unido, Alemanha, França, Itália, Espanha e Estados Unidos], quantos dias leva para despachar e se envia sem nota e sem a marca de vocês na caixa? Me manda o melhor preço que você consegue. Se fechar, o volume sobe rápido."

**Cobranças (slide 9). Nunca colar a mesma mensagem de novo:**
- **Noite seguinte, 22h:** "Oi, [nome]! Conseguiu ver a cotação do [produto]? Estou fechando o fornecedor desta semana e queria fechar com você."
- **Dois dias depois, 22h:** "Oi, [nome]! Estou comparando com outros fornecedores e prefiro trabalhar com você. Se ficar mais fácil, me manda primeiro só o preço de 1 unidade com frete para [país principal]."

**Fuso (slide 10):** 9h na China equivale a 22h em Brasília. A China está 11 horas à frente, e o expediente de lá (9h–18h) cai entre 22h e 7h daqui.

### 2.3 Cotação formal (`Sk/117. Cotacao com Fornecedor.md`, a skill mais detalhada)
- **Pré-requisitos:** produto já escolhido (a skill cota, não escolhe), conta no AliExpress, Alibaba ou CJ Dropshipping, e as quantidades do primeiro pedido e do terceiro mês. Também precisa do país de destino, porque prazo e frete mudam por país. Conte de 2 a 5 dias de espera.
- **Faixas padrão:** 1, 10, 50 e 100 unidades.
- **Dispare para pelo menos 3 fornecedores.** Um só é "orçamento, não cotação"; com três abertos, dois costumam responder.
- **Mensagem em inglês, numerada, com as 8 perguntas** (chat AliExpress e CJ; no Alibaba vai no campo de descrição do RFQ, com produto, quantidade-alvo, país e prazo de resposta):
  1. Preço unitário para a quantidade do primeiro pedido e para 1, 10, 50 e 100 unidades.
  2. O preço inclui frete até o país ou é só produto?
  3. Prazo de produção, prazo de entrega e transportadora.
  4. Envia sem a marca da fábrica no produto, na caixa e na nota?
  5. Faz envio unitário direto ao cliente? A que preço?
  6. Se chegar quebrado ou errado: troca ou reembolso, o que precisa de você e quantos dias para reclamar?
  7. Tem estoque agora e qual o pedido mínimo?
  8. O preço é **DDP** (impostos de importação e IVA pagos) ou **DDU**? Se DDU, o que se paga na chegada?
- **Tabela comparativa:** uma coluna por fornecedor. Cada célula é "respondido", "não respondido" ou "evasivo", e a skill nunca preenche lacuna com estimativa. Linhas: canal, preços por faixa, frete incluso, prazo de produção, prazo de entrega, transportadora, sem marca, envio direto, política de quebra, DDP/DDU, MOQ e tempo de resposta.
- **Fechamento do custo, sempre em dólar** (quem converte para euro é a skill 57):
  - Soma produto e frete.
  - "Frete grátis" quase sempre significa rota lenta.
  - Sem resposta sobre frete, o custo fica em aberto.
  - O custo é o da faixa que você realmente vai comprar.
  - Sem quantidade definida, fecha na faixa de 10 unidades e marca como provisório.
  - DDU deixa imposto e IVA fora do número. Só DDP fecha o custo cheio.
  - Formato: "Custo fechado: US$ 7,90 por unidade, frete incluso, faixa de 10 unidades, cotado em 03/09/2026."
  - O arquivo é salvo em `06. Saídas/Cotação/{produto}-{data}.md`, com as respostas cruas guardadas como prova.
- **Erros que a skill lista:**
  - preço sem frete entrando na conta;
  - fechar na faixa errada;
  - resposta evasiva tratada como sim (se não há número nem transportadora, a resposta é evasiva);
  - "sem marca" válido só para a caixa, com o logo gravado no produto (exija foto da unidade real);
  - misturar envio direto com caixa fechada;
  - comparar cotações de coisas diferentes (porta a porta versus até o porto);
  - converter para euro na cotação;
  - tabela de uma coluna só.

### 2.4 Cotação na prática pós-venda (`T/Playbook Protocolo Primeira Venda · BaseX.md`)
- Chame "a nossa plataforma de fornecimento no WhatsApp" e peça cotação aos agentes: FForder, Sihi, Wiio e Flowborder.
- Compare por preço unitário, desconto por quantidade, qualidade e atendimento.
- Escolha o "melhor conjunto", "não só o mais barato".
- Peça ao agente escolhido para "colocar o produto na plataforma", e só então pague.

---

## 3. Comparar, escolher, negociar e trocar de fornecedor

- **Critérios de escolha:**
  - Plataformas: preço inicial, prazo para o mercado e garantias (`Plataformas de agenciamento.md`).
  - Protocolo da primeira venda: preço, desconto por quantidade, qualidade e atendimento (`Protocolo Primeira Venda`).
  - Aula Fornecedor: quem cotar mais barato para o país do pedido (`Aula Fornecedor`, slide 3).
- **Fornecedor padrão:** "O que ganhou a cotação vira o seu fornecedor padrão daquele produto"; os próximos pedidos não cotam do zero (`Protocolo Primeira Venda`).
- **Negociação:**
  - O preço é negociável e melhora com volume (`Plataformas de agenciamento.md`).
  - Informe o volume esperado na primeira mensagem (slide 7).
  - Combine reenvio grátis para defeito **no início da relação**. Se o fornecedor não aceita, "é sinal de que você deveria trocar de fornecedor antes de escalar" (`T/Playbook de Suporte — BaseX.md`, seção 12).
- **Relação com o fornecedor** (`Playbook de Suporte`, seção 12), 7 regras:
  1. Processe pedidos todo dia.
  2. Cobre todo dia no WhatsApp ou WeChat.
  3. Peça o código de rastreio antecipado.
  4. Cobre pedido atrasado pelo número, até resolver.
  5. Documente tudo (prints, datas de promessa e descumprimento). Isso dá "munição para migrar de fornecedor com evidência".
  6. Combine reenvio automático para defeitos.
  7. Trate o fornecedor como funcionário.
  - Segundo o playbook, o fornecedor às vezes leva 3 dias para começar a processar um pedido pago.
- **Trocar de fornecedor:**
  - Não há procedimento próprio de migração. As únicas pistas são:
    - o reenvio-grátis recusado (acima);
    - o upgrade para agente privado "quando em escala e com equipe";
    - a saída 1 da precificação: "Renegociar o fornecedor" quando o custo passa de 40% do ticket (`T/Bloco 06 - Precificacao - Slides.md`).
  - Ver lacuna na seção 10.

---

## 4. Fluxo de pedido, pagamento ao fornecedor, rastreio e caixa

**Fluxo automático** (`Aula Fornecedor`, slide 6):
1. O cliente compra na loja.
2. O pedido aparece no painel do fornecedor.
3. Você paga o pedido no painel.
4. O fornecedor despacha.
5. O rastreio volta para a Shopify.

Atenção: "pedido não pago fica parado e não sai".

**Protocolo da primeira venda** (`T/Playbook Protocolo Primeira Venda · BaseX.md`):
- **Fase 1, validar:**
  - Confirmar que a venda é real, não teste nem cartão de teste.
  - Conferir produto, variante, endereço completo e e-mail.
  - Olhar o risco de fraude que a Shopify mostra. Se for alto, segurar e analisar.
  - Fazer o print da venda como marco.
  - Alerta do próprio playbook: processar pedido de risco alto no impulso significa pagar o fornecedor e ainda tomar chargeback.
- **Fase 2, fornecedor:** cotar com os agentes, avaliar, escolher, pedir ao agente que coloque o produto na plataforma e pagar.

**Rotina diária** (`Playbook de Suporte`, seção 15):
- **Manhã (9h–11h):** ler e categorizar mensagens e aplicar template.
- **Meio do dia (14h–16h):**
  - processar os pedidos do dia anterior;
  - enviar códigos de rastreio;
  - cobrar o fornecedor sobre pedidos com mais de 48h de processamento.
- **Fim do dia (17h–18h):** revisar escalados, documentar disputas e fechar tickets.
- **Segunda-feira:** contar chargebacks, taxa de reembolso, tempo de resposta e dar feedback ao fornecedor.

**Métricas-alvo** (`Playbook de Suporte`, seção 16):
- chargeback abaixo de 2%;
- reembolso abaixo de 5% do faturamento;
- primeira resposta humana abaixo de 48h;
- aceitação de 30% acima de 60%;
- recuperação de disputas acima de 60%;
- processamento interno abaixo de 3 dias (pedido pago até rastreio ativo).

**Rastreio e ferramentas:**
- **Parcel Panel** é tratado como "obrigatório desde o 1º pedido" (`Playbook de Suporte`, seção 17). Oferece:
  - página `sualoja.com/rastreio`;
  - e-mails por etapa;
  - identidade visual da marca;
  - plano gratuito, com pagos a partir de ~US$ 9/mês;
  - redução de 30-50% nos tickets (número do playbook, sem fonte).
- O Parcel Panel também "esconde a origem da China" (filtra transportadora e cidade de saída).
- O guia `Apps da Loja - Pacote Base.md` repete isso: peça ao Claude a lista de palavras e transportadoras chinesas a esconder, e a notificação de envio só liga com o plano ativo.
- A Aula 2 manda criar a página de rastreio e o FAQ com "as mesmas promessas das políticas".

**Caixa e prazos de recebimento:** não há nenhuma regra nos arquivos lidos sobre repasse do gateway, payout ou fluxo de caixa. O que existe são só indícios:
- A precificação cita taxa de gateway de 4,99% a 5,99% e taxa de checkout de 0,5% a 2,5% (`OD/Precificação/Processo de precificação.md`).
- A conta de margem usa "Taxas (gateway + câmbio) = 10%" (`SBX/02. Conhecimento/Produtos & Oferta/02. Margem Europa 25-30.md`).
- "Ticket alto exige caixa alto": um CPA de €180 pede mais de €2.000 de caixa de teste (`T/Bloco 06 - Precificacao - Slides.md`).
- Ver lacuna na seção 10.

---

## 5. Frete, prazos prometidos, políticas e reembolso/devolução

### 5.1 Configuração de frete e mercados (`Sk/04`, `SBX/.claude/rules/configurar-loja-internacional.md`)
- **A skill 04 cria:**
  - 6 mercados nomeados: UK, Suíça, Polônia, Suécia, América do Norte e Resto da Europa;
  - o mercado Worldwide com 81 países, menos o seu;
  - 34 zonas de frete, com tarifa grátis e tarifa expressa em cada uma, nomeadas pela transportadora local (Poste Italiane, DHL, Correos, La Poste, PostNord, USPS).
- **Regra que não se quebra** (`configurar-loja-internacional.md`): "Criado não é ativo. Sempre confira o estado depois."
  - A Shopify grava como **rascunho**, sem erro, o mercado novo que sobrepõe um país já existente em outro mercado. Caso real: 8 mercados em rascunho, "236 de 236 países cobertos", e frete inexistente para a Itália e o UK.
  - **Ordem certa:** listar os mercados existentes, remover os que sobrepõem, criar os novos e conferir o estado.
  - A zona de frete não aceita país repetido. A repetição derruba a operação inteira.
  - O mercado principal não troca por botão. Só apagando o mercado antigo, e apenas se não houver pedido naquele país.
- **Mercado sem frete próprio** deixa o produto físico "esgotado" com o admin todo verde. Rode `mercados-cobertura.mjs` e `frete-por-mercado.mjs` e teste `/cart/add.js` (`Sk/04`, passo 5).
- **A fase 5 reescreve a zona International** (vira "Rest of World") e apaga as tarifas antigas. Não há backup nem reversão (`Sk/04`, "Onde erra").
- **Nome de transportadora no checkout:** é uma afirmação de que aquela transportadora entrega. O próprio texto avisa o risco quando o fornecedor despacha por outra. A saída sugerida é renomear para algo neutro, como "Envio grátis" e "Envio expresso".
- **Estoque:** todo produto fica em "continuar vendendo sem estoque", porque a ruptura curta de fornecedor é comum (`Sk/03`, `05`, `06`, `47`, `80`, `110`).

### 5.2 Prazos prometidos: há conflito entre fontes (ver seção 10)
- `.claude/rules/configurar-loja-internacional.md` e `Sk/71`: **nenhuma tarifa pode informar prazo** (nem no nome, nem na descrição, nem no campo de trânsito). Em dropshipping o prazo "vira disputa e chargeback". O check 5 do QA de compra reprova "business days".
- `Sk/04` ("Onde erra"): textos chumbados de "2-7 business days" e "3-8 business days" na descrição das tarifas e na política de envio. O texto manda editar antes ou apagar depois.
- `Sk/116` e `SBX/CLAUDE.md`: o tema promete de fábrica "despacho em 48 horas, entrega rastreada em 5 a 7 dias úteis, devolução em 30 dias". Cada promessa deve ser conferida uma por uma com o dono da loja.
- `SBX/02. Conhecimento/Loja & Tema/02. Setup Inicial Shopify - Checklist.md`: sugere Standard "10 dias úteis" e Express "27 dias úteis, €5,87".
- `SBX/02. Conhecimento/Operação Dropshipping/Estruturação/Construção Site/Políticas/Política de Frete.md`:
  - processamento de até 7 dias, mais até 7 dias para postagem, mais "14 dias úteis após a postagem";
  - estorno total se não houver recebimento em 60 dias;
  - o cliente pode receber mais de um pacote;
  - o rastreio pode demorar até 10 dias para sair.
- `T/Aula 2 - Site - Passo a passo.md`: o prazo de frete e devolução deve ser um só, igual em tema, política e e-mail.
- Os templates de suporte (`Playbook de Suporte`) usam "12 a 25 dias úteis" no reenvio e variáveis `{prazo_min}` a `{prazo_max}`. O playbook assume, portanto, que há um prazo comunicado.

### 5.3 Política de Reembolso (`OD/Política de Reembolso.md`, modelo para colar)
- **Insatisfação:** 7 dias corridos do recebimento.
- **Defeito:** 30 dias corridos. A garantia também é de 30 dias.
- **Cancelamento pela loja:** devolve o dinheiro mediante comprovação do pagamento.
- **Sem alterações após o envio:** não troca endereço nem cancela depois de enviado.
- **Não se aplica quando:**
  - o destinatário está ausente (3 tentativas e depois 7 dias na agência dos Correios);
  - o cliente recusa o recebimento.
- **Frete de devolução:** pago pelo cliente, salvo defeito relevante de fabricação.
- **Condição da devolução por insatisfação:** produto sem marcas de uso e na embalagem original dos Correios, com etiqueta. O cliente escolhe entre troca por outro produto ou restituição. O frete não é reembolsado se o modelo estava correto e em perfeito estado.
- **Garantia:** vídeo de até 1 minuto, mostrando a embalagem, ou fotos com a embalagem.
- **Contexto brasileiro:** o texto cita Correios, e a Política de Taxa e Importação cita a Portaria MF 156/99 e boleto alfandegário. Nada está adaptado para a UE (ver seção 8).

### 5.4 Taxa e importação (`.../Políticas/Política de Taxa e importação.md`)
- A loja diz fazer "toda a demanda documental" para que o produto chegue "sem cobranças". Casos taxados seriam "raros".
- Se houver taxa, o comprador paga por boleto no site dos Correios em até 7 dias. Depois disso, ele responde por armazenagem ou abandono.
- É um modelo orientado ao Brasil (DDU na prática), o que contradiz o foco em Europa e Estados Unidos.

---

## 6. Qualidade, amostras, embalagem, marca branca e sem nota

- **Exigências ao fornecedor:** envio "sem nota e sem a marca dele na caixa" (`Aula Fornecedor`, slides 7-8). A skill 117 ainda pede a marca fora do produto e da nota, e exige foto da unidade real.
- **Fotos de fornecedor:** a foto de catálogo é igual para todo mundo e "usar ela é normal". Não pode ter marca da referência dentro da imagem (`Sk/110`). A marca d'água de AliExpress ou de fornecedor é um red flag crítico que "denuncia dropshipping cru" (`SBX/02. Conhecimento/Loja & Tema/08. Red Flags de Revisão de Loja.md`, item 3.3).
- **Amostras:**
  - A Aula 2 cita "produto de amostra" apenas como custo em `T/Bloco 06 - Precificacao - Slides.md`.
  - Aula 2 (linhas 129-133): a peça gerada por IA deve ficar igual à do fornecedor (cor, tecido, botões) e ser mostrada lado a lado.
  - O pipeline pede aprovação de amostra de 3-5 produtos antes de processar lote (`Loja & Tema/04. Pipeline de Lançamento de Operação.md`), mas isso é amostra de catálogo na loja, não amostra física do fornecedor.
- **Qualidade como alavanca de diferenciação:** "embalagem, unboxing, garantia real de 30 dias, atendimento em 2h" (`Produto Commodity vs Nao-Commodity.md`).
- **Tabela de medidas:** a skill 107 diz que a loja que revende produto de fornecedor publica a tabela como imagem. Peça a tabela ao fornecedor em vez de chutar. A skill 99 lembra que "tamanho errado é a maior causa de devolução". O aviso "veste pequeno" por artigo reduziu devolução em dados da Zalando: 3,8% em calçados e de 4,3% a 6,6% em t-shirts (`Sk/107`).
- **GTIN/MPN:** produto de fornecedor genérico não tem código de barras. A skill 47 e a 13 declaram `custom_product = true` (identifier_exists = no) e não inventam código.
- **Reenvio por defeito (Playbook de Suporte, seções 05.7 e 12):** a premissa é que o fornecedor chinês reenvia de graça com foto, o que o playbook trata como "custo real zero". Isso depende de ter negociado antes. O fornecedor chinês também "não aceita reverso".
- **Marca branca e private label:** não há guia. Só a menção de sourcing exclusivo e o pedido de envio sem marca.

---

## 7. Pós-venda e suporte

Fontes: `T/Playbook de Suporte — BaseX.md` (62 KB, o mais completo), `T/Doc Suporte.md` (esqueleto de slides) e `SBX/02. Conhecimento/Atendimento & Pós-venda/01. RFM - Recência Frequência Monetário.md`.

**Estrutura geral do suporte:**
- **Canal:** exclusivamente por e-mail, informado nas políticas e exibido no rodapé "para evitar confusão e dispersão". `Doc Suporte` contrasta WhatsApp (resposta imediata, conversa informal) com e-mail (resposta de 12h a 48h, conversa formal).
  - Pré-venda pode ser respondida no DM do Instagram. Pós-venda é redirecionado ao e-mail.
- **E-mail profissional:** nunca Gmail pessoal. Use `suporte@` ou `support@` no domínio da loja.
  - Opções: Google Workspace (US$ 6/mês), Zoho (grátis para 5 contas) ou o provedor de suporte (`Playbook de Suporte`, seção 07).
  - O guia `Domínio e E-mail Profissional - Guia.md` detalha o caminho Zoho: GoDaddy para o domínio (.com a ~R$ 60-80/ano), Zoho Business e-mail (~R$ 5-6/mês em 08/11/2026), conferir MX, SPF e DKIM, e usar o e-mail como remetente em Configurações › Notificações.
- **Regra de ouro dos 48h:** o prazo comunicado é de "até 48h úteis". Isso é o teto, não o tempo de espera, e o e-mail automático declara essa janela (Template 01).
- **Seis princípios:**
  1. Não ceder no primeiro contato.
  2. Falar como "Equipe", não como pessoa.
  3. Usar o tempo a seu favor.
  4. Dar uma decisão só, nunca A ou B.
  5. Proteger a margem antes do ego.
  6. Deixar o cliente ficar com o produto.

**Templates (conteúdo resumido; texto completo no arquivo):**
- **01** E-mail automático de recebimento, que declara a janela de até 48h úteis.
- **02** Primeiro contato: coletar nº do pedido, fotos e descrição, sem prometer solução.
- **03** Negativa institucional: texto longo, cita política, "legislação aplicável" e Termos de Uso, com cupom de 60% como cortesia.
- **04** Reenvio gratuito "sem reconhecimento de erro", com prazo de 12-25 dias úteis. Sem devolução do original.
- **05** Reembolso de 30%, com o cliente ficando com o produto. Pagamento em até 10 dias úteis, e arquivamento sem resposta em 5 dias úteis.
- **06** Reembolso de 50%, assinado pelo "Departamento de Gerência", com aceite em até 3 dias úteis.
- **07** Defeito real, em duas etapas: pedir fotos e depois autorizar reenvio grátis.
- **08** Onde está meu pedido: versão A (dentro do prazo, com link de rastreio) e versão B (passou do prazo, novo prazo e cupom de 20%).
- **09** Produto não chegou:
  - Cenário A: rastreio "entregue", verificar endereço e vizinho em até 10 dias úteis.
  - Cenário B: rastreio parado, resposta em até 5 dias úteis e reenvio se não houver movimentação.
  - Em paralelo, cobrar o fornecedor todo dia.

**Escalada e degraus** (seções 06 e 10 do playbook):
- **Escalada:** Equipe de Atendimento → Supervisão → Departamento de Gerência. Cada nível pede que o cliente reexplique o caso.
- **Degraus:**
  1. Negativa institucional.
  2. Reenvio.
  3. 30% mais o cliente fica com o produto.
  4. 50%.
  5. 100% voluntário, se o chargeback for iminente e sem munição para disputar.
- O playbook justifica o reembolso total voluntário porque o chargeback pesa na conta e o reembolso voluntário não.

**Chargeback** (seção 09 do playbook):
- **Disputar** se houver rastreio com entrega confirmada, prints da política visível, Termos aceitos, histórico de mensagens e tentativas de solução.
- **Aceitar** se não houver rastreio, se o suporte foi ignorado, se o defeito for recorrente, se a conta estiver em risco ou se o valor for baixo.
- **Números citados no playbook, sem fonte:**
  - 30-40% dos chargebacks internacionais seriam golpe;
  - recuperação acima de 60% em disputas bem documentadas.
- **Limites de conta:** acima de 1% é alerta e acima de 2% pode haver bloqueio (seção 01). A tabela de métricas diz "< 2%" como alvo (seção 16).

**Return App (seção 17):** Return Prime, AfterShip Returns Center ou ReturnGO, "desde o dia 1". O cliente solicita reembolso pelo site em vez de ir ao banco.

**Ferramentas de atendimento:**

| Ferramenta | Preço aproximado | Observação |
|---|---|---|
| Reamaze | US$ 29+/mês | Recomendada para começar. |
| Gorgias | US$ 10-50/mês | Migrar quando chegar a cerca de 500 pedidos/mês. |
| Tidio | Gratuito + planos pagos | Foco em chat ao vivo e chatbot. |
| Shopify Inbox | Gratuito | Nativo; falta automação sofisticada. |
| Zendesk / Help Scout | US$ 25-100+/mês | Considerada exagero para dropshipping. |

- **Stack mínimo:** "menos de US$ 60/mês". Reviews: Loox, Judge.me ou Vitals. Ordem de instalação: Dia 1 return app e rastreio; Semana 1 reviews; Semana 2 plataforma de atendimento.
- **Reputação por e-mail:** o Klaviyo, ligado na Aula 2, envia checkout abandonado em 30 min e carrinho abandonado em 1 h (`Aula 2`, linhas 248-263). Para a Europa, a caixa de receber e-mails no checkout vem desmarcada.
- **RFM** (`.../Atendimento & Pós-venda/01. RFM...md`): classifica clientes em Champions, Fiéis, Em risco, Novos e Perdidos. O pós-venda é descrito como "20%+ do faturamento bruto" das operações. Só se aplica a operação com 12 meses ou mais, centenas de pedidos por mês e suporte rodando. Não dispensa CRM caro, e pode ser feito em planilha mais APIs de e-mail, WhatsApp e SMS.

---

## 8. Riscos e conformidade (UE, impostos, plataformas)

- **UE, direito de arrependimento (`.claude/rules/configurar-loja-internacional.md`):** é obrigatório ter **14 dias** escritos por extenso, mais "o que acontece depois", "quem paga o retorno" e o **formulário de retratação** reproduzido inteiro na política.
  - A política modelo em `OD/Política de Reembolso.md` dá **7 dias** por insatisfação. A divergência está na seção 10.
- **Citação de lei por país** (`Playbook de Suporte`, seção 08):
  - Brasil: art. 49 do CDC.
  - Reino Unido: Section 20 do Consumer Rights Act 2015.
  - UE: Art. 9 da Diretiva 2011/83/UE.
  - EUA: Termos de Serviço.
  - Canadá e Austrália também listados.
  - O playbook ressalva: valide com advogado do país da operação.
- **IVA/VAT** (precificação):
  - Na Europa o IVA "empurra o custo variável de 35% para perto de 45%" e entra no custo variável do ROAS (`SBX/02. Conhecimento/Tráfego & Aquisição/07. Precificação como Base da Estrutura de Campanha (Comunidade Grisi).md`).
  - O Merchant Center (`.../04. Google Merchant Center - Políticas e Requisitos.md`) recomenda IVA incluído no preço, regime OSS para a UE, e VAT/CNPJ/NIF visível no rodapé ou no Sobre.
  - A Aula 2 pede conferir o total do checkout em cada país-chave, porque "a loja soma imposto no país onde...".
  - Nenhum arquivo que li explica o regime OSS, a obrigação de registro, nem o limite de isenção para importações na UE.
- **DDP/DDU:** só aparece como pergunta da skill 117. Não há instrução sobre como decidir entre os dois, nem sobre quem emite a declaração de importação.
- **Taxas de importação em país de destino:** a skill 71 (check 7) manda conferir a mensagem de duties/taxas para países como Suíça e Reino Unido pós-Brexit, mas sem regra detalhada.
- **Promessas e disputas:**
  - Prazo no checkout vira disputa (`Sk/71`, `Sk/04`).
  - Descrição com prazo ou garantia inventados vira disputa (`Sk/05`).
  - Política que contradiz a configuração da loja é "promessa" conferível (`configurar-loja-internacional.md`). Exemplos que quebraram numa auditoria:
    - "enviamos para quase todos os países";
    - moeda única prometida como "local";
    - lei de um estado americano numa loja que não vende nos EUA;
    - e-mail de contato divergente do e-mail da política.
- **Cookies e GDPR:** Pandectes (plano Basic, região Europa) e desligar o banner nativo (`Apps da Loja - Pacote Base.md`). Em caso de muitos cliques e poucas visualizações, passar para o plano Premium.
- **Risco ético e jurídico dos templates de suporte.** O Playbook de Suporte descreve táticas de atraso deliberado ("A segunda mensagem nunca chega", o cliente desiste sem custo) e texto denso "de propósito" para o cliente não discutir. A negativa a pedido de arrependimento pode conflitar com o direito de 14 dias da UE. Esse ponto não é mencionado no próprio playbook e eu o registro como risco: o playbook cita lei brasileira e britânica e não trata o arrependimento na UE.
- **Risco de Merchant Center:** ausência de política, HTTPS quebrado ou preço de feed diferente do site são críticos (`Sk/13`).
- **Risco de conta de pagamento:** chargeback acima de 1% é alerta e acima de 2% pode ter bloqueio (`Playbook de Suporte`).

---

## 9. Ferramentas, apps, skills e custos

**Apps (Sk/04, Sk/122, Apps da Loja):**
- Pandectes GDPR (`gdpr-cookie-consent`).
- Microsoft Clarity (grátis).
- Shopify Inbox.
- Klaviyo (e-mail e SMS).
- ParcelPanel (rastreio).
- Upsell.com (ex-ReConvert, upsell pós-compra).
- SIHI, FFOrder e FlowBorder (fornecedores).
- Cada plano e cobrança é aprovado por você (nunca automático).

**Custos citados:**

| Item | Custo | Fonte |
|---|---|---|
| Domínio .com | ~R$ 60-80/ano | Guia de Domínio |
| Zoho Mail | ~R$ 5-6/mês (08/11/2026) | Guia de Domínio |
| Google Workspace | US$ 6/mês | Playbook de Suporte |
| Parcel Panel | gratuito; pago a partir de ~US$ 9/mês | Playbook de Suporte |
| Reamaze | US$ 29+/mês | Playbook de Suporte |
| Gorgias | US$ 10-50/mês | Playbook de Suporte |
| Return Prime | gratuito; US$ 10-40/mês | Playbook de Suporte |
| ReturnGO | US$ 23-97/mês | Playbook de Suporte |
| Gateway | 4,99%-5,99% por venda | Processo de precificação |
| Checkout | 0,5%-2,5% | Processo de precificação |

O Playbook de Suporte avisa que preços de ferramentas mudam e devem ser validados na App Store.

**Skills ligadas ao tema:**
- **117 Cotação com Fornecedor:** a mais importante (seção 2.3).
- **57 Precificação Europa:** recebe o custo fechado em USD e converte com o câmbio do dia.
- **04 Configurar a Loja para Vender no Mundo:** políticas, menus, mercados e zonas de frete.
- **71 QA Funcional de Compra:** 7 checks por país, com screenshots.
  - Em loja live, nunca conclui a compra.
  - Em dev store, usa o Bogus Gateway e cancela o pedido de teste.
  - Qualquer FAIL em frete bloqueia o lançamento.
- **54 Revisão Completa da Loja:** dá o diagnóstico amplo e chama a skill 71.
- **03 Editar Produtos em Lote:** "o custo de cada produto em dólar. Não é preciso somar frete, ele já está dentro". Política CONTINUE em todas as variantes.
- **05, 06, 104:** idioma e SEO. Fornecedor não é traduzido.
- **47 e 13:** Merchant Center e GTIN.
- **74 Aplicar Carrinho e 80 Kit com Desconto:** o kit com desconto depende de estoque CONTINUE.
- **99 Desenhar a Loja Antes de Montar e 110 Montar a Loja a partir de Referência:** a 110 usa fotos de fornecedor sem marca da referência.
- **116 Colocar a Marca na Loja:** passo 10 revisa as promessas padrão do tema.
- **122 Configurar Klaviyo.**
- **58 Setup Avaliação Manual:** reviews manuais sem app.
- **107 Recomendador de Tamanho.**
- **Regras de acesso (`acesso-a-loja.md`):**
  - testar a consulta simples antes de pedir autorização;
  - pedir o conjunto completo de escopos de uma vez;
  - nunca copiar o acesso para o vault.
- **Regras de catálogo e tema:**
  - `importar-catalogo-de-referencia.md`: ler `products.json` com paginação (corta em 250 sem avisar), conferir variantes e foto por cor.
  - `idioma-da-loja.md`: varredura de 100% dos produtos, nunca por amostra.
  - `tema-seguro.md`: nunca editar `layout/theme.liquid`.

**Guias:**
- `05. Guias/Domínio e E-mail Profissional - Guia.md`.
- `05. Guias/Apps da Loja - Pacote Base.md`.
- `05. Guias/Temas Prontos por Nicho.md`: confirma que a página de produto tem uma informação de frete e uma de devolução, com o mesmo prazo. Se o prazo real é outro, troque o texto antes de anunciar.

---

## 10. Lacunas e contradições

**Contradições detectadas:**
1. **AliExpress.** `OD/Fornecimento/Aliexpress.md` diz que não é viável hoje. Mas a skill 117 manda cotar no AliExpress, Alibaba e CJ. O checklist de setup (`Loja & Tema/02. Setup Inicial Shopify - Checklist.md`) ainda lista "Deezer's - AliExpress direto". A aula prática usa só os 4 agentes.
2. **Número de fornecedores.** A aula e o Protocolo da Primeira Venda listam 4 (SIHI, FFOrder, Flowborder, Wiio). A skill 04 e o guia de Apps listam 3 (sem Wiio). `Plataformas de agenciamento.md` lista outros nomes (Sanyu, DV Shipping). A grafia "Wio" e "Wiio" também varia.
3. **Prazo no checkout.** A regra da loja internacional e a skill 71 proíbem prazo. O checklist de setup, a skill 04 (preset), o tema de fábrica e a Política de Frete modelo incluem prazos. Na prática, o aluno é orientado a manter "um prazo só" em tema, política e e-mail (Aula 2), o que também difere do "nenhum prazo" da regra. A decisão fica sem resolução clara.
4. **Direito de devolução.** O modelo `Política de Reembolso.md` dá 7 dias por insatisfação. A regra da UE exige 14 dias e formulário de retratação. O tema promete 30 dias de devolução. Há três números convivendo: 7, 14 e 30.
5. **Estilo do suporte versus a lei.** A negativa a pedido de arrependimento do Playbook de Suporte e a tática de "cliente desiste em 48h" não encontram base no direito de arrependimento europeu. O playbook se ampara em Brasil, UK e EUA e alerta para consultar advogado, mas o foco comercial do curso é a UE.
6. **Moeda e IVA.** A skill 117 e a 03 falam de custo em dólar. A precificação e a margem trabalham em euro, e a 117 alerta para não converter duas vezes.
7. **Origem China escondida versus transparência.** O Parcel Panel esconde a origem. A Política de Frete modelo declara que os produtos vêm de "Estados Unidos, Brasil, Suécia e Ásia", com chegada de vários pacotes. As políticas dizem uma coisa e o rastreio mostra outra. Segundo a regra "política é promessa" (`configurar-loja-internacional.md`), isso pode ser cobrado.
8. **Cupom de 60%.** O Template 03 oferece 60% de desconto como cortesia, enquanto o Template 08 versão B oferece 20%, e o `RFM` fala em 25% e 30%. Os valores variam sem critério explícito.
9. **Chargeback.** A seção 01 do playbook diz que acima de 1% é alerta e acima de 2% pode haver bloqueio, mas a meta da seção 16 é "< 2%" (e não 1%).

**Lacunas (o curso não ensina, ou não encontrei):**
- **Troca de fornecedor.** A promessa do módulo não tem conteúdo.
- **Caixa e prazo de recebimento.** Nada sobre repasse do Shopify Payments, reserva, ou o que pagar antes de receber.
- **DDP versus DDU na prática.** O que escolher, quem paga IVA e imposto, e qual regra se aplica na UE, no UK e na Suíça.
- **IVA e OSS na UE:** registro, limites e obrigação. Só citações soltas.
- **Faixas de preço típicas** de fornecedor, prazos reais por país e MOQ: nenhum número no curso. O único exemplo é o custo de €25,29 para um produto de bambu (`T/Bloco 06`) e o de US$ 7,90 da skill 117 (ambos ilustrativos).
- **Private label, marca branca, amostra física, inspeção de qualidade** e embalagem personalizada: citados, sem passo a passo.
- **Rastreamento da transportadora real:** o curso não explica como identificar a transportadora e o processo de reclamação formal por extravio.
- **Seguro e política de extravio da plataforma:** a promessa ("assumem a responsabilidade") está só no `Plataformas de agenciamento.md`, sem condições ou prazos.
- **Chargeback:** não há passo a passo de como enviar a disputa no Shopify Payments (campos, prazos).
- **Conta e plano do Shopify Payments:** só "entre em contato com o pessoal da payments" (Aula 2).
- **`Doc Suporte.md`** é só slide em tópicos. O conteúdo operacional está no Playbook de Suporte.
- **Leitura parcial:** do Playbook de Suporte li as seções de fluxo, templates, chargeback, escalada, fornecedor, canais, rotina, métricas e ferramentas. Não li o miolo de algumas páginas de layout, mas o sumário de 18 seções foi coberto. A pasta `Tráfego/**` e `Lançamento de Produtos Físicos/**` não trouxe conteúdo sobre fornecimento ou logística. As skills 80, 74, 99, 58 e 122 só foram verificadas por busca de palavras-chave, porque o tema delas é visual ou de e-mail marketing, não de operação.
