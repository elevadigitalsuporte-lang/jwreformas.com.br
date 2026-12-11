# Etapa 07B | Consolidação do release

Produção em [jwreformaspagina.vercel.app](https://jwreformaspagina.vercel.app/), projeto `jwreformas_pagina`. Deployment homologado em produção `dpl_7kz5UphKfsawiDYhXDJjuR846Yhj`. Tag `jw-premium-2026.12.11` aponta para o commit de aplicação `8a9d3e8`. O relatório da publicação está no commit `e9f5cfc`.

## Manutenção e publicação

1. Trabalhar em branch e revisar as alterações em `config/`, no gerador ou nos componentes compartilhados. Executar `python scripts/build.py`, `python scripts/check.py`, `node --test --test-isolation=none tests/tracking.test.cjs` e `node scripts/package.mjs`. Os arquivos estáticos gerados fazem parte da versão.
2. Enviar apenas o conteúdo público de `dist/` e a configuração de hospedagem aplicável a um preview protegido do mesmo projeto Vercel. Registrar o commit e o deployment, conferir o conteúdo e homologar.
3. Antes de uma publicação autorizada, registrar o deployment atual do alias, promover o preview aprovado no projeto existente e conferir acesso público, rotas, SEO, portfólio, orçamento e consentimento. A promoção pode gerar um novo deployment de produção. Conferir o artefato servido com o pacote aprovado.
4. Em falha crítica, restaurar o último deployment estável pelo Instant Rollback da Vercel e conferir o alias público. Para esta publicação, o ponto de retorno registrado é `dpl_9k1pAZQm3ujXSu81NPCfaszjUZdz`. Confirmar o alvo antes de usar em uma futura publicação.

## Branch principal

A atualização de `main` seria fast-forward a partir de `cebd883`. O projeto Vercel atual não está vinculado ao GitHub, mas o histórico do repositório mostra deployments de produção em outros projetos. A sessão atual não permite consultar os webhooks do repositório. A atualização de `main` fica pendente até confirmar quais branches as integrações históricas observam e se ainda estão ativas. A consolidação usa a branch de trabalho e a tag do release.
