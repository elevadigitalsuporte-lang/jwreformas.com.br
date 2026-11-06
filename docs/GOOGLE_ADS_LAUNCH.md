# JW Reformas — lançamento de Pesquisa

Estado: site publicado na Vercel; campanha NÃO criada nem ativada. Acesso às contas e validação do contêiner ainda necessários. Destino temporário autorizado: https://jwreformaspagina.vercel.app/. Usar somente após validar o release público.

## Campanha e destinos

Nome: `JW | Pesquisa | Porto Alegre | Fachadas e Predial`.
Rede de Pesquisa; desabilitar inicialmente expansão para Display e parceiros para facilitar a leitura dos resultados. Idioma português. Localização inicial: município de Porto Alegre, opção de presença física, sem ampliar para outras cidades até confirmação de atendimento. Programação conforme disponibilidade real de resposta da JW. Orçamento diário e limite de CPC precisam ser aprovados pelo responsável na conta; não há investimento autorizado por este documento.

| Grupo | URL final no domínio comercial | Correspondência de frase | Correspondência exata |
|---|---|---|---|
| Restauração | https://jwreformaspagina.vercel.app/restauracao-de-fachadas/ | "restauração de fachadas porto alegre"; "reforma de fachada condomínio" | [restauração de fachadas porto alegre]; [reforma de fachada condomínio] |
| Pintura | https://jwreformaspagina.vercel.app/pintura-predial/ | "pintura predial porto alegre"; "empresa de pintura predial"; "pintura de fachada de prédio" | [pintura predial porto alegre]; [empresa de pintura predial] |
| Manutenção | https://jwreformaspagina.vercel.app/manutencao-predial/ | "manutenção predial porto alegre"; "empresa de manutenção predial" | [manutenção predial porto alegre]; [empresa de manutenção predial] |
| Impermeabilização | https://jwreformaspagina.vercel.app/impermeabilizacao/ | "impermeabilização predial porto alegre" | [impermeabilização predial porto alegre] |
| Corporativo | https://jwreformaspagina.vercel.app/obras-corporativas/ | "reformas corporativas porto alegre"; "reforma comercial porto alegre" | [reformas corporativas porto alegre]; [reforma comercial porto alegre] |

Priorizar os três primeiros grupos. A landing alternativa é https://jwreformaspagina.vercel.app/lp.html (validar URL final após eventual normalização da hospedagem). Não usar ampla antes de haver dados e negativas suficientes. As URLs só podem receber tráfego depois da publicação e verificação pública.

Negativas iniciais: emprego, vaga, salário, currículo, curso, apostila, tutorial, faça você mesmo, grátis, gratuito, download, tinta à venda, aluguel de andaime. Conferir termos de pesquisa e variantes regularmente; evitar negativar termos de manutenção que possam ter intenção comercial.

## Anúncios responsivos

Limites conferidos na documentação oficial em 06/11/2026: até 15 títulos de 30 caracteres, 4 descrições de 90 caracteres, caminhos de 15 caracteres. Cada linha abaixo é um recurso independente, combinável com os recursos gerais. Usar apenas títulos pertinentes ao grupo. Sem certificações, números de obras, avaliações gratuitas ou garantias não verificadas.

Títulos gerais:
- JW Reformas & Construções
- Condomínios em Porto Alegre
- Solicite Avaliação Técnica
- Conservação do Seu Edifício
- Conheça Nossos Serviços
- Fale com a JW pelo WhatsApp

Títulos específicos:
- Restauração de Fachadas
- Reforma de Fachada Predial
- Pintura Predial em POA
- Pintura de Fachadas
- Manutenção Predial em POA
- Conservação de Condomínios
- Impermeabilização Predial
- Avalie Sinais de Infiltração
- Reformas Corporativas em POA
- Renove Seu Espaço Comercial

Descrições gerais (usar com os títulos do serviço):
- Fachadas e manutenção para condomínios em Porto Alegre. Converse com a JW.
- Solicite uma avaliação. Escopo e condições definidos conforme as necessidades do imóvel.
- Conheça os registros de obras da JW e apresente sua demanda pelo WhatsApp.
- Planeje a conservação do edifício. Atendimento a condomínios e espaços comerciais.

Caminhos sugeridos por grupo: `fachadas/avaliacao`, `pintura/predial`, `manutencao/condominios`, `impermeavel/predial`, `reformas/corporativas`.

Recursos: sitelinks para Projetos, Pintura predial, Manutenção predial e Restauração de fachadas; frases de destaque Porto Alegre/RS, Atendimento a Condomínios e Avaliação do Escopo; snippet estruturado de serviços. Recurso de chamada com (51) 98538-3120 somente nos horários em que haja atendimento. Recurso de local apenas após vincular e verificar perfil empresarial real. Não inventar endereço.

## Lances e qualidade de conversão

Com ausência de histórico confiável, considerar Maximizar cliques com teto de CPC e orçamento controlado, acompanhando consultas, custo e contatos. Definir valores na conta com o anunciante. Clique no WhatsApp é uma microconversão e NÃO comprova conversa nem lead qualificado.

Criar inicialmente `Clique WhatsApp — site` como ação secundária, contagem Uma, sem valor financeiro inventado. Selecionar janela e atribuição segundo o ciclo comercial e opções disponíveis na conta. Não usar esse clique como única meta primária para otimizar aquisição de clientes qualificados. Evoluir para Maximizar conversões apenas depois de implementar e validar sinais reais de contato qualificado (por exemplo, importação offline com processo e consentimentos próprios). CPA desejado depende de histórico e viabilidade econômica reais. Não há captura ou armazenamento de GCLID neste projeto.

## Configuração exata do GTM

1. Abrir o contêiner existente `GTM-MM2R96B3`. Exportar versão de backup antes de alterar. O site só o carrega após consentimento; não adicionar outro snippet ou iframe nos arquivos.
2. Auditar todas as tags existentes, inclusive HTML personalizado. Remover duplicações e assegurar respeito a Consent Mode v2. O site define os quatro estados como denied antes do carregamento e os atualiza após a escolha. Medição e publicidade estão agrupadas em uma escolha opcional explícita. Recusa mantém a navegação e o WhatsApp disponíveis. Retirada recarrega a página sem GTM.
3. Criar variáveis de camada de dados (versão 2) `service`, `cta_location`, `page_path`.
4. Criar acionador Evento personalizado com nome exato `whatsapp_click`, todas as ocorrências. Não usar também clique genérico em wa.me: isso duplicaria a conversão.
5. Se houver propriedade GA4 real, configurar Google tag com seu identificador real. Criar tag GA4 Event `whatsapp_click` usando os três parâmetros. Não importar essa ação para Ads se a mesma conversão for enviada diretamente pelo Ads.
6. No Ads, criar ação de conversão de site para o clique. Copiar ID e rótulo reais para uma tag Google Ads Conversion Tracking no GTM, acionada por `whatsapp_click`. Configurar Google tag/Conversion Linker conforme a conta, com as verificações de consentimento apropriadas. Nunca preencher IDs de exemplo.
7. Exigir `analytics_storage` na medição e `ad_storage`, `ad_user_data`, `ad_personalization` conforme a tag de publicidade. Conferir controles nativos e adicionais de cada tag; HTML personalizado exige revisão específica. O site não substitui a auditoria de um contêiner externo mutável.
8. Não mapear Click URL, texto do link, telefone, mensagem ou parâmetros de consulta. Configurar o caminho sanitizado como localização de página quando aplicável. Desabilitar medição aprimorada de cliques de saída no GA4, ou revisar sua configuração para não recolher o href do WhatsApp (que contém mensagem e telefone empresarial). Não habilitar dados fornecidos pelo usuário nem enhanced conversions sem fluxo próprio validado.
9. Testar em Preview/Tag Assistant e só então publicar uma versão identificada do contêiner. Acesso à conta é indispensável para conferir tags existentes, IDs, permissões, cobrança e políticas. Não houve acesso nem publicação no GTM/Ads nesta tarefa.

## Procedimento de validação

- Em janela sem preferência armazenada, confirmar que nenhum pedido ao GTM ocorre antes da escolha. Recusar: nenhum GTM, nenhum evento de clique enviado; WhatsApp continua abrindo.
- Aceitar: exatamente um carregamento do contêiner. Clicar uma vez no CTA e conferir um único `whatsapp_click` no Tag Assistant com o serviço correto, localização e caminho sem query string. O site aguarda callback por até 800 ms antes de navegar; não espera indefinidamente por tags bloqueadas.
- Validar CTAs de hero, cabeçalho, rodapé de conversão e faixa mobile nas páginas de serviço e landing. Conferir destino `wa.me/5551985383120` e mensagem contextual. Não enviar mensagem para testar.
- Confirmar no GA4 DebugView/Ads Tag Assistant a recepção e consentimento, sem duplicidade por importação e tag direta. A interface do Ads pode levar tempo para atualizar o status.
- Retirar consentimento, verificar recarga e ausência de novas tags. Repetir após navegação e com bloqueador. O navegador pode manter cookies antigos: sua remoção pode ser feita nas configurações do navegador.
- Clique visto nos testes não equivale a conversa iniciada. Conferir contatos reais separadamente antes de avaliar custo por lead qualificado.

## Checklist antes de ativar

- [ ] Site homologado e publicado mediante autorização, com rollback disponível.
- [ ] Destino temporário Vercel público confirmado; domínio comercial fora desta campanha.
- [ ] HTTPS público, sem login, sem bloqueio ao Google AdsBot, URLs e política acessíveis.
- [ ] Destino comercial e cinco páginas de serviços retornando 200; normalização sem loops.
- [ ] Dados empresariais, escopos e condições confirmados pelo responsável.
- [ ] Consentimento e tags externas auditados e testados na conta.
- [ ] IDs e rótulos reais configurados, ação secundária e duplicidade revisadas.
- [ ] Criativos, região, orçamento, lances e faturamento revisados pelo anunciante.
- [ ] Aprovação do Google e status dos anúncios verificados. Nada foi ativado aqui.

Fontes: [especificações de Pesquisa](https://support.google.com/google-ads/answer/17092074?hl=pt-BR), [anúncios responsivos](https://support.google.com/google-ads/answer/7684791?hl=pt-BR), [Consent Mode](https://developers.google.com/tag-platform/security/guides/consent).
