# Fase 04 — infraestrutura e preparação de produção

Verificação em 06/11/2026, aproximadamente 13h06 (America/Sao_Paulo). A versão premium aprovada permanece no commit `2d4d760d8f5796d1d6759d9d882429579a75816f`. Nenhum arquivo público do site foi reformulado nesta fase.

## Resultado ao vivo e bloqueio comercial

As requisições GET diretas, com TLS validado, mostraram:

| Entrada | Cadeia observada |
|---|---|
| http://jwreformas.com.br/ | 301 → HTTPS → 302 → `/cgi-sys/suspendedpage.cgi` → 200 HTML |
| https://jwreformas.com.br/ | 302 → `/cgi-sys/suspendedpage.cgi` → 200 HTML |
| http://www.jwreformas.com.br/ | 301 → HTTPS no mesmo host → 302 → `/cgi-sys/suspendedpage.cgi` → 200 HTML |
| https://www.jwreformas.com.br/ | 302 → `/cgi-sys/suspendedpage.cgi` → 200 HTML |
| robots.txt, sitemap.xml, lp.html no domínio comercial | 302 → mesma página de hospedagem |
| https://jwreformaspagina.vercel.app/ | 200 público, versão antiga do site, Server Vercel |

O título da página final comercial é “Hospedagem de Sites | Página não encontrada”. O caminho de suspensão é evidência forte de uma origem cPanel/WHM ou comportamento equivalente, mas não comprova o provedor, o IP de origem, o motivo administrativo da suspensão ou a conta responsável. Uma consulta adicional direta à página de suspensão retornou 403, compatível com variação de proteção; não houve tentativa de contornar bloqueios.

O 200 final não significa que o site esteja funcionando: o conteúdo é a página da hospedagem. A resposta de busca web continha uma cópia antiga do site e não foi usada como prova de disponibilidade atual. Este achado substitui a observação anterior em DEPLOYMENT.md. Anúncios para o domínio comercial estão impedidos até a normalização da hospedagem e a publicação autorizada.

## DNS e Cloudflare

| Host | A | AAAA |
|---|---|---|
| jwreformas.com.br | 104.21.51.87; 172.67.177.249 | 2606:4700:3030::6815:3357; 2606:4700:3030::ac43:b1f9 |
| www.jwreformas.com.br | mesmos endereços | mesmos endereços |

NS da zona: `hadlee.ns.cloudflare.com` e `shane.ns.cloudflare.com`. Nenhuma resposta CNAME pública para os dois nomes; `www` não tem delegação NS própria na consulta. Isso não revela o tipo/conteúdo cadastrado internamente: registros proxied e flattening podem ocultar o destino.

Cabeçalhos comerciais: `Server: cloudflare`, `CF-RAY` no POP GRU, `cf-cache-status: DYNAMIC` (BYPASS na primeira resposta de robots.txt). Não foi observado loop. Não houve normalização de www para o host sem www nas cadeias verificadas. Não foi observado HSTS nas respostas comerciais amostradas. Cookies e valores de sessão foram excluídos dos arquivos de evidência.

TLS público válido nos dois hosts, TLS 1.3. Emissor Google Trust Services / WE1; SAN `jwreformas.com.br` e `*.jwreformas.com.br`; validade de 22/09/2026 a 21/12/2026. Este é o certificado da borda; não informa certificado nem modo TLS entre Cloudflare e origem. Full/Full (strict)/Flexible, regras de origem e regras de redirecionamento só podem ser confirmadas no painel. Nenhuma configuração foi alterada.

Evidências locais sem segredos: `qa/infra-public.json` e `qa/infra-dns.json` (ignoradas no Git). Os IPs acima são borda Cloudflare e NÃO são o servidor de hospedagem.

## Git e processo de publicação

- Branch local inicial `codex/premium-seo-ads`, HEAD `2d4d760`, sem alterações pendentes no início. Remoto GitHub; apenas `main` existia na consulta remota, SHA `cebd8832bf261b230a051105143ae26bf48d7e35`.
- GitHub Actions: zero workflows. Webhooks do repositório: lista vazia. `.github` inexistente na consulta remota. Não foram consultados nem expostos segredos.
- Há histórico de deployments GitHub em três ambientes Vercel de outra conta: `jwreformas-com-br`, `jwreformas` e `jwreformaseconstrucoes`. Um status público aponta para a equipe `igoralvaresads-9628s-projects`. Esses projetos não são acessíveis na equipe Vercel conectada nesta sessão. O histórico não comprova que as integrações continuam ativas, mas impede garantir que um push não tenha consumidores externos.
- O projeto acessível `jwreformas_pagina`, ID `prj_cTKIy6yUXAAqEj6W07EGAuRAHOUy`, não aparece como Git-linked na consulta de contexto da equipe. Último deployment consultado anterior a esta fase é produção READY, origem CLI. O domínio comercial não está na lista de domínios desse projeto.
- Correção da interpretação anterior: apesar do SSO `all_except_custom_domains`, o alias `jwreformaspagina.vercel.app` respondeu 200 anônimo na verificação direta. Isso não garante que uma URL de deployment preview seja pública.
- `.cpanel.yml` aponta para `/home1/hg091871/public_html/` e copia arquivos explicitamente. É configuração de cópia, sem backup e sem troca atômica. Não foi executada. A simples presença do arquivo não conecta o GitHub ao cPanel.
- No fluxo cPanel padrão, push direto ao repositório gerenciado pelo cPanel pode disparar deploy; pull do GitHub usa Update from Remote e Deploy HEAD Commit, salvo automação adicional. Cron Jobs e branch ativa precisam ser conferidos no painel.

**Push não realizado nesta fase:** a autorização do usuário está condicionada a não acionar produção; falta confirmar os consumidores da outra conta Vercel e as automações do cPanel. Não foi criado PR, não houve merge nem push na main. Isso é uma limitação de evidência, não uma alegação de que todo push dispara produção.

Fontes operacionais: [deploy cPanel](https://docs.cpanel.net/knowledge-base/web-services/guide-to-git-set-up-deployment/), [cron de deploy cPanel](https://docs.cpanel.net/knowledge-base/web-services/guide-to-git-set-up-deployment-cron-jobs/), [proxy Cloudflare](https://developers.cloudflare.com/dns/manage-dns-records/troubleshooting/exposed-ip-address/).

## Pacote aprovado

### Preview isolado criado

Deployment `dpl_DofMQCrTCiH3MLAWeazRHUvWV1uq`, READY, target `null` (preview), sem aliases de produção:

https://jwreformaspagina-m9fenhtcq-elevadigitalsuporte-langs-projects.vercel.app/

Os 24 arquivos públicos do pacote foram enviados diretamente pela API, sem Git/push. O preview acrescenta apenas uma configuração de hospedagem própria, com cabeçalho `X-Robots-Tag: noindex, nofollow, noarchive`; não altera os arquivos públicos aprovados nem a configuração versionada de produção.

A requisição anônima respondeu 302 para o SSO Vercel: o preview está criado e pronto, mas exige login da equipe. Não há URL anônima de homologação liberada nesta fase. Nenhuma proteção foi desativada e nenhum token de compartilhamento foi divulgado. Não foi possível verificar as páginas por HTTP autenticado com as ferramentas locais existentes sem criar acesso compartilhado ou instalar CLI; a confirmação é de build READY e integridade do pacote, não de navegação pública completa. O alias antigo continua separado; a consulta pós-criação de deployments de produção mantém `dpl_84TwZvzjUdodzXZF9CCAxmE46jzK` como o último de produção. Não houve promoção.

Na API Vercel, o campo `target` deve ser omitido para preview (retorno `null`); a primeira requisição com literal `preview` foi rejeitada sem criar deployment. A requisição corrigida gerou o único preview descrito acima. [Contrato da API](https://vercel.com/docs/rest-api/deployments/create-a-new-deployment).

Execute `python scripts/prepare_release.py` para preparar `releases/jw-premium-2d4d760.zip`, `manifest.json` e checksum SHA-256. O script compara cada um dos 24 arquivos públicos com os bytes canônicos do commit aprovado, tolerando apenas normalização de finais de linha do checkout Windows antes de usar o blob original. Também confere a integridade do ZIP.

SHA-256 do ZIP preparado nesta fase: `679e0eeb995c71c701e033177f1d2feea5ed2c2ec9d05356b7ca7c4661e40e70`.

O pacote contém nove páginas, CSS/JS, imagens usadas, sitemap e robots. Não contém `.git`, scripts, relatórios, credenciais, testes nem configuração do cPanel. A checagem estrutural essencial foi executada: nove páginas e 39 CTAs aprovados; recursos CSS/JS, imagens, política, sitemap e links internos presentes. Não foram repetidos redesign, auditoria SEO, Lighthouse ou testes responsivos já aprovados.

As nove páginas incluem `/assets/site.js` uma vez. Esse arquivo contém o único carregador de `GTM-MM2R96B3`, dependente do aceite, e o evento `whatsapp_click` com `service`, `cta_location`, `page_path`. Não há validação na conta GTM/GA4/Ads nem nova promessa de lead por clique.

## Publicação cPanel — procedimento condicionado à confirmação da origem e autorização

1. Resolver com o provedor o estado da conta que serve o domínio. Não substituir arquivos para tentar contornar suspensão. Confirmar que `/home1/hg091871/public_html/` é realmente o document root ativo; se não for, não executar `.cpanel.yml`.
2. Registrar o document root, redirects, `.htaccess`, precedência DirectoryIndex (index.html/index.php), regras Cloudflare, branch e automações atuais. Verificar que URLs com pastas reais não são interceptadas por redirecionamento global. Não compartilhar regras com senhas.
3. Criar backup completo do document root, inclusive arquivos ocultos e uploads. Se houver aplicação/banco no ambiente, preservar também banco e configuração. Guardar o backup fora do document root e validar extração. Registrar a lista de arquivos existentes que colidem com o manifesto do release e seus hashes. Nenhuma cópia foi obtida do servidor nesta fase.
4. Extrair o ZIP em uma pasta de staging fora do document root. Conferir SHA-256 e manifesto. Não copiar o checkout inteiro e não excluir o conteúdo existente.
5. Após aprovação explícita, publicar imagens/CSS/JS e páginas internas primeiro. Para cada arquivo, copiar para nome temporário no mesmo filesystem e renomear para o destino final somente após conferir o hash. Substituir `index.html` por renomeação por último entre os HTML; publicar robots/sitemap depois das páginas. Preservar todos os demais arquivos, uploads, index.php e `.htaccess`. Se DirectoryIndex exigir ajuste, tratar como mudança de produção separada e aprovada.
6. Conferir de fora do painel o conteúdo das nove rotas, MIME de robots/sitemap, CSS/JS, imagens, privacidade e destino dos CTAs, com e sem www, sem aceitar um 200 de suspensão como sucesso. Validar também regras de host/HTTPS no ambiente confirmado. Limpar cache apenas dos recursos alterados se necessário e autorizado; não alterar DNS.
7. Validar Tag Assistant e contas antes de ativar Ads. Caso qualquer etapa prévia falhe, não iniciar a cópia em produção. A estratégia reduz a janela de inconsistência, mas zero interrupção depende das capacidades reais da hospedagem, ainda não verificadas.

### Rollback sem perda de dados

Usar o inventário de colisões: restaurar somente os arquivos substituídos a partir do backup, também por arquivo temporário e renomeação, com a home por último entre HTML. Restaurar robots/sitemap anteriores. Não restaurar indiscriminadamente o backup sobre uploads ou dados que possam ter sido modificados depois. Arquivos novos exclusivos do release podem permanecer sem links até uma limpeza separada e aprovada; não excluir pastas inteiras. Se houve ajuste autorizado de regras, restaurar a versão salva. Revalidar o site e registrar o rollback. Nenhum reset/force push é necessário.

## Dados não secretos necessários — uma coleta de evidências

1. **Cloudflare → Websites → jwreformas.com.br → DNS → Records:** linhas de `@`/`jwreformas.com.br` e `www`, mostrando **Type, Name, Content/Target, Proxy status e TTL**. Compartilhar o IP/hostname real no campo Content; não exportar a zona inteira, tokens ou chaves.
2. **Cloudflare → SSL/TLS → Overview:** somente o modo de criptografia atual. Se houver regras que mudam a origem: **Rules → Origin Rules**, apenas as regras correspondentes a esses hosts, mostrando destino/porta/host. Para redirecionamentos: **Rules → Redirect Rules/Page Rules**, somente regras aplicáveis.
3. **Painel do provedor → conta/plano que hospeda o domínio:** nome do provedor e estado/motivo exibido para suspensão, ocultando dados financeiros e pessoais. **cPanel → Domains → Domains → jwreformas.com.br → Manage:** linha do domínio, document root e redirecionamento. Se aparecer como Primary/Main Domain, informar esse estado.
4. **cPanel → Files → Git Version Control → Manage → Pull or Deploy:** URL remota sem credenciais, Repository Path, branch ativa, último commit/deploy e opções de publicação. **cPanel → Advanced → Cron Jobs:** informar se há tarefas relacionadas a git, deploy, public_html ou UAPI; remover qualquer token/senha dos comandos antes de compartilhar.
5. Para liberar especificamente o push: **Vercel na conta igoralvaresads-9628s-projects → cada projeto JW listado → Settings → Git/Environments:** repositório conectado e Production Branch/tracking branch. Não desativar integrações nem compartilhar tokens. Os três nomes conhecidos constam acima.

Com essas evidências, é possível confirmar a origem, escolher o fluxo manual correto e decidir sobre push sem adivinhar infraestrutura.
