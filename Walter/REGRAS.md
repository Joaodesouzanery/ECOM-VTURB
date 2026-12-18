# Regras da pasta Walter e do repositório

Combinado com o Aure em 16/12/2026. Vale para qualquer pessoa e para o Claude.

## 1. Onde fica o conhecimento do projeto

Todo conhecimento, ferramenta, decisão, teste, aprendizado e contexto do projeto **Dropshipping Global | Loja 1 (HellCAT) + Mentoria** vai para a pasta `Walter/`. Nada de documento solto em outro lugar.

- Cada estudo novo entra na fase certa (`F0` a `F7`) ou em `00-contexto/`, `ferramentas/` ou `referencias/`.
- Depois de criar um arquivo, adicione uma linha no índice `Walter/README.md`.
- Decisão tomada ou teste concluído: registre também em `00-contexto/decisoes-e-aprendizados.md`.
- Escreva em português simples, conclusão primeiro, com números reais e a fonte. Marque o que é **hipótese** e o que é **dado**.

## 2. O que pode ir direto na branch principal (sem PR)

- Criar ou editar arquivos **dentro de `Walter/`**.
- Corrigir erro de digitação ou link quebrado em qualquer lugar.

## 3. O que precisa de PR e aprovação do Nery (nunca direto na principal)

Qualquer mudança "séria" fora de `Walter/`:

- **Apagar, mover ou renomear** arquivos ou pastas que já existem.
- **Alterar conteúdo de outras pessoas** (00-MANUAL, 01-VTURB, 02-BASEX, 03-ECOM, 04-*, 05-GUSTAVO, 06-MARCA, 07-GRISI, skills).
- Mexer em **código e configuração**: `ferramentas/`, `skills/`, `.claude/`, `.obsidian/`, `.rag/`, `.gitignore`, `README.md` da raiz, `CLAUDE.md`.
- Reescrever o histórico (force-push, rebase da principal) ou apagar branches.
- Adicionar arquivo grande (mais de 20 MB) ou material pago de terceiros.

Como fazer: crie uma branch, abra um PR explicando o que muda e por quê, e espere o Nery aprovar. O Nery é o dono do repositório e publica direto; o Aure e os demais sócios abrem PR.

Dentro de `Walter/`, apagar ou mover um arquivo também pede um aviso antes ao Nery, porque outros links podem quebrar.

## 4. Nunca no repositório

- Senhas, tokens (Meta, Shopify), chaves de API, `.env`, dados de cartão.
- Dados pessoais de clientes (nome, e-mail, endereço, telefone).
- Prints com dados de cliente sem borrar.
