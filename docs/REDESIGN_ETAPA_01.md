# JW Reformas & Construções | Etapa 01

Direção comercial, conteúdo e composição da home para orientar a implementação da Etapa 02.

## Hierarquia comercial

| Nível | Oferta | Entrada na home | Destino |
|---|---|---|---|
| Principal | Pintura predial em Porto Alegre | Cabeçalho, abertura, seção dedicada e CTA final | `/pintura-predial/` para conhecer o serviço. WhatsApp para pedir orçamento |
| Complementar | Restauração de fachadas | Primeira da lista de serviços complementares | `/restauracao-de-fachadas/` |
| Complementar | Manutenção predial | Segunda da lista | `/manutencao-predial/` |
| Complementar | Impermeabilização | Terceira da lista | `/impermeabilizacao/` |
| Complementar | Reformas e obras corporativas | Quarta da lista | `/obras-corporativas/` |

Pintura residencial, comercial, interna, externa como modalidade autônoma e industrial são sugestões para avaliação comercial. Até confirmação, ficam fora da navegação, dos filtros, do orçamento guiado, dos metadados e do sitemap. A pintura de fachadas de condomínios e edifícios comerciais permanece descrita dentro de pintura predial, conforme a oferta já publicada.

## Abertura da home

| Elemento | Texto ou destino |
|---|---|
| H1 | Pintura predial em Porto Alegre |
| Texto de apoio | Pintura de fachadas para condomínios e edifícios comerciais, com atenção ao preparo da superfície e ao acabamento. |
| CTA principal | Pedir orçamento pelo WhatsApp |
| Link secundário | Conheça o serviço de pintura predial → `/pintura-predial/` |
| Foto proposta | `image/optimized/pintura.jpg`, derivada de `WhatsApp-Image-2025-06-12-at-01.10.01.jpeg` |
| Texto alternativo proposto | Profissional com acesso por cordas junto à fachada de um edifício. |
| Title proposto | Pintura predial em Porto Alegre \| JW Reformas |
| Meta description proposta | Pintura predial em Porto Alegre para fachadas de condomínios e edifícios comerciais. Conheça o serviço da JW e solicite orçamento pelo WhatsApp. |

**Mensagem inicial.** “Olá! Gostaria de solicitar um orçamento para pintura predial em Porto Alegre.” Manter o número já utilizado pelo site, `+55 51 98538-3120`. A home atribui o CTA principal a `pintura-predial`. O atendimento de outras demandas segue acessível pelas páginas complementares. Ao implementar, preservar `whatsapp_click` com `service`, `cta_location` e `page_path`, condicionado ao aceite e emitido uma vez por acionamento. O texto enviado ao WhatsApp fica fora do evento.

## Ordem e função das seções

1. **Cabeçalho.** Logotipo, Pintura predial, Outros serviços, Projetos e CTA de orçamento. No celular, logotipo e botão de menu. Os itens ficam disponíveis no menu em ordem equivalente.
2. **Abertura.** Serviço, cidade, tipo de imóvel, WhatsApp e fotografia real. O link secundário atende quem ainda precisa entender o escopo antes de conversar.
3. **Pintura predial.** Seção exclusiva com três pontos concretos: avaliação das condições da fachada, preparo da superfície e definição do acabamento. Remeter à página de serviço para detalhes.
4. **Trabalhos fotografados.** Uma seleção curta do acervo, com pintura em destaque e acesso à galeria completa. Identificar imagens pelo que mostram. Cliente, local, resultado e comparação entram quando documentados e autorizados.
5. **Serviços complementares.** Quatro links em lista editorial, com uma linha por oferta e sem disputar o botão principal da página.
6. **Como pedir orçamento.** Orientar o visitante a informar tipo de imóvel, região e necessidade. O WhatsApp direto é suficiente nesta fase. A seleção guiada entra na Etapa 03.
7. **Rodapé.** Repetir a ação de pintura no fechamento e manter telefone, links de serviço, política de privacidade e preferências de medição.

## Direção visual mobile-first

A linguagem parte de arquitetura editorial: imagem real em escala, fundo claro e tipografia com contraste entre títulos e texto. A fotografia vertical de pintura mostra uma frente de trabalho e oferece uma ligação direta com o serviço. Preservar profissional, cordas e plano de fachada no recorte. Validar o direito de uso antes de aprovar a foto para destaque. Derivados podem receber recorte e compressão mantendo o original intacto.

| Decisão | Celular | Desktop |
|---|---|---|
| Abertura | Uma coluna, nesta ordem: H1, apoio, CTA, link e início da foto. Testar a composição em 390 × 844 com página em primeira visita | Duas colunas, texto e imagem com alturas visualmente próximas. Legenda curta junto da fotografia quando agregar contexto |
| Tipografia | Georgia no título, inicialmente 36–42 px conforme a largura. Arial no corpo, 16–17 px, com entrelinha confortável | A mesma dupla, com título de 56–68 px conforme o espaço. Limitar a largura da coluna de texto |
| Espaçamento | Margens laterais de 20–24 px e separação de 48–64 px entre seções como ponto de partida | Margens de 56–80 px e áreas de respiro maiores entre blocos |
| Paleta | Marfim `#F5F2EC`, carvão `#28302F`, pedra `#DCD7CE` e bronze `#AB906C` | A mesma paleta. Reservar bronze para detalhes. Texto e botão principal em pares de alto contraste |
| Ações | Botão principal com área de toque mínima proposta de 48 px. Barra fixa quando o CTA da abertura sair da vista | CTA na abertura e no cabeçalho. Links de apoio com tratamento secundário |
| Consentimento | Painel compacto com aceitar, recusar e privacidade acessíveis. Reservar espaço para que painel e barra fixa não cubram o conteúdo ou o foco | Painel em região que preserve o CTA principal e a navegação na primeira visita |
| Movimento | Transições curtas de estado com suporte a `prefers-reduced-motion` | Mesmo comportamento. Fotos e conteúdo aparecem sem depender de animação |

**Esquema da primeira dobra.** Em celular: marca e menu → título → apoio → botão de orçamento → link para o serviço → foto. Em desktop: marca e navegação acima, texto e ação à esquerda, fotografia à direita. Testar também com fonte ampliada. O início da foto pode descer para manter o texto e a ação acessíveis.

## Critérios para avaliar a implementação

- Em 360, 390, 768, 1024 e 1440 px, pintura predial lidera a abertura e o CTA aponta ao atendimento de pintura. Em 390 × 844, conferir primeira visita, recusa e aceite sem sobreposição do CTA pelo banner. Conferir foco de teclado e ausência de rolagem horizontal.
- As nove rotas seguem disponíveis. A home, a página de pintura e a landing têm funções distintas. A eventual mudança de foco da landing de anúncios deve ser validada com a pessoa responsável pelas campanhas antes da publicação.
- Fotos preservam os originais. Verificar enquadramento, texto alternativo e tamanho entregue em cada largura. Usar variantes responsivas na implementação.
- Novas modalidades permanecem internas. Antes e depois fica condicionado a pares reais e autorizados. O orçamento guiado entra na Etapa 03.
- Comparar menu, consentimento e acionamento do WhatsApp com a versão atual em homologação. Conferir destino e parâmetros do evento sem precisar enviar uma mensagem.
