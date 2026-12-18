# Como ligar o Meta Ads ao Claude (só leitura) — passo a passo com cada tela

Feito pelo Aure em 18/12/2026. Serve para qualquer sócio repetir. Leva uns 15 minutos, uma vez só (a chave precisa ser renovada a cada 60 dias).

## REGRA NÚMERO 1: SÓ LEITURA
As campanhas da HellCAT são dos mentores (Grisi e Ian). **O Claude só lê. Nunca cria, pausa, edita, duplica ou apaga nada no Gerenciador de Anúncios.** A permissão usada (`ads_read`) só permite leitura, então mesmo por engano não dá para alterar. O objetivo é estudar e aprender com os números.

## O que você precisa antes
- Um Facebook com acesso à conta de anúncios da HellCAT (ver campanhas no Gerenciador).
- O ID da conta de anúncios da HellCAT: **1056633547374279** (conta "Hellcat", portfólio empresarial "Max E-comm 00").

### Como achar o ID da conta (se for outra conta)
1. Entre no Meta Business Suite (business.facebook.com).
2. No menu da esquerda, passe o mouse em **"Gerenciador de Anúncios"** e clique em **"Campanhas"**.
3. Olhe o endereço do site, na barra lá em cima: tem um trecho `act=` seguido de um número. Esse número é o ID. Outra forma: clique no nome da conta, no topo à esquerda, e o ID aparece embaixo do nome ("Identificação da conta de anúncios").

## Parte 1: virar desenvolvedor (grátis)
4. Abra uma aba nova (o "+" ao lado das abas) e entre em **developers.facebook.com**.
5. No canto **superior direito**, ao lado da lupa, clique em **"Começar"**.
   - Se você foi direto para o Explorador e apareceu a caixa "Inscreva-se como desenvolvedor do Facebook para começar", clique no botão azul **"Registrar"**. É o mesmo cadastro.
6. O cadastro tem 3 etapas (Register, Contact info, About you). Aceite os termos e confirme o telefone ou e-mail com o código.
7. Na etapa "About you" ("Qual das seguintes opções melhor descreve você?"), marque **"Proprietário/fundador"** (coluna da direita, 3º quadro) e clique no botão azul **"Concluir inscrição"** (canto inferior direito).

## Parte 2: criar o app
8. Você cai na tela **"Apps"** ("Nenhum app por enquanto"). Clique no botão verde **"Criar aplicativo"** (canto superior direito ou no meio da tela).
9. Tela **"Detalhes do app"**: em "Nome do app" escreva `HellCAT leitura`. O e-mail já vem preenchido. Clique em **"Avançar"** (azul, canto inferior direito).
10. Tela **"Casos de uso"**: marque a caixinha do 1º quadro, **"Criar e gerenciar anúncios com a API de Marketing"** (a caixinha fica no canto direito do quadro). Role até o fim e clique em **"Avançar"**. O nome assusta, mas quem limita o acesso é a permissão `ads_read`, escolhida depois.
11. Tela **"Empresa"** ("A qual portfólio empresarial você quer conectar o app?"): normalmente aparece "Nenhuma empresa disponível", porque o portfólio é dos mentores. Marque **"Ainda não quero me conectar a um portfólio empresarial"** e clique em **"Avançar"**. Isso não atrapalha a leitura.
12. Tela **"Requisitos"**: aparece "Nenhum requisito identificado". Clique em **"Avançar"**.
13. Tela **"Visão geral"**: confira (nome HellCAT leitura, caso de uso API de Marketing, nenhuma empresa) e clique no botão verde **"Criar aplicativo"** (canto inferior direito). Se pedir a senha do Facebook, digite.

13b. Abre o **Painel** do app ("Personalização do app e requisitos"). Não precisa publicar nem virar "Provedor de Tecnologia". Só confira: clique na 1ª linha, **"Personalizar o caso de uso 'Criar e gerenciar anúncios com a API de Marketing'"**. Na lista "Permissões e recursos", a linha **ads_read** deve estar como **"Pronto para teste"**. Se estiver, não clique em nada (se tiver botão "Adicionar", clique).

## Parte 3: gerar a chave de leitura
14. Abra **developers.facebook.com/tools/explorer** (Explorador da Graph API).
15. No painel da **direita**, em "App da Meta", escolha **HellCAT leitura**.
16. Em "Usuário ou Página", deixe **"Token do usuário"**.
17. Em "Permissões", clique em "Adicionar uma permissão", digite `ads_read` e selecione. **Só essa.** (Se `public_profile` já estiver lá, pode deixar.)
18. Clique no botão azul **"Generate Access Token"** e aceite a janela do Facebook (continuar / permitir).
19. O token (um texto longo que começa com `EAA`) aparece no campo "Token de acesso".

## Parte 4: fazer a chave durar 60 dias
20. Abra **developers.facebook.com/tools/debug/accesstoken** (Depurador de token de acesso).
21. Cole o token na caixa e clique em **"Depurar"**.
22. Role até o fim e clique em **"Estender token de acesso"**. Digite a senha se pedir.
23. Aparece um token novo embaixo. **Copie esse novo** (é o de 60 dias).

## Parte 5: guardar a chave no Claude (nunca no chat)
Dica: o token já pode vir com validade de ~2 meses (o Depurador mostra "Expira: há aproximadamente 2 meses"). Nesse caso não precisa estender.
24. No Claude, abra o projeto > **Configurações do projeto** > **Ambiente** > botão **"Editar"** (ao lado de "Default").
25. Abra **"Segredos de rede"** > **"+ Adicionar segredo"**.
26. Na janela "Adicionar segredo":
    - **Tipo de segredo:** deixe "Bearer".
    - **Sites permitidos:** `graph.facebook.com`
    - **Prefixos de caminho:** vazio.
    - **Cabeçalhos personalizados:** já vem "Authorization" e "Bearer". Cole o token só na caixa **"Valor"** (a 3ª), sem escrever "Bearer" de novo.
    - Clique em **"Adicionar"** e depois em **"Concluído"**.
27. Avise o Claude no chat: "chave salva". Ele testa na hora.

**Nunca cole o token no chat, no WhatsApp ou no GitHub.** Se vazar: developers.facebook.com > Meus apps > HellCAT leitura > remover acesso, e gere outro.

## Renovação
A chave atual (18/12/2026) vence por volta de **16/02/2027**; há lembrete agendado para 08/02. A chave vence em 60 dias. Repita as partes 3, 4 e 5 (o app já existe). O Claude avisa antes de vencer.

## O que o Claude faz com isso
Todo dia no aviso das 7h47: gasto, CPA, ROAS, CTR, CPM e compras de ontem, e o que chamou atenção. Tudo salvo em `Walter/`, para estudo do Aure e dos sócios.
