# 8. Fornecedores, cotação, pedidos, logística e suporte

Fonte completa e fiel: [fontes/fatos-fornecedores-logistica.md](fontes/fatos-fornecedores-logistica.md). Base: `Operação Dropshipping/Fornecimento/*`, [[Aula Fornecedor - Slides]], skill 117 (Cotação), 04 (loja internacional), 71 (QA de compra), [[Playbook Protocolo Primeira Venda · BaseX]], [[Playbook de Suporte — BaseX]], `.claude/rules/configurar-loja-internacional.md`.

## 8.1 Tipos de fornecedor
| Tipo | Quando usar | Prós | Contras |
|---|---|---|---|
| **Plataformas de agenciamento** (curso: **SIHI, FFOrder, FlowBorder, Wiio**; nota: Fforder, Sihi, Wio, Sanyu, DV Shipping) | **Iniciantes** e até achar um fornecedor privado melhor | Suporte proativo; a maioria **cobre ICMS/imposto de importação**; **assumem extravio e barra na alfândega**; preço e prazo padronizados; preço **negociável** com volume | Preço pode não ser o menor do mercado |
| **Agentes privados** | Já em escala, **poucos SKUs**, com **alguém na equipe** para processar pedido, cobrar/conferir rastreio e remessas | Negociam com fábricas, inspeção de qualidade, embalagem personalizada, consolidam pedidos | Comunicação complexa; "preço nem sempre o mais baixo" |
| **AliExpress** | Só como **catálogo** (foto, vídeo, variante, preço de referência) | — | "Hoje não é mais viável": ICMS/importação "dobram ou triplicam" o custo (contexto do Brasil) |
| Sourcing exclusivo | Private label, MOQ de 300 un. com molde alterado | Mais difícil de copiar | Mais caro; **só citado**, sem passo a passo |
**Catálogo × fornecedor:** "o catálogo monta a loja; o fornecedor manda a caixa" (Aula Fornecedor). A premissa do módulo: lucra mais quem compra mais barato; o mercado chinês segue o mais vantajoso mesmo com taxações.

## 8.2 Passo a passo: abrir conta, ligar à loja e cotar
> Fluxo prático da Maximeta (DSers para montar a loja, Sanyu para processar pedidos): ver [29-conexao-de-produtos-dsers-sanyu](29-conexao-de-produtos-dsers-sanyu.md).

```mermaid
flowchart TD
    A[Shopify › Apps › buscar o fornecedor] --> B[Instalar e liberar acesso<br/>ele lê os pedidos da loja]
    B --> C[Criar conta no painel]
    C --> D[Conferir loja conectada]
    D --> E[Repetir nos 4 fornecedores]
    E --> F[Cotação informal 22h Brasília<br/>1ª mensagem]
    F --> G{Respondeu?}
    G -- Não --> H[Noite seguinte: nova mensagem<br/>+2 dias: só preço de 1 un.]
    H --> G
    G -- Sim --> I[Cotação formal skill 117<br/>≥3 fornecedores, 8 perguntas]
    I --> J[Tabela comparativa<br/>custo fechado em US$]
    J --> K[Escolher: preço + desconto por qtd + qualidade + atendimento]
    K --> L[Fornecedor padrão do produto]
```

**Mensagem de 1ª cotação (22h de Brasília = 9h na China):** *"Oi, tudo bem? Aqui é o [seu nome]. Tenho uma operação de lojas que vende para a Europa e os Estados Unidos, com pedido todo dia, e estou procurando um fornecedor fixo. Quero cotar este produto: [link do produto]. Minha loja: [link da loja]. Pode me passar o preço de 1, 2 e 3 unidades no mesmo pedido, o frete e o prazo para [Reino Unido, Alemanha, França, Itália, Espanha e Estados Unidos], quantos dias leva para despachar e se envia sem nota e sem a marca de vocês na caixa? Me manda o melhor preço que você consegue. Se fechar, o volume sobe rápido."*
**Cobranças (nunca repetir o mesmo texto):** noite seguinte, 22h — *"Oi, [nome]! Conseguiu ver a cotação do [produto]? Estou fechando o fornecedor desta semana e queria fechar com você."*; dois dias depois, 22h — *"Oi, [nome]! Estou comparando com outros fornecedores e prefiro trabalhar com você. Se ficar mais fácil, me manda primeiro só o preço de 1 unidade com frete para [país principal]."* (pede uma coisa menor).

**Cotação formal (skill 117; 2–5 dias de espera)**
- Dispare para **≥3 fornecedores** (um só é "orçamento, não cotação"); faixas **1, 10, 50 e 100 un.**; custo na faixa que você **realmente** vai comprar (sem quantidade definida, fecha em 10 un. e marca "provisório").
- **8 perguntas:** (1) preço unitário para a quantidade do 1º pedido e para 1/10/50/100; (2) o preço **inclui frete** até o país?; (3) prazo de produção, prazo de entrega e transportadora; (4) envia **sem a marca da fábrica** no produto, caixa e nota?; (5) faz **envio unitário direto ao cliente** e a que preço?; (6) se chegar quebrado ou errado: troca ou reembolso, o que precisa de você e quantos dias para reclamar?; (7) estoque agora e pedido mínimo?; (8) o preço é **DDP** (impostos de importação e IVA pagos) ou **DDU**? Se DDU, o que se paga na chegada?
- **Tabela comparativa:** uma coluna por fornecedor; cada célula "respondido / não respondido / **evasivo**" (nunca preencher lacuna com estimativa); linhas: canal, preços por faixa, frete incluso, prazo de produção/entrega, transportadora, sem marca, envio direto, política de quebra, DDP/DDU, MOQ, tempo de resposta.
- **Custo fechado em dólar** (a skill 57 converte para euro): "Custo fechado: US$ 7,90 por unidade, frete incluso, faixa de 10 unidades, cotado em 03/09/2026." **"Frete grátis" quase sempre = rota lenta.** DDU deixa imposto/IVA fora; **só DDP fecha o custo cheio.** Salvar em `06. Saídas/Cotação/{produto}-{data}.md` com as respostas cruas.
- **Erros que a skill lista:** preço sem frete na conta; faixa errada; resposta evasiva tratada como "sim"; "sem marca" só para a caixa com logo gravado no produto (exigir foto da unidade real); misturar envio direto com caixa fechada; comparar porta a porta com até o porto; converter para euro na cotação; tabela de uma coluna só.
- Alternativa pós-venda (Protocolo da Primeira Venda): pedir cotação aos agentes (FForder, Sihi, Wiio, Flowborder) pelo WhatsApp da plataforma de fornecimento da BaseX.

## 8.3 Comparar, escolher, negociar e trocar
- **Critérios:** preço inicial, **desconto por quantidade**, qualidade, atendimento, prazo para o mercado, garantias; "quem cotar mais barato **para o país do pedido** fica com ele".
- **Fornecedor padrão** por produto: o que ganhou a cotação vira o padrão e os próximos pedidos não cotam do zero.
- **Negociação:** preço melhora com volume (informe o volume esperado); combine **reenvio grátis por defeito no início** — se recusar, "sinal para trocar antes de escalar" (Playbook de Suporte §12).
- **7 regras de relação:** processar pedidos todo dia; cobrar no WhatsApp/WeChat; pedir rastreio antecipado; cobrar atraso pelo número; **documentar tudo** (munição para migrar com evidência); combinar reenvio automático de defeito; tratar o fornecedor como funcionário. O fornecedor às vezes leva ~3 dias para começar a processar um pedido pago.
- **Trocar de fornecedor:** o módulo promete ("como e quando trocar"), mas **não há conteúdo**; pistas: reenvio recusado, upgrade para agente privado com escala e equipe, e a saída 1 da precificação (renegociar quando custo >40% do ticket).

## 8.4 Fluxo do pedido, pagamento e caixa
```mermaid
flowchart LR
    A[Cliente compra] --> B[Pedido no painel do fornecedor]
    B --> C{Pedido real e risco OK?<br/>validar antes}
    C -- Não --> D[Segura e analisa<br/>evita pagar e tomar chargeback]
    C -- Sim --> E[Você PAGA no painel]
    E --> F[Fornecedor despacha]
    F --> G[Rastreio volta p/ Shopify]
    G --> H[Parcel Panel avisa o cliente]
    H --> I[Entrega ou suporte]
```
- **Pedido não pago fica parado e não sai.**
- **Protocolo da 1ª venda:** validar (venda real, produto/variante/endereço/e-mail, **risco de fraude** da Shopify, print do marco) → cotar → comparar → escolher → pedir para colocar na plataforma → **pagar** → guardar o agente vencedor.
- **Rotina diária de suporte:** 9–11 h ler/categorizar e aplicar template; 14–16 h processar pedidos do dia anterior, enviar rastreios, cobrar fornecedor (>48 h); 17–18 h revisar escalados e fechar tickets; **segunda-feira** contar chargebacks, taxa de reembolso, tempo de resposta e dar feedback ao fornecedor.
- **Metas:** chargeback <2% (alerta >1%); reembolso <5% do faturamento; 1ª resposta humana <48 h; aceitação do reembolso de 30% >60%; recuperação de disputas >60%; processamento interno <3 dias.
- ⚠ **Caixa:** os arquivos **não trazem regra de repasse do gateway nem de capital de giro**; só: gateway 4,99–5,99% + checkout 0,5–2,5% (Brasil), "taxas = 10%" na conta Europa, e exemplo de caixa de teste. Você recebe em ~5–7 dias e paga o fornecedor na hora (Bid Cap).

## 8.5 Frete, prazos, políticas e devolução
**Configuração (`/shopify-worldwide-setup`, skill 04):** 6 mercados (UK, Suíça, Polônia, Suécia, América do Norte, Resto da Europa) + Worldwide com **81 países**; **34 zonas de frete** com tarifa grátis e expressa; apps instalados (aprovação de cobrança sempre sua). **Regras duras:** *criado não é ativo* — conferir o estado (a Shopify grava como **rascunho** o mercado que sobrepõe país existente; caso real: 8 mercados em rascunho, frete inexistente para Itália e UK); zona de frete não aceita país repetido; **a fase 5 reescreve a zona International sem backup** (usar `--dry-run`); mercado sem frete próprio deixa o produto "esgotado" com o admin todo verde — testar `/cart/add.js`; nome de transportadora no checkout é afirmação de que ela entrega (preferir "Envio grátis/expresso"); estoque em "continuar vendendo sem estoque".

**Prazos prometidos — 3 regras conflitantes (decidir uma e alinhar tudo):**
| Fonte | O que diz |
|---|---|
| Regra da loja internacional + skill 71 | **Nenhuma tarifa informa prazo** (vira disputa e chargeback) |
| Skill 04 (preset), tema de fábrica, checklist | "2–7 / 3–8 business days"; despacho 48 h, entrega 5–7 dias úteis, devolução 30 dias; Standard "10 dias úteis", Express "27 dias úteis, €5,87" |
| Política de Frete modelo (Brasil) | processar até 7 dias + postar até 7 + **14 dias úteis** após postagem; estorno total se não chegar em **60 dias**; rastreio em até 10 dias |
| Aula 2 | **um prazo só**, igual em tema, política e e-mail |

**Reembolso/devolução:** o modelo (`Política de Reembolso`, Brasil/Correios) dá **7 dias** por insatisfação, **30 dias** por defeito e garantia de 30 dias (vídeo de até 1 min); **a UE exige 14 dias de arrependimento escritos por extenso + formulário de retratação** (regra da loja internacional). Três números convivem: **7, 14 e 30**. A política de taxa/importação modelo é do Brasil (Portaria MF 156/99, boleto) e contradiz o foco UE/EUA.

## 8.6 Qualidade, amostra, embalagem
- Exigir envio **sem nota e sem a marca do fornecedor**; "sem marca" vale para a caixa, mas o logo pode estar no produto: **pedir foto da unidade real**. Foto de catálogo é igual para todos e "usar é normal"; **marca d'água de AliExpress/fornecedor = red flag crítico** ("denuncia dropshipping cru").
- **Tabela de medidas** (peça ao fornecedor; "tamanho errado é a maior causa de devolução"; aviso "veste pequeno" reduziu devolução na Zalando: 3,8% em calçados, 4,3–6,6% em t-shirts).
- **GTIN/MPN:** não inventar; declarar *custom product* (identifier_exists = no).
- **Amostra física:** só aparece como custo (Bloco 06); o pipeline pede aprovação de **amostra de catálogo** de 3–5 produtos antes do lote. **Private label, inspeção, embalagem personalizada: sem passo a passo.**
- Reenvio por defeito: o playbook trata como "custo real zero" **se negociado antes**; o fornecedor chinês "não aceita reverso".

## 8.7 Suporte e pós-venda (Playbook de Suporte, 71 p.)
- **Só e-mail** (rodapé e políticas; 12–48 h): `suporte@` do domínio (Workspace US$ 6/mês, **Zoho grátis**), nunca Gmail pessoal. Pré-venda pode ir ao DM do Instagram.
- **Regra de ouro dos 48 h:** é o **teto comunicado**, não o tempo de espera. **6 princípios:** não ceder no 1º contato; falar como "Equipe"; usar o tempo a seu favor; dar uma decisão só (nunca A ou B); proteger a margem antes do ego; deixar o cliente ficar com o produto.
- **9 templates:** 01 e-mail automático (janela de 48 h) · 02 1º contato (coletar pedido, fotos; sem prometer solução) · 03 negativa institucional (+ cupom de cortesia de 60%) · 04 reenvio grátis "sem reconhecer erro" (12–25 dias úteis) · 05 reembolso de **30%** (cliente fica com o produto; pago em até 10 dias úteis; arquiva em 5) · 06 reembolso de **50%** (assinado "Departamento de Gerência"; aceite em 3 dias úteis) · 07 defeito real (fotos → reenvio) · 08 "onde está meu pedido" (A: no prazo com rastreio; B: passou do prazo, novo prazo + cupom de 20%) · 09 produto não chegou (A: "entregue" → verificar endereço/vizinho em 10 dias úteis; B: parado → 5 dias úteis → reenvio).
- **Escalada em 3 níveis:** Equipe → Supervisão → Departamento de Gerência. **Degraus:** negativa → reenvio → **30%** → **50%** → **100% voluntário** só se chargeback iminente e sem munição.
- **Chargeback:** **disputar** com rastreio entregue, políticas visíveis e Termos aceitos, histórico de mensagens; **aceitar** sem rastreio, suporte ignorado, defeito recorrente, conta em risco ou valor baixo. (Números do playbook sem fonte: 30–40% dos chargebacks internacionais seriam golpe; recuperação >60% com disputa bem documentada.)
- **Ferramentas:** **Return App** (Return Prime/AfterShip/ReturnGO) e **Parcel Panel desde o dia 1** (página `/rastreio`; grátis a ~US$ 9+); reviews (Loox/Judge.me/Vitals) semana 1; atendimento (Reamaze US$ 29+, Gorgias US$ 10–50 a partir de ~500 pedidos/mês, Tidio, Shopify Inbox grátis) semana 2. **Stack <US$ 60/mês.**
- **RFM** (Champions, Fiéis, Em risco, Novos, Perdidos): só com **1 ano+**, centenas de pedidos/mês e suporte rodando; pós-venda ≥20% do faturamento nas operações descritas.
- **Klaviyo:** checkout abandonado 30 min, carrinho 1 h, boas-vindas 5 min, navegação 4 h, pós-compra 3 dias, reativação 60 dias.

## 8.8 Riscos e conformidade
1. **Arrependimento na UE:** negativa a pedido de arrependimento e táticas de "cliente desiste" (resposta que "nunca chega", texto denso "de propósito") do playbook **podem conflitar com o direito de 14 dias**; o playbook cita lei do Brasil, UK e EUA e manda validar com advogado, mas não trata a UE. **Não adote essas táticas sem parecer jurídico.**
2. **Origem escondida × transparência:** o Parcel Panel "esconde a origem da China" enquanto a Política de Frete modelo declara fornecedores de "Estados Unidos, Brasil, Suécia e Ásia" e vários pacotes: pela regra "**política é promessa**", pode ser cobrado.
3. **IVA:** empurra o custo variável de ~35% para ~45% (ROAS exigido sobe de 2,86× para 4×); Merchant recomenda IVA incluído, OSS e VAT/NIF visível — **nenhum arquivo explica OSS/registro/limites**; **DDP × DDU** só aparece como pergunta da cotação.
4. **Merchant Center:** divergência de preço feed × página é o motivo mais rápido de reprovação.
5. **Cookies/GDPR:** Pandectes (Basic, região Europa) e desligar o banner nativo.
6. **Conta de pagamento:** chargeback >1% alerta, >2% bloqueio.

## 8.9 Contradições e lacunas
**Contradições:** AliExpress "inviável" × skill 117 cota no AliExpress/Alibaba/CJ; 4 fornecedores (aula) × 3 (skill 04) × outros nomes (nota); prazo no checkout (ver 8.5); 7 × 14 × 30 dias; cupom 60% × 20% × 25–30%; chargeback "alerta >1%" × meta "<2%"; custo em US$ (117/03) × precificação em €.
**Lacunas:** como e quando trocar de fornecedor; **caixa e repasse**; DDP × DDU na prática; IVA/OSS; **faixas de preço, prazos e MOQ típicos** (só exemplos: €25,29 e US$ 7,90); private label e amostra física; identificação da transportadora real e reclamação formal por extravio; condições do "seguro" das plataformas; passo a passo de **disputa de chargeback** no Shopify Payments; conta/plano do Shopify Payments.
