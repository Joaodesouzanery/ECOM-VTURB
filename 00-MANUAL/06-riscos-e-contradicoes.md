# 6. Riscos, práticas questionáveis, contradições e lacunas

Esta página reúne o que as fontes **dizem** mas que pede cuidado, o que **se contradiz** e o que **falta**. Não substitui orientação jurídica: o próprio Playbook de Suporte recomenda **uma consulta paga a advogado** (sem valor) para políticas e publicidade.

## 6.1 Práticas que aparecem nas fontes e têm risco legal/de plataforma (não recomendadas)
| Prática | Onde aparece | Por que é risco | Alternativa segura |
|---|---|---|---|
| **Comprar seguidores** (12–15 mil em lotes de 3 mil, R$ 10–30 cada) | Playbook Instagram; nota antiga "Posicionamento e execução do Instagram"; ECOM (link do vendedor) | A nota nova do sistema coloca **fora do método** e cita a **Diretiva Omnibus** (UE 2019/2161; multa ≥ 4% do faturamento anual); risco de banimento | Conteúdo real, clientes reais, UGC com permissão, parcerias com micro-influenciadores |
| **Prova social simulada** (reviews/comentários fabricados, posts datados) | Playbook Instagram (seção de prova social) | Prática enganosa (Omnibus); o sistema novo proíbe | Avaliações de compradores reais; depoimentos autorizados |
| **"Retire em nossa loja, indisponível no seu estado"** | `Gatilhos de persuasão` | Sugere presença física inexistente | Dizer a verdade sobre o modelo (envio a partir do fornecedor) |
| **Aniversário/oferta permanente com timer que reinicia** e motivos "internos" inventados ("4 anos da loja") | Temas prontos; `Justificativas Cognitivas` | Urgência/escassez falsas; risco Omnibus | Prazos reais (o curso mesmo manda "motivo real e último dia"; o timer conservador é de 4 h) |
| **Esconder a origem do produto** (envio da China sem nota/marca) | Fornecedor ("envio sem nota e sem a marca de vocês") e Instagram | Informação ao consumidor, alfândega/IVA/etiquetagem; garantir conformidade | Declarar prazos reais de entrega e política de frete honesta |
| **Influenciador "esquecendo" de dizer onde comprou** (lançamento velado) | `Briefing influenciadores` | Publicidade não identificada (UE exige rotular conteúdo patrocinado) | Identificar parceria como publicidade |
| **Promessas que o Meta derruba** (saúde, antes/depois, garantia irreal) | Criativos | Reprovação e bloqueio de conta | Mostrar uso real e benefício verdadeiro |
| **Clonar loja de concorrente** | skill 110 | Risco jurídico de *lookalike* na Europa (o gate de personalização é obrigatório) | Referência sim, cópia não: marca, fotos e textos próprios |

## 6.2 Contradições entre fontes (e como o manual resolve)
1. **Margem:** Doc Oferta e conhecimento antigo usam 20% (Brasil); Bloco 06 e a nota "Margem Europa" usam **25–30%**. → Manual usa **25–30%**.
2. **Moeda das métricas do Meta:** uma nota diz "Target Europa (€)", outra os mesmos números em R$; mapas/ECOM usam R$. → Tratar valores como **R$** na conta BRL; converter com 1 € = R$ 6,20.
3. **Orçamento do bid cap:** ECOM = R$ 5.000/dia com limite R$ 1.000; mapa = "50k"; anúncios por conjunto 5–8 (ECOM) × 4–10 (mapa). → Usar os valores do **ECOM** como exemplo e testar.
4. **Janelas de teste:** 3, 3–4 ou 4 dias; 4–8, 6–8 ou 8 interesses por conjunto. → Usar **4 dias** (gaveta de imagens) e 3 dias (vídeos) do mapa.
5. **Pixel:** "só pelo app" (Aula 2 Site) × "app + tema" (Setup Meta). → **App + tema**, com Pixel Helper (evitar duplicar).
6. **Quebra de PageView:** 10% (aula antiga) × **30%** (regra operacional).
7. **Prazos prometidos:** tema (48 h, 5–7 dias úteis) × checklist de frete (10 e 27 dias úteis) × política modelo (14 dias úteis, estorno em 60 dias). → Conferir **antes** de anunciar e alinhar tudo ao prazo real do fornecedor.
8. **Seguidor comprado:** nota antiga recomenda; nota nova proíbe. → **Proibir.**
9. **Filtros de mineração:** 50–200 anúncios (loja) × 5–150 (criativo). São usos diferentes.
10. **Instagram:** "300 posts" (idade da marca) × MVP de 24; "nenhum item acima de US$ 15/mês" × Photoshop US$ 22 / IA até US$ 30.
11. **CPA × margem:** uma nota ainda diz "CPA ≈ 30% → margem 20%"; a equação completa tem 10% de taxas e fecha em 25–30%.

## 6.3 O que falta nas fontes (lacunas)
- **Preços** de Shopify, apps pagos, fornecedores, LLC, cartão, ensaio, UGC contratado (ver [04](04-custos-e-prazos.md)).
- **Edição de vídeo:** não há skill nem passo a passo de montagem (só captação por celular, edição dinâmica e CapCut citado).
- **Suporte:** o vault não tem skill nem SLA; o conteúdo está no **Playbook de Suporte** (71 p.).
- **Logística e IVA europeu** (OSS/IOSS, importação por país), aula de **Aftersell**, contingência multi-conta/domínio.
- **Tabela única de capital inicial** (este manual a cria em [04](04-custos-e-prazos.md)).
- Conteúdos **só como link**: Drive do SistemaBaseX, MindMeister, repositório de nichos (`basex-di3.pages.dev`), Calculadora de Precificação (sem URL), Rateio ADSPARO/Kirvano, embeds vazios do Notion, `doc-instagram.html` (0 bytes) e `MIRO DESING.pdf` (pendente; provavelmente o Fluxograma de otimização do Miro).
- O vault cita arquivos que **não existem** nele (`02. Break Points por Dimensão.md`, skills 22, 23, 44, 68, 81, aulas Bloco 07/09).

## 6.4 Riscos operacionais a monitorar
- **Capital de giro:** receber em 5–7 dias × pagar o fornecedor na hora.
- **Fraude e chargeback:** validar pedidos de risco alto antes de comprar do fornecedor.
- **Conta de anúncios:** CPM alto, restrições; trocar BM/CA/pixel só depois de aquecer 100%.
- **Ações sem volta:** `/shopify-worldwide-setup` (use `--dry-run`); nunca colocar senha no chat.
- **Escalar prejuízo:** só escalar com funil 100% e CPA < CPA máximo.

## 6.5 Riscos e contradições adicionais (levantamento de produtos, fornecedores e criativos)
Detalhes em [07](07-produtos.md), [08](08-fornecedores-e-operacao.md) e [09](09-criativos-copy-e-video.md).
- **Suporte × direito de arrependimento (UE):** negativa ao pedido de arrependimento, resposta que "nunca chega" e texto denso "de propósito" (Playbook de Suporte) podem conflitar com os 14 dias da UE; o playbook cita lei do Brasil/UK/EUA. **Não adotar sem parecer jurídico.**
- **Origem escondida:** o Parcel Panel "esconde a origem da China", mas a política de frete modelo declara fornecedores da Ásia: por "política é promessa", pode ser cobrado.
- **Três regras de prazo no checkout** (nenhum prazo × 2–7/3–8 dias × 14 dias úteis + 60 dias de estorno) e **três números de devolução** (7, 14, 30 dias).
- **Playbook Instagram (PDF)** recomenda seguidores comprados, reviews falsos e posts datados; as skills do sistema e a Omnibus os proíbem.
- **Influenciador:** "esquecer de citar onde comprou" e abordagem com "persuasão velada" = publicidade oculta/manipulação; rotular como publicidade.
- **Margem:** "bruta >60%" (checklist de commodity) × "líquida 25–30%" (equação) não são conciliadas nos arquivos.
- **Moeda/escala:** custos em US$ (cotação) × precificação em € × métricas em R$; valores de bid cap divergentes (R$ 5.000/dia com limite R$ 1.000 × "50k").
- **Taxonomias de criativo** (4 tipos de impacto × 12 formatos + 4 ganchos) sem ponte; **hook com preço** tem 4 regras diferentes.
- **Lacunas críticas:** capital de giro e repasse do gateway; IVA/OSS e DDP × DDU; trocar de fornecedor; private label e amostras; edição de vídeo; custo de creator/influenciador; disputa de chargeback no Shopify Payments.
