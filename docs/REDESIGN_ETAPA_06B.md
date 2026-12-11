# Etapa 06B | Desempenho e homologação

[Preview protegido](https://jwreformaspagina-o2kwc2t80-elevadigitalsuporte-langs-projects.vercel.app/) · `dpl_BUmQY2p6Z3fzpo3Y6niiFHYYYVNf` · READY.

O hero mantém o JPEG original da versão aprovada e a prioridade alta. O teste WebP a 90% não reduziu o hero em resolução integral. A home ativa as miniaturas a 220 px da área visível, reserva as mesmas proporções e oferece galeria com JavaScript desativado. O portfólio usa variantes responsivas em WebP, e a ampliação continua usando os JPEGs de maior resolução. Manrope mantém um único WOFF2 latino local de 24 KiB. O preload existente foi preservado e apareceu uma única vez na rede.

Playwright/Chromium, mediana de três sessões novas por cenário, cache desativado, DPR 1, altura 900 px, latência simulada de 80 ms, 4 Mb/s de download, CPU 2× mais lenta, sem rolar e antes de aceitar medição. A produção foi medida no alias público e os previews pelos respectivos pacotes locais. Compressão, infraestrutura e latência real dos servidores diferem. A nova versão teve os 58 hashes do pacote conferidos na API da Vercel. O acesso anônimo retornou 302. O teste HTTP autenticado deste preview encontrou a tela de proteção e a credencial temporária foi revogada.

| Tela | Versão | Transferência | Volume descompactado | LCP | CLS |
|---|---|---:|---:|---:|---:|
| 390 px | Produção | 100 KiB | 119 KiB | 1,43 s | 0 |
| 390 px | Etapa 06 | 284 KiB | 282 KiB | 2,92 s | 0 |
| 390 px | Etapa 06B | 117 KiB | 115 KiB | 2,88 s | 0 |
| 1440 px | Produção | 448 KiB | 467 KiB | 1,39 s | 0,0122 |
| 1440 px | Etapa 06 | 500 KiB | 497 KiB | 2,94 s | 0,0003 |
| 1440 px | Etapa 06B | 207 KiB | 205 KiB | 2,98 s | 0,0003 |

A medição anterior era uma leitura logo após o carregamento inicial. Nesta rodada, a janela adicional para observar LCP capturou também duas imagens antecipadas em produção desktop. Usar a mesma coluna e rodada para comparar. Lighthouse indisponível. O LCP da nova versão excede 2,5 s no laboratório simulado e precisa ser conferido em condições equivalentes na Vercel antes da promoção.

Build, nove rotas, 40 CTAs e três testes de rastreamento aprovados. Testes em 390 e 1440 px confirmaram que faces da galeria não carregam no início, aparecem ao rolar, respondem aos filtros e ampliam com retorno de foco. A galeria continua acessível sem JavaScript.

Rollback de produção: `dpl_9k1pAZQm3ujXSu81NPCfaszjUZdz`, deployment ativo no alias público. Se houver falha crítica após uma futura promoção, confirmar o alvo anterior e usar Instant Rollback no projeto existente. O preview da Etapa 06 também segue disponível para comparação, `dpl_A8VSSYMfHKqNaiog3rqRrkpbzo1F`.
