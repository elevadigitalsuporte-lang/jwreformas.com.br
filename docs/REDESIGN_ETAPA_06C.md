# Etapa 06C | Diagnóstico final de LCP

O elemento final de LCP foi a foto `.painting-lcp`: JPEG de 360 px em mobile (390 px de viewport) e JPEG de 720 px em desktop (1440 px). A tabela usa Chromium, cache frio, DPR 1, altura 900 px, 80 ms de latência emulada, 4 Mb/s de download, CPU 2× e movimento reduzido. Os tempos são amostras diagnósticas, em ms. A versão pública foi medida na Vercel. O preview respondeu 302 sem login, então a decomposição do preview foi medida no pacote local de bytes verificados.

| Versão e tela | TTFB | Atraso até a requisição | Download | Atraso após download | LCP |
|---|---:|---:|---:|---:|---:|
| Produção, mobile | 211 | 59 | 281 | 821 | 1372 |
| Produção, desktop | 188 | 49 | 406 | 701 | 1344 |
| Etapa 06B, mobile | 82 | 52 | 287 | 2395 | 2816 |
| Etapa 06B, desktop | 82 | 40 | 477 | 2237 | 2836 |

A fase dominante foi o atraso entre o fim da transferência e a pintura. CSS e Manrope terminaram de baixar antes da foto nos dois cenários. A primeira pintura também apareceu tarde nos cenários lentos. A foto vem no HTML com `fetchpriority="high"`, sem animação de entrada. Forçar decodificação síncrona ou simular CSS inline não levou o LCP abaixo de 2,5 s e a interceptação do HTML alterou o TTFB. O atraso também apareceu com o JS ou a fonte suprimidos nas amostras com pintura observável. Assim, os testes localizam a fase dominante, mas não demonstram uma causa específica corrigível no código. Dois ensaios tiveram observações incompletas de pintura, tratadas como amostras inválidas.

Sem desacelerar a CPU, com os mesmos parâmetros de rede, a comparação local registrou 1,57 s na Etapa 06 e 1,63 s na 06B em mobile. Em desktop a 06B registrou 1,42 s, e a amostra da Etapa 06 não produziu uma entrada LCP válida. Esses valores são observações de laboratório, sem extrapolação para dados de campo. A comparação de volume sob o mesmo teste foi de 284 → 117 KiB em mobile e 500 → 207 KiB em desktop. CLS na 06B foi abaixo de 0,001 em ambos.

Os WebP avaliados para o hero pesam 55,7 KiB (360 px) e 91,5 KiB (540 px), contra 38,5 e 76,3 KiB dos JPEGs. A versão WebP de 720 px da Etapa 06B também ficou maior que o JPEG. A implementação, a tipografia e as imagens aprovadas foram mantidas.

Checagem estrutural: nove rotas, 40 CTAs, H1 e metadados, canonical, schema e candidatos responsivos aprovados. Empacotamento e três testes de rastreamento aprovados. Os 57 arquivos públicos do pacote conferem por SHA-1 com o preview READY `dpl_BUmQY2p6Z3fzpo3Y6niiFHYYYVNf`. A cobertura de galeria, filtros e ampliação da Etapa 06B continua aplicável ao mesmo pacote. Nenhuma campanha ou evento real do WhatsApp foi acionado nesta etapa.

[Preview protegido](https://jwreformaspagina-o2kwc2t80-elevadigitalsuporte-langs-projects.vercel.app/). Produção e rollback: `dpl_9k1pAZQm3ujXSu81NPCfaszjUZdz`, confirmado no alias público.

GO técnico com ressalva para publicação autorizada: o pacote cumpre as metas de volume e estabilidade, e os testes não justificam uma alteração adicional que preserve a experiência. A referência de LCP de 2,5 s não foi atingida com CPU 2×. O LCP hospedado da nova versão permanece por confirmar com sessão autenticada ou em uma verificação pública autorizada.
