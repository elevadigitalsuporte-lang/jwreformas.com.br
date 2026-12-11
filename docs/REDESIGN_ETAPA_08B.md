# Etapa 08B | Homologação e publicação

A versão editorial da Etapa 08 foi publicada em 11 de dezembro de 2026 no projeto `jwreformas_pagina`. A home coloca pintura predial em primeiro plano com composição geométrica e tipografia. O portfólio conserva três registros do acervo da JW, com filtros e ampliação.

- Produção [jwreformaspagina.vercel.app](https://jwreformaspagina.vercel.app/), deployment `dpl_8SMZxmAtuoxQwev1mZycm38Gz1P8`, READY.
- [Preview protegido](https://jwreformaspagina-qqzdhg8g6-elevadigitalsuporte-langs-projects.vercel.app/), deployment `dpl_HWySnZpgZXRbBw6f5sVq1Hf9kyW4`.
- Código publicado `1516e566d52625fc0c92af0fce07fb365a812368`, branch `codex/premium-seo-ads`, tag `jw-editorial-2026.12.11`.

## Validação

O build, a verificação estrutural, o empacotamento e os testes automatizados de rastreamento passaram. O preview exigiu autenticação e os 58 arquivos do envio, incluindo a configuração de deploy, conferiram com o pacote local. A Vercel criou o deployment de produção a partir desse preview. Os 57 arquivos públicos conferiram byte a byte com o pacote original.

As nove rotas públicas e os 40 CTAs passaram. Canonical, sitemap, robots.txt, dados estruturados e recursos publicados conferiram. Foram reutilizados os testes responsivos locais de 360 a 1920 px.

O Playwright aprovou o menu mobile, os filtros, a ampliação da galeria com retorno de foco e o orçamento guiado. O teste interceptou o WhatsApp e conferiu o número e a mensagem contextual. Com a recusa de cookies, houve zero eventos. Após aceite, houve um carregamento do `GTM-MM2R96B3` e um evento `whatsapp_click` por clique testado. A recepção da conversão na conta Google Ads permanece pendente, pois o teste interceptou o carregamento externo do GTM.

## Desempenho da home em produção

Medianas de três visitas em Chromium por largura, com cache frio, altura de 900 px, DPR 1, latência emulada de 80 ms, download de 4 Mb/s, upload de 1 Mb/s, CPU limitada a 2× e movimento reduzido. A transferência inclui o HTML e os recursos do mesmo domínio antes da decisão de consentimento.

| Tela | Transferência anterior → atual | LCP anterior → atual | CLS atual | Elemento LCP |
|---|---:|---:|---:|---|
| Mobile, 390 px | 88 → 49 KiB | 2,87 → 2,69 s | 0,0177 | Parágrafo do hero |
| Desktop, 1440 px | 179 → 49 KiB | 2,86 → 2,90 s | 0,0015 | Título do hero |

O CLS ficou abaixo de 0,1. O LCP permanece acima da referência de 2,5 s nas condições de laboratório.

## Rollback

O deployment imediatamente anterior, `dpl_7kz5UphKfsawiDYhXDJjuR846Yhj`, foi registrado antes da promoção. Para restaurá-lo, use **Deployments → deployment anterior → Instant Rollback** no projeto `jwreformas_pagina`, ou execute:

```powershell
vercel rollback dpl_7kz5UphKfsawiDYhXDJjuR846Yhj --scope elevadigitalsuporte-langs-projects
```

Confira no painel o alias público e teste a home, o portfólio e o orçamento no domínio oficial após a reversão.
