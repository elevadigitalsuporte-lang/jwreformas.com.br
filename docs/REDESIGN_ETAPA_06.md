# Etapa 06 | Homologação do redesign premium

- [Preview protegido](https://jwreformaspagina-fdnkztsty-elevadigitalsuporte-langs-projects.vercel.app/) · `dpl_A8VSSYMfHKqNaiog3rqRrkpbzo1F` · READY.
- Projeto `jwreformas_pagina`, equipe `elevadigitalsuporte-langs-projects`.
- Produção atual e candidato a rollback `dpl_9k1pAZQm3ujXSu81NPCfaszjUZdz`, confirmado no alias `jwreformaspagina.vercel.app`.

O acesso autenticado retornou as nove páginas, sitemap, robots e os recursos do pacote. Os 28 arquivos conferem com a versão local, descontado o script de feedback inserido pela Vercel. A credencial temporária de teste foi revogada. Uma nova requisição anônima ao preview retornou 302.

Reaproveitada a matriz Playwright da Etapa 05 de nove rotas em 360, 390, 768, 1024, 1440 e 1920 px, com o mesmo pacote de aplicação. Menu, filtros, lightbox por teclado e retorno de foco, orçamento e destino de WhatsApp passaram. A abertura manteve o CTA acessível com o painel de consentimento presente e respeitou movimento reduzido. O cenário de orçamento emitiu um único `whatsapp_click` após aceite. Os três testes de rastreamento e a checagem estrutural passaram. A recepção no Google Ads permanece pendente.

O contraste calculado nos principais pares de texto ficou entre 6,52:1 e 15,88:1. A borda dos campos sobre branco atingiu 4,24:1. A verificação foi amostral e incluiu teclado, foco e movimento reduzido.

## Volume inicial da home

Playwright em contexto novo, altura de 900 px, sem rolar e antes do aceite. Valores de HTML e recursos próprios descompactados observados após o carregamento inicial. O redesign foi servido localmente com o pacote conferido no preview. Os resultados medem volume de conteúdo, sem comparar latência entre localhost e Vercel.

| Largura | Produção | Redesign |
|---|---:|---:|
| 390 px | 115 KiB | 278 KiB |
| 1440 px | 168 KiB | 493 KiB |

A fonte adiciona 24 KiB. O navegador também antecipou uma foto da galeria em mobile e duas em desktop, o maior componente da diferença. Pendência de lançamento: revisar entrega responsiva e o volume das imagens fora da primeira dobra, e repetir a medição em condições equivalentes. Não houve medição de Core Web Vitals de campo.

## Publicação e rollback

GO para revisão visual do preview. NO-GO para promoção imediata até resolver ou aceitar expressamente o aumento de volume inicial. A publicação depende de aprovação.

Antes da promoção, confirmar novamente o deployment do alias público. Se a nova versão apresentar falha crítica nas rotas, no orçamento ou no consentimento, usar **Vercel → jwreformas_pagina → Deployments → Instant Rollback** para `dpl_9k1pAZQm3ujXSu81NPCfaszjUZdz`, desde que continue sendo o último deployment estável confirmado. Em seguida, verificar o alias público sem login e repetir os testes de rotas, portfólio, orçamento e consentimento.
