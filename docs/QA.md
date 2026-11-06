# Validação — 06/11/2026

## Resultados executados

- `python scripts/build.py`: nove páginas geradas com sucesso.
- `python scripts/check.py`: nove páginas, títulos e descrições únicos, H1 único, canonicals, JSON-LD, caminhos, âncoras, imagens e 39 CTAs de WhatsApp aprovados.
- `node --test --test-isolation=none tests/tracking.test.cjs`: 3/3 testes aprovados. Recusa não carrega GTM nem envia clique; aceite carrega um único contêiner; evento não contém mensagem ou telefone; callback/timeout não navegam duas vezes; retirada interrompe eventos e recarrega a página. O modo padrão do runner encontrou restrição de criação de processos nesta máquina; execução sem isolamento passou.
- `node --check assets/site.js`: sintaxe válida.
- `node scripts/package.mjs`: pacote público preparado em dist, sem scripts, testes ou documentação.
- HTTP local: todas as nove rotas do sitemap retornaram 200.
- Navegador: nove páginas × 360, 390, 768, 1024 e 1440 px (45 combinações), sem overflow horizontal, H1 único e nenhuma imagem quebrada dentre as carregadas. Todos os arquivos de imagens, inclusive lazy, também tiveram existência verificada pelo check estrutural. Sem erros ou avisos no console consultado.
- Interações no navegador: menu mobile abre e fecha com Escape; lightbox abre e fecha com Escape; pergunta frequente expande. Foco e rótulos presentes; dialog nativo mantém navegação de teclado e retorna foco ao disparador.
- Contraste calculado das seis combinações principais: mínimo 5,19:1, acima de 4,5:1 para texto normal.
- Criativos Ads: seis títulos gerais, dez específicos (selecionar por grupo, máximo 15 por anúncio) e quatro descrições verificados com limites de 30/90 caracteres.
- `git diff --check`: sem erros.

## Desempenho e limites

Sem fonte remota, framework, biblioteca de ícones ou dependência de runtime. Fotos otimizadas em JPEG de 71–312 KB, dimensão máxima de 1200 px. Originais preservados; nenhuma miniatura 150×150 ampliada no portfólio. JPEG foi usado com o codificador local disponível, sem instalar dependências de imagem. Hero prioritário e imagens fora da dobra com lazy loading, dimensões declaradas, movimento reduzido respeitado.

Lighthouse não estava instalado; não há pontuação Lighthouse ou medição de Core Web Vitals de campo. A checagem responsiva não substitui teste em dispositivos físicos. O fluxo até o destino WhatsApp foi validado por URLs e lógica de navegação; nenhuma mensagem foi enviada. A recepção de conversões em GTM/GA4/Ads ainda depende de acesso e testes nas contas reais.

Captura desktop local em `qa/home-desktop.jpg` (ignorada no Git). Nenhum teste altera produção. Ver `DEPLOYMENT.md` para evidências e limites da hospedagem e `GOOGLE_ADS_LAUNCH.md` para pendências comerciais.
