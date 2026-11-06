# Hospedagem e homologação

> Produção temporária autorizada em 06/11/2026: https://jwreformaspagina.vercel.app/. Deployment `dpl_JD5nw9MTfB8n1ZcBMjBCEX4xj7w1`, READY, no projeto existente `jwreformas_pagina`. Origem central em `config/site.json`; executar `python scripts/build.py` após alterá-la. Autenticação limitada a previews, produção pública. Nove páginas, 13 recursos, robots/sitemap e agentes navegador/Googlebot/AdsBot aprovados sem login; WhatsApp aberto no navegador sem envio de mensagem. GTM respondeu 200 e carregou uma vez após consentimento; recepção nas contas permanece pendente. Domínio comercial, DNS e cPanel não alterados. Deployment anterior preservado para rollback: `dpl_84TwZvzjUdodzXZF9CCAxmE46jzK`.

> Atualização: consultar `PRODUCTION_PHASE04.md`. A verificação HTTP direta da Fase 04 encontrou redirecionamento comercial para `/cgi-sys/suspendedpage.cgi`; o alias Vercel antigo respondeu 200 público. As observações abaixo são o registro da fase anterior.

Inspeção em 06/11/2026. Nenhum deploy de produção, push, merge ou mudança de DNS realizado.

- Git: origin aponta para `elevadigitalsuporte-lang/jwreformas.com.br`; fetch executado, HEAD e origin/main sem divergência no início. Branch `codex/premium-seo-ads`.
- Vercel: projeto `jwreformas_pagina`, ID `prj_cTKIy6yUXAAqEj6W07EGAuRAHOUy`, equipe `team_lEcmWjs5zoaIGbEtrRpWjQmD`. Último deployment consultado READY, target production. Domínio listado: `jwreformaspagina.vercel.app`. O domínio `jwreformas.com.br` NÃO está vinculado a este projeto na lista consultada. SSO ativo para `all_except_custom_domains`. Esse endereço Vercel não é destino público aprovado para anúncios.
- O deployment consultado contém metadados do repositório `elevadigitalsuporte-lang/jwreformas.com.br`, branch `main`, commit `7975e6b4a95c0f9f23ceb4a16c91c752caa52d47`, mas sua origem é `cli`. Isso comprova relação com esse código, sem comprovar deploy automático por push.
- DNS público do domínio comercial: 104.21.51.87 e 172.67.177.249, endereços de proxy Cloudflare. A consulta web encontrou o site antigo acessível no domínio comercial. DNS público não revela o servidor de origem.
- `.cpanel.yml` aponta para `/home1/hg091871/public_html/`, evidência de fluxo cPanel. Isso não comprova que esse servidor ainda seja a origem ativa. É necessário conferir o registro de origem no painel Cloudflare e o domínio/document root no cPanel. Não houve acesso a esses painéis.
- Requisições HTTP diretas pelo terminal foram impedidas pelo proxy local da sessão; não são evidência de falha do domínio. A consulta web à URL Vercel falhou e a configuração de SSO foi confirmada pela API.

## Versão local e arquivos de publicação

Site estático, sem dependências de aplicação. HTML final está versionado; o gerador é opcional para manutenção:

```text
python scripts/build.py
python scripts/check.py
node --test --test-isolation=none tests/tracking.test.cjs
node scripts/package.mjs
python -m http.server 4173 --bind 127.0.0.1 --directory dist
```

`dist/` contém somente os arquivos públicos. A configuração Vercel usa esse pacote estático. `.cpanel.yml` copia uma lista explícita de arquivos públicos e pastas, excluindo scripts e documentação. Não usa exclusão ou sincronização destrutiva. Não foi executada no servidor.

Antes de subir: não copiar a pasta de trabalho inteira para o document root. Scripts, testes e documentação não devem ser públicos. O cPanel inclui os originais na pasta image para preservar os ativos; a Vercel publica apenas as imagens efetivamente usadas. Não há necessidade de instalar Node no servidor cPanel para servir os HTML já gerados.

Rotas são pastas com index.html, compatíveis com hospedagem estática e Apache com DirectoryIndex usual. Vercel redireciona `/index.html` para `/` e normaliza barras. `/lp.html` é mantida para compatibilidade. Não há redirecionamento forçado de HTTPS no Apache para evitar loops atrás de proxy; HTTPS/canonical host devem ser conferidos na origem existente. Canonicals e sitemap usam o domínio comercial. Preview deve permanecer fora da indexação e não ser enviado ao Google como destino comercial.

## Publicação e rollback (somente após autorização)

1. Confirmar a origem comercial e obter backup dos arquivos atuais e configuração do servidor. O commit anterior não substitui backup do servidor, que pode conter outros arquivos.
2. Homologar o conteúdo local; se for usado preview remoto, criar exclusivamente deployment preview, sem atribuir o domínio comercial nem promover produção. Não reduzir a proteção existente automaticamente.
3. Executar checks e empacotamento, publicar somente o pacote testado no ambiente confirmado e aprovado. Evitar push enquanto o efeito do cPanel/Git automático não estiver confirmado.
4. Validar nove URLs, recursos, CTAs, privacidade e Tag Assistant no domínio comercial, em sessão anônima.
5. Se houver regressão, restaurar o backup de arquivos do document root ou reatribuir o deployment de produção anterior no ambiente confirmado. Não usar reset destrutivo do checkout nem force push.

Pendências externas: origem Cloudflare/cPanel, vínculo Git da Vercel e automação cPanel, validação pública do release, auditoria e configuração GTM/Ads. A conta Google Ads não foi acessada. Campanha permanece inativa.
