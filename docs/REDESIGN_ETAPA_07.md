# Etapa 07 | Publicação definitiva

**GO em produção.** O redesign homologado está público em [jwreformaspagina.vercel.app](https://jwreformaspagina.vercel.app/), no projeto `jwreformas_pagina`.

- Preview de origem `dpl_BUmQY2p6Z3fzpo3Y6niiFHYYYVNf`.
- Deployment definitivo `dpl_7kz5UphKfsawiDYhXDJjuR846Yhj`, READY. A promoção nativa recriou o deployment no ambiente de produção a partir do preview homologado.
- Release versionado no commit local `8a9d3e8fab50cb34f23bb75fe2e0ebd24927d00e`, branch `codex/premium-seo-ads`. Os 57 arquivos públicos servidos coincidem com o artefato aprovado. Os arquivos do commit correspondem ao pacote, considerando as quebras de linha do checkout Windows.
- O projeto Vercel não tem repositório Git vinculado. No GitHub, a consulta retornou apenas `main` em `cebd8832bf261b230a051105143ae26bf48d7e35`. O release fica na branch local.

## Validação

As nove rotas e os 40 CTAs públicos passaram. Canonical, sitemap, robots, dados estruturados, imagens, CSS, JS e fonte correspondem ao pacote. A versão respondeu sem login e sem `noindex` no teste público. Build, checagem estrutural e os três testes de rastreamento passaram.

O Playwright aprovou menu mobile, carregamento progressivo, filtros do portfólio, ampliação por teclado com retorno de foco e revisão do orçamento. O teste interceptou o destino do WhatsApp, verificou o número e a mensagem e não enviou nenhuma mensagem. A recusa não carregou GTM nem registrou clique. Após aceite, o teste observou um carregador GTM e um evento `whatsapp_click` com `pintura-predial`, `guided_quote` e `/`. O GTM externo foi interceptado neste teste de regressão, portanto a recepção da conversão no Ads continua pendente.

## Desempenho hospedado

Medianas de três visitas Chromium por largura, cache frio, altura 900 px, DPR 1, RTT emulado de 80 ms, download de 4 Mb/s, upload de 1 Mb/s, CPU 2× e movimento reduzido. Medições no alias público antes do aceite. A primeira tentativa de coleta não registrou a imagem LCP dentro do tempo de espera. A repetição capturou a pintura nos seis cenários.

| Tela | Transferência | LCP | CLS |
|---|---:|---:|---:|
| 390 px | 88 KiB | 2,87 s | 0 |
| 1440 px | 179 KiB | 2,86 s | 0,00032 |

A foto do hero foi o elemento LCP. Transferência e CLS cumprem as referências. A ressalva de LCP sob CPU limitada foi aceita antes da promoção. As medições são de laboratório.

## Rollback

`dpl_9k1pAZQm3ujXSu81NPCfaszjUZdz` permanece disponível como versão estável anterior. Não houve falha crítica e o rollback foi desnecessário. Se necessário, usar Instant Rollback no projeto existente e conferir novamente o alias público, as rotas e o orçamento.
