# Etapa 04 | Homologação e rollback

- Projeto Vercel: `jwreformas_pagina`, equipe `elevadigitalsuporte-langs-projects`.
- Preview protegido, READY: `dpl_UD2EUkDq8mP48N4hssZUQHVSkVHm`.
- Produção aprovada e publicada: `dpl_9k1pAZQm3ujXSu81NPCfaszjUZdz`, READY, no alias `https://jwreformaspagina.vercel.app/`.
- Deployment anterior, preservado para rollback: `dpl_JD5nw9MTfB8n1ZcBMjBCEX4xj7w1`.

## Evidências

As nove páginas, robots, sitemap e 15 recursos do preview foram baixados via acesso autenticado e comparados ao pacote local. A única diferença foi o script de feedback inserido pela Vercel nos HTML. A autenticação do ambiente Preview foi confirmada com resposta 302 para acesso anônimo. A credencial de automação criada pela CLI durante o teste foi revogada e a proteção foi conferida novamente.

Após a promoção, as nove rotas responderam sem login. Sitemap, robots e 13 recursos passaram na checagem pública. No Playwright mobile, os filtros exibiram 3, 5, 1 e 9 fotos, a galeria devolveu o foco ao fechar e o orçamento abriu o destino correto com a mensagem revisada. As requisições ao Google e WhatsApp foram interceptadas no teste. O evento foi observado no navegador após aceite e esteve ausente após recusa. Rollback desnecessário.

## Publicação e retorno

1. Após aprovação, conferir novamente o deployment que atende o alias público. Usar o preview acima como fonte da promoção, sem incluir mudanças locais posteriores.
2. Conferir o deployment definitivo após a promoção e testar o alias anônimo, as nove rotas, os recursos, os filtros, o orçamento e o consentimento. Validar o destino do WhatsApp sem enviar mensagem.
3. Se houver falha crítica nas rotas, no orçamento ou no consentimento, abrir **Vercel → jwreformas_pagina → Deployments** e executar **Instant Rollback** para `dpl_JD5nw9MTfB8n1ZcBMjBCEX4xj7w1`, desde que ele ainda seja o deployment anterior confirmado no passo 1. Depois, verificar o alias público e repetir os testes essenciais.
