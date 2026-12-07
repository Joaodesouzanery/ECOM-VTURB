# Minerador próprio + conexão com a Meta
Arquivos: `shopify_loja.py` (lê loja pública), `meta_adlib.py` (Biblioteca de Anúncios), `meta_insights.py` (sua conta), `minerar.py` (relatório). Teste sem rede: `python3 ferramentas/minerador/minerar.py lista.txt --fixture ferramentas/minerador/fixtures`.
## Token da Meta (passo a passo)
Veja `00-MANUAL/lacunas/meta-apis.md` e o guia abaixo. **Nunca cole o token no chat nem no GitHub.** Crie `.env` na raiz (já está no `.gitignore`): `META_ACCESS_TOKEN=...`
**Para a sua conta de anúncios (métricas):**
1. developers.facebook.com → *Meus apps* → *Criar app* (tipo Business/empresa). Anote o **ID do app** e o **Segredo do app** (Configurações → Básico).
2. business.facebook.com → *Configurações do negócio* → *Usuários* → **Usuários do sistema** → *Adicionar* (função Admin).
3. Nesse usuário: *Adicionar ativos* → **Contas de anúncios** → sua conta, com controle total (ou só leitura).
4. Associe o app ao negócio (Configurações do negócio → Contas → Apps) e instale-o para o usuário do sistema.
5. No usuário do sistema: **Gerar token** → escolha o app → marque `ads_read` → gerar. Prefira o token que expira em 60 dias (recomendação da Meta); renove a cada 60 dias.
6. Copie o token direto para o `.env` (sem passar por chat). Rode: `python3 ferramentas/minerador/meta_insights.py act_SEU_ID --dias 7`.
7. Vazou? Revogue no painel e gere outro.
**Para pesquisar concorrentes (Biblioteca de Anúncios):** use o mesmo app, e um token de usuário de quem tem a identidade verificada na Meta (os passos exatos de verificação não foram lidos da página oficial: ver `meta-apis.md`). Use `meta_adlib.py` com `META_TOKEN`. O país é obrigatório; anúncios comerciais só aparecem se alcançaram a UE.
