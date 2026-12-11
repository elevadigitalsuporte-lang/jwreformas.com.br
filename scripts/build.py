"""Generate the buildless, portable site. Run: python scripts/build.py."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / 'config/site.json').read_text(encoding='utf-8'))['public_origin'].rstrip('/')
assert BASE.startswith('https://') and '/' not in BASE[8:], 'public_origin must be an HTTPS origin without a path'
SERVICES = json.loads((ROOT / 'config/services.json').read_text(encoding='utf-8'))
PRIMARY_SERVICE = SERVICES[0]['slug']
PHOTOS = {
 'hero':('WhatsApp-Image-2025-06-12-at-01.08.57-1149x1536 (1).jpeg','Fachada de edifício fotografada de baixo para cima',1149,1536),
 'fachada':('IMG-20250612-WA0023.jpg','Profissional trabalhando na superfície externa de um edifício',1197,1600),
 'pintura':('WhatsApp-Image-2025-06-12-at-01.10.01.jpeg','Profissional com acesso por cordas junto à fachada de um edifício.',720,1600),
 'manutencao':('IMG-20250612-WA0043.jpg','Andaimes e área de intervenção em fachada',899,1599),
 'reparo':('IMG-20250612-WA0019.jpg','Trabalho de conservação em superfície externa',720,1280),
 'corporativo':('IMG-20250716-WA0041.jpg','Vista externa de edifício com fachada clara e painéis de vidro',678,1280),
 'detalhe':('IMG-20250612-WA0055.jpg','Profissional realizando intervenção junto às janelas de uma fachada',1599,899),
 'residencial':('WhatsApp-Image-2025-06-12-at-00.51.59-1-1536x746.jpeg','Vista de imóvel com fachada clara e esquadrias de vidro',1536,746),
 'acabamento':('IMG-20250716-WA0040-768x749.jpg','Registro de superfícies de fachada em diferentes etapas de intervenção',768,749)
}
def photo_url(key): return '/image/optimized/'+key+'.jpg'

THUMBNAIL_SIZES = ('(min-width: 1600px) 480px, (min-width: 1000px) 32vw, '
                   '(min-width: 600px) 48vw, 90vw')
HOME_GALLERY_SIZES = ('(min-width: 1600px) 610px, (min-width: 761px) 40vw, '
                     '(min-width: 600px) 48vw, 90vw')

def thumbnail(key, deferred=False):
 _, alt, width, height = PHOTOS[key]
 candidates = [f'/image/optimized/{key}-{w}.webp {w}w' for w in (360, 540, 720) if w < width]
 candidates.append(f'{photo_url(key)} {width}w')
 # Mixed encodings are safe in srcset: the supported WebP derivatives are smaller,
 # and the retained full-resolution JPEG also serves the lightbox.
 sizes = HOME_GALLERY_SIZES if deferred else THUMBNAIL_SIZES
 attrs = f'alt="{escape(alt, quote=True)}" width="{width}" height="{height}" loading="lazy" decoding="async"'
 srcset = ', '.join(candidates)
 # Retain the full-size image at high pixel density with a same-ratio WebP candidate
 # only when it is smaller than the JPEG.
 efficient_full = {'fachada', 'manutencao', 'corporativo', 'residencial', 'acabamento'}
 if key in efficient_full:
  webp = ', '.join(candidates[:-1] + [f'/image/optimized/{key}.webp {width}w'])
  picture = (f'<picture><source type="image/webp" srcset="{webp}" sizes="{sizes}">'
             f'<img src="{photo_url(key)}" {attrs}></picture>')
 else:
  picture = f'<img src="{photo_url(key)}" srcset="{srcset}" sizes="{sizes}" {attrs}>'
 if deferred:
  return (f'<span class="deferred-photo" data-deferred-photo aria-hidden="true"></span>'
          f'<template>{picture}</template><noscript>{picture}</noscript>')
 return picture

def img(key, eager=False, cls=''):
 f,alt,w,h=PHOTOS[key]
 responsive = ''
 if key == 'pintura':
  mobile, desktop = ('90vw', '42vw') if cls == 'painting-lcp' else ('100vw', '47vw')
  responsive = (' srcset="/image/optimized/pintura-360.jpg 360w, /image/optimized/pintura-540.jpg 540w, '
                f'/image/optimized/pintura.jpg 720w" sizes="(max-width: 760px) {mobile}, {desktop}"')
 return f'<img class="{cls}" src="{photo_url(key)}" alt="{alt}" width="{w}" height="{h}"{responsive} '+('fetchpriority="high" loading="eager"' if eager else 'loading="lazy"')+' decoding="async">'
def whatsapp_url(service, location):
 if service == PRIMARY_SERVICE:
  message = 'Olá! Gostaria de solicitar um orçamento para pintura predial em Porto Alegre.'
 else:
  name = next((item['name'].lower() for item in SERVICES if item['slug'] == service), 'reforma ou manutenção predial')
  message = f'Olá! Gostaria de solicitar uma avaliação para {name} em Porto Alegre.'
 message += f' Origem: site JW, {service}, {location}.'
 return f'https://wa.me/5551985383120?text={quote(message)}'

def cta(service='geral', location='content', label='Solicitar avaliação técnica'):
 return (f'<a class="button" data-whatsapp data-service="{service}" data-location="{location}" '
         f'href="{whatsapp_url(service, location)}">{label}</a>')

def faq(items): return '<div class="faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div>'
def gallery(keys, filters=None, deferred=False):
 categories = {key: slug for slug, (_, photos) in (filters or {}).items() for key in photos}
 figures = []
 for key in keys:
  category = f' data-project-category="{categories[key]}"' if filters else ''
  caption = escape(PHOTOS[key][1], quote=True)
  figures.append(f'<figure class="project"{category}><button type="button" data-photo="{photo_url(key)}" '
                 f'data-caption="{caption}" aria-label="Ampliar: {caption}">{thumbnail(key, deferred)}</button>'
                 f'<figcaption>{caption}<small>Acervo de obras · JW Reformas &amp; Construções</small></figcaption></figure>')
 controls = ''
 if filters:
  options = ''.join(f'<option value="{slug}">{label}</option>' for slug, (label, _) in filters.items())
  controls = ('<div class="project-filters" data-project-filters hidden>'
              '<label for="project-category">Filtrar fotos por assunto</label>'
              f'<select id="project-category" aria-controls="project-gallery"><option value="">Todas as fotos</option>{options}</select>'
              f'<p role="status">{len(keys)} fotos</p></div>')
 return controls + '<div class="gallery"' + (' id="project-gallery"' if filters else '') + '>' + ''.join(figures) + '</div>'

def guided_quote():
 services = ''.join(f'<option value="{item["slug"]}">{item["name"]}</option>' for item in SERVICES)
 return f"""
 <form class="guided-quote" data-guided-quote hidden>
  <fieldset>
   <legend>Monte sua mensagem de orçamento</legend>
   <div class="quote-fields">
    <div><label for="quote-service">Serviço</label>
     <select id="quote-service" name="service" required>{services}</select></div>
    <div><label for="quote-property">Tipo de imóvel</label>
     <select id="quote-property" name="property" required>
      <option value="">Selecione o tipo de imóvel</option>
      <option value="condomínio residencial">Condomínio residencial</option>
      <option value="edifício comercial">Edifício comercial</option>
      <option value="espaço corporativo">Espaço corporativo</option>
      <option value="outro tipo de imóvel">Outro tipo de imóvel</option>
     </select></div>
   </div>
   <button class="button" type="submit">Revisar mensagem</button>
  </fieldset>
  <div class="quote-review" hidden>
   <label for="quote-message">Mensagem para o WhatsApp</label>
   <textarea id="quote-message" rows="4" readonly></textarea>
   {cta(PRIMARY_SERVICE, 'guided_quote', 'Abrir no WhatsApp')}
  </div>
 </form>
 """
def service_list(services=SERVICES):
 rows = []
 for service in services:
  rows.append(f'<a class="service-row" href="/{service["slug"]}/">'
              f'<h3>{service["name"]}</h3><p>{service["short"]}</p>'
              '<span class="arrow" aria-hidden="true">↗</span></a>')
 return '<div class="service-list">' + ''.join(rows) + '</div>'

def process():
 return '<section class="section dark" id="processo"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Método de trabalho</p><h2>Clareza em cada<br>etapa da obra.</h2></div><p>Uma intervenção bem planejada começa antes da execução. Escopo, acessos e condições do imóvel orientam a proposta e a organização do trabalho.</p></div><div class="steps">'+''.join(f'<div class="step"><span class="number">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate([('Conversa inicial','Compartilhe o tipo de imóvel, sua localização e o que precisa de atenção.'),('Avaliação do escopo','As condições da área e os serviços necessários orientam a proposta.'),('Planejamento','Alinhamento de etapas, acessos, proteções e interferências na rotina.'),('Execução e revisão','Realização dos serviços e conferência das condições previstas na contratação.')]))+'</div></div></section>'
def final_cta(service='geral'):
 return '<section class="final-cta" id="contato"><div class="wrap"><div><h2>Converse com a JW sobre seu imóvel.</h2><p>Conte o que o seu condomínio ou empresa precisa. Atendimento em Porto Alegre/RS.</p></div>'+cta(service,'final')+'</div></section>'
def hero(title,subtitle,key='hero',service='geral',eyebrow='Conservação com propósito · Porto Alegre/RS'):
 return f'<section class="hero"><div class="hero-copy"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p>{subtitle}</p>{cta(service,"hero")}</div><div class="hero-image">{img(key,True)}<span class="image-note">Acervo JW</span></div></section><!-- consent -->'
CONSENT = """<section class="consent" id="consent" aria-labelledby="consent-title" hidden>
 <div class="wrap consent-inner">
  <p><strong id="consent-title">Sua privacidade</strong><br>
  Com sua permissão, usamos ferramentas do Google para medir visitas e cliques e avaliar publicidade.
  <a href="/politica-de-privacidade/">Política de privacidade</a></p>
  <div class="consent-actions">
   <button type="button" data-consent="reject">Recusar opcionais</button>
   <button type="button" data-consent="accept">Aceitar medição e publicidade</button>
  </div>
 </div>
</section>"""

def page(path,title,description,body,service='geral'):
 body = body.replace('<!-- consent -->', CONSENT, 1) if '<!-- consent -->' in body else CONSENT + body
 mobile_label = 'Pedir orçamento pelo WhatsApp' if service == PRIMARY_SERVICE else 'Solicitar avaliação pelo WhatsApp'
 social_photo = 'pintura' if path == '/' or service == PRIMARY_SERVICE else 'hero'

 canonical=BASE+path
 schema={'@context':'https://schema.org','@type':'HomeAndConstructionBusiness','@id':BASE+'/#business','name':'JW Reformas & Construções','url':BASE+'/','telephone':'+5551985383120','areaServed':{'@type':'City','name':'Porto Alegre'},'image':BASE+photo_url('hero'),'logo':BASE+'/image/LOGO-1-300x209.png'}
 html=f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#28302f"><title>{escape(title)} | JW Reformas</title><meta name="description" content="{escape(description,quote=True)}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="JW Reformas &amp; Construções"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{BASE+photo_url(social_photo)}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/image/LOGO-1-150x150.png" type="image/png"><link rel="stylesheet" href="/assets/site.css"><link rel="preload" href="/assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin><script src="/assets/site.js" defer></script><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head>
<body><a class="skip" href="#conteudo">Ir para o conteúdo</a><header class="header"><div class="wrap header-inner"><a class="brand" href="/" aria-label="JW Reformas, página inicial"><img src="/image/LOGO-1-300x209.png" width="300" height="209" alt="JW Reformas &amp; Construções"><span><strong>JW Reformas</strong><br>&amp; Construções</span></a><button type="button" class="menu-toggle" aria-controls="navigation" aria-expanded="false"><span class="menu-lines" aria-hidden="true"></span><span>Menu</span></button><nav id="navigation" aria-label="Navegação principal"><a href="/{PRIMARY_SERVICE}/">Pintura predial</a><a href="/#servicos">Outros serviços</a><a href="/projetos/">Projetos</a>{cta(service,'header','Solicitar orçamento')}</nav></div></header><main id="conteudo" tabindex="-1">{body}</main>
<footer class="footer"><div class="wrap"><div class="footer-grid"><div><a class="brand footer-brand" href="/"><img src="/image/LOGO-1-300x209.png" alt="" width="300" height="209"><span><strong>JW Reformas</strong><br>&amp; Construções</span></a><p>Conservação, restauração e renovação de imóveis. Atendimento a condomínios e espaços corporativos em Porto Alegre/RS.</p><a href="tel:+5551985383120">(51) 98538-3120</a></div><div><h3>Especialidades</h3>{''.join(f'<a href="/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)}</div><div><h3>Informações</h3><a href="/projetos/">Acervo de obras</a><a href="/politica-de-privacidade/">Política de privacidade</a><button class="link-button" type="button" data-privacy-settings>Preferências de privacidade</button><p>Porto Alegre · Rio Grande do Sul</p></div></div><div class="footer-bottom"><span>© {2026} JW Reformas &amp; Construções</span><span>Porto Alegre, RS</span></div></div></footer>
<a class="mobile-cta" data-whatsapp data-service="{service}" data-location="mobile_sticky" href="{whatsapp_url(service, 'mobile_sticky')}" hidden>{mobile_label} ↗</a>

<dialog id="lightbox" aria-labelledby="photo-caption"><div class="dialog-bar"><span id="photo-caption"></span><button type="button" aria-label="Fechar imagem">Fechar ×</button></div><img alt=""></dialog></body></html>'''
 target=ROOT/('index.html' if path=='/' else 'lp.html' if path=='/lp.html' else path.strip('/')+'/index.html')
 target.parent.mkdir(parents=True, exist_ok=True)
 target.write_text('\n'.join(line.rstrip() for line in html.splitlines()) + '\n', encoding='utf-8')

common_faq=[('Quais imóveis a JW atende?','Atendemos demandas de condomínios residenciais, edifícios comerciais e espaços corporativos em Porto Alegre/RS.'),('Como solicitar uma avaliação técnica?','Entre em contato pelo WhatsApp e informe o tipo de imóvel, o bairro e a intervenção desejada. Fotos podem ajudar no primeiro contato. Condições e eventuais custos da avaliação são alinhados diretamente.'),('Como são definidos prazo e valor?','A proposta depende do escopo, estado das superfícies, materiais, acesso e condições de execução. Prazo e valor devem ser alinhados antes da contratação.'),('Como a segurança é considerada?','A execução deve considerar acessos, proteção das áreas de circulação e os requisitos aplicáveis ao serviço. Documentação, responsabilidades técnicas e procedimentos devem ser conferidos conforme o escopo antes da contratação.')]
home_title = 'Pintura predial em Porto Alegre'
home_intro = 'Pintura de fachadas para condomínios e edifícios comerciais, com atenção ao preparo da superfície e ao acabamento.'
painting_link = f'/{PRIMARY_SERVICE}/'
painting_cta = 'Pedir orçamento pelo WhatsApp'
painting_faq = next(service['faq'] for service in SERVICES if service['slug'] == PRIMARY_SERVICE)
home_faq = faq(painting_faq + [common_faq[0], common_faq[2]])
home = f"""
<section class="hero painting-hero">
 <div class="hero-copy">
  <p class="eyebrow"><span class="locale-dot"></span> Porto Alegre, RS</p>
  <h1>Pintura predial <span>em Porto Alegre</span></h1>
  <p class="hero-intro">{home_intro}</p>
  <div class="hero-actions">
   {cta(PRIMARY_SERVICE, 'hero', painting_cta)}
   <a class="text-link" href="{painting_link}">Conheça o serviço <span aria-hidden="true">↗</span></a>
  </div>
 </div>
 <figure class="hero-image">{img('pintura', eager=True, cls='painting-lcp')}
  <figcaption class="image-note">Pintura de fachada <span>Acervo JW</span></figcaption>
 </figure>
</section>
<!-- consent -->
<section class="section expertise" id="sobre">
 <div class="wrap expertise-grid">
  <div><p class="eyebrow">Pintura predial</p><h2>O acabamento começa na superfície.</h2>
   <p>O estado do revestimento, a exposição ao tempo e os acessos orientam a escolha dos materiais e o planejamento da pintura.</p>
   <a class="text-link" href="{painting_link}">Ver escopo do serviço ↗</a></div>
  <dl class="painting-scope">
   <div><dt>Avaliação da fachada</dt><dd>Verificar o estado da pintura, do revestimento e dos acessos.</dd></div>
   <div><dt>Preparo da superfície</dt><dd>Definir limpeza, preparação e correções conforme as condições da base.</dd></div>
   <div><dt>Definição do acabamento</dt><dd>Selecionar materiais compatíveis com a superfície e a exposição ao tempo.</dd></div>
  </dl>
 </div>
</section>
<section class="section home-projects dark">
 <div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Acervo JW</p><h2>Trabalhos fotografados</h2></div>
   <a class="text-link" href="/projetos/">Ver galeria completa ↗</a></div>
  {gallery(['fachada', 'pintura', 'detalhe'], deferred=True)}
 </div>
</section>
<section class="section service-index" id="servicos">
 <div class="wrap"><div class="section-head"><h2>Outros serviços</h2>
  <p>Intervenções para conservar fachadas, edifícios e espaços de trabalho.</p></div>
  {service_list(SERVICES[1:])}
 </div>
</section>
<section class="institution">
 <div class="wrap institution-grid">
  {img('hero', cls='institution-photo')}
  <div><p class="eyebrow">JW Reformas &amp; Construções</p>
   <h2>Cuidado com o edifício e com a rotina de quem o usa.</h2>
   <p>Em Porto Alegre, atendemos condomínios e espaços comerciais. Antes de definir a intervenção, conversamos sobre as condições do imóvel, a circulação de pessoas e os acessos disponíveis.</p>
   <a class="text-link" href="#processo">Como funciona o atendimento ↓</a></div>
 </div>
</section>
<section class="section process-home" id="processo">
 <div class="wrap">
  <div class="section-head"><h2>Do primeiro contato à proposta</h2>
   <p>Cada edifício tem condições de acesso, materiais e necessidades diferentes.</p></div>
  <ol class="process-list">
   <li><h3>Conte o que precisa</h3><p>Informe o bairro, o tipo de imóvel e a área a pintar. Fotos ajudam a entender a situação.</p></li>
   <li><h3>Alinhe a avaliação</h3><p>A conversa inicial ajuda a definir o que deve ser verificado na fachada e nos acessos.</p></li>
   <li><h3>Revise o escopo</h3><p>A proposta descreve os serviços e as condições da execução para você avaliar antes de contratar.</p></li>
  </ol>
 </div>
</section>
<section class="final-cta quote-section" id="contato">
 <div class="wrap quote-layout">
  <div><p class="eyebrow">Orçamento</p><h2>Fale sobre a pintura do seu imóvel.</h2>
   <p>Escolha o serviço e o tipo de imóvel para montar uma mensagem de orçamento.</p>
   {cta(PRIMARY_SERVICE, 'final', painting_cta)}
  </div>
  {guided_quote()}
 </div>
</section>
<section class="section faq-section">
 <div class="wrap expertise-grid"><h2>Perguntas frequentes</h2>{home_faq}</div>
</section>
"""
page('/', home_title,
     'Pintura predial em Porto Alegre para fachadas de condomínios e edifícios comerciais. Conheça o serviço da JW e solicite orçamento pelo WhatsApp.',
     home, PRIMARY_SERVICE)
landing=hero('Seu edifício merece uma intervenção bem planejada.','Restauração de fachadas, pintura e manutenção predial para condomínios e edifícios comerciais em Porto Alegre/RS. Apresente sua demanda e solicite uma avaliação.','fachada','restauracao-de-fachadas','JW Reformas · Fachadas e condomínios')
landing+='<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Conservação e renovação</p><h2>Do preparo<br>ao acabamento.</h2></div><p>Escolha o serviço que melhor corresponde à sua necessidade. O escopo é definido conforme o estado do imóvel e as condições de execução.</p></div>'+service_list()+'</div></section>'+process()+'<section class="section"><div class="wrap"><p class="eyebrow">Acervo JW</p><h2>Registros de trabalhos reais.</h2>'+gallery(['fachada','pintura','detalhe'])+'</div></section><section class="section"><div class="wrap"><h2>Planeje com informação.</h2>'+faq(common_faq)+'</div></section>'+final_cta('restauracao-de-fachadas')
page('/lp.html','Fachadas e pintura predial para condomínios em Porto Alegre','Conheça os serviços de restauração de fachadas, pintura e manutenção predial da JW em Porto Alegre. Solicite uma avaliação pelo WhatsApp.',landing,'restauracao-de-fachadas')
for s in SERVICES:
 body='<div class="wrap breadcrumb"><a href="/">Início</a> / '+s['name']+'</div>'+hero(s['title']+'.',s['intro'],s['photo'],s['slug'],'Especialidades JW · Porto Alegre/RS')
 body+='<section class="section"><div class="wrap service-content editorial-split"><div><p class="eyebrow">Escopo e planejamento</p><h2>O que considerar<br>na intervenção.</h2><p>'+s['detail']+'</p></div><div class="scope-panel"><h3>Da avaliação à execução</h3><ul>'+''.join('<li>'+x+'</li>' for x in s['scope'])+'</ul>'+cta(s['slug'],'scope','Conversar sobre este serviço')+'</div></div></section>'+process()
 body+='<section class="section"><div class="wrap"><p class="eyebrow">Atendimento local</p><h2>Seu imóvel em Porto Alegre.</h2><p>Informe o bairro, o tipo de edifício e as condições de acesso. O atendimento e a proposta são alinhados conforme a demanda apresentada.</p><h3>Dúvidas sobre '+s['name'].lower()+'</h3>'+faq(s['faq'])+'</div></section><section class="section"><div class="wrap"><p class="eyebrow">Outras especialidades</p><h2>Conheça nossos serviços.</h2>'+service_list()+'</div></section>'+final_cta(s['slug'])
 page('/'+s['slug']+'/',s['title'],s['short']+' Atendimento em Porto Alegre/RS. Solicite avaliação à JW pelo WhatsApp.',body,s['slug'])
PORTFOLIO_FILTERS = {
 'fachadas': ('Vistas de fachadas', ['hero', 'corporativo', 'residencial']),
 'intervencoes': ('Intervenções em andamento', ['fachada', 'pintura', 'manutencao', 'detalhe', 'reparo']),
 'detalhes': ('Detalhes de superfície', ['acabamento']),
}
page('/projetos/','Projetos e registros de obras','Explore fotografias originais do acervo da JW Reformas: fachadas, pintura e intervenções em imóveis. Atendimento em Porto Alegre/RS.','<section class="section portfolio-page"><div class="wrap"><p class="eyebrow">Acervo JW</p><h1>Fachadas e intervenções</h1><p>Conheça registros de fachadas e intervenções do acervo original da JW. As imagens são apresentadas sem atribuição de endereços, clientes ou resultados não documentados. Selecione uma fotografia para ampliar.</p>'+gallery(['fachada','hero','pintura','manutencao','corporativo','detalhe','residencial','acabamento','reparo'], filters=PORTFOLIO_FILTERS)+'</div></section>'+final_cta())
privacy='''<article class="wrap"><div class="article"><p class="eyebrow">Transparência</p><h1>Política de privacidade.</h1><p>Atualizada em 6 de novembro de 2026.</p><p>Esta política descreve o tratamento de dados no site da JW Reformas &amp; Construções e no contato comercial iniciado pelo visitante.</p><h2>Contato e informações fornecidas</h2><p>O site não contém formulário de cadastro. Ao abrir o WhatsApp, você passa a utilizar um serviço externo, sujeito à política de privacidade da Meta/WhatsApp. Você escolhe se envia a mensagem e quais informações compartilha. Nome, contato, localização do imóvel e detalhes da demanda podem ser utilizados para responder ao pedido e preparar uma proposta.</p><h2>Medição e publicidade</h2><p>Somente após sua aceitação, o site carrega o Google Tag Manager (GTM-MM2R96B3), que permite configurar ferramentas de medição e publicidade. O clique no WhatsApp é registrado com o serviço, a posição do botão e o caminho da página. O código do site não envia telefone, nome, texto da mensagem ou parâmetros da URL nesses eventos.</p><p>A configuração de tags no contêiner determina quais serviços adicionais são utilizados. O código entregue não instala um identificador de Google Analytics ou conversão do Google Ads. Alterações no contêiner devem respeitar sua escolha de consentimento e esta política.</p><h2>Sua escolha</h2><p>Você pode aceitar ou recusar medição e publicidade. A recusa mantém o contato pelo WhatsApp disponível. A preferência fica armazenada neste navegador por até 180 dias. Você pode alterá-la pelo botão abaixo ou pelo rodapé. A retirada interrompe novos eventos emitidos pelo site; para eliminar cookies já criados, utilize as configurações do navegador.</p><button class="link-button" type="button" data-privacy-settings>Alterar preferências de privacidade</button><h2>Hospedagem e serviços externos</h2><p>A infraestrutura que hospeda o site pode processar informações técnicas, como endereço IP e registros de acesso, para entregar as páginas e manter sua segurança. Google e WhatsApp podem processar dados em outros países conforme suas políticas e mecanismos de proteção. Consulte as políticas de <a href="https://policies.google.com/privacy" rel="noreferrer">privacidade do Google</a> e do <a href="https://www.whatsapp.com/legal/privacy-policy" rel="noreferrer">WhatsApp</a>.</p><h2>Finalidades e conservação</h2><p>Informações de contato são usadas para responder a solicitações e realizar procedimentos relacionados à proposta ou contratação. Dados opcionais de medição e publicidade dependem de consentimento. Os dados devem ser mantidos pelo período necessário à finalidade e ao cumprimento das obrigações aplicáveis. Evite enviar documentos sensíveis no contato inicial.</p><h2>Seus direitos e canal de atendimento</h2><p>Para solicitar informações, acesso, correção, eliminação quando aplicável ou retirada de consentimento, entre em contato com a JW pelo telefone <a href="tel:+5551985383120">(51) 98538-3120</a> ou pelo WhatsApp. A solicitação será analisada considerando a identificação do titular e as obrigações aplicáveis.</p>'''+cta('geral','privacy','Falar com a JW')+'</div></article>'
page('/politica-de-privacidade/','Política de privacidade','Saiba como a JW Reformas trata informações de contato e preferências de medição. Consulte o canal de privacidade.',privacy)
paths=['/','/lp.html']+['/'+s['slug']+'/' for s in SERVICES]+['/projetos/','/politica-de-privacidade/']
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+p+'</loc></url>' for p in paths)+'</urlset>\n',encoding='utf-8')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n',encoding='utf-8')
print(f'Generated {len(paths)} pages, sitemap and robots.')
