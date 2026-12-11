"""Structural, resource, route and conversion checks without dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote, parse_qs
import json
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):
  super().__init__(); self.tags=[]; self.ids=set(); self.h1=0; self.schema=False; self.data=''; self.ld=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs); self.tags.append((tag,a)); self.h1+=tag=='h1'
  if 'id' in a: assert a['id'] not in self.ids, a['id']; self.ids.add(a['id'])
  if tag=='script' and a.get('type')=='application/ld+json': self.schema=True; self.data=''
 def handle_data(self,d):
  if self.schema: self.data+=d
 def handle_endtag(self,t):
  if t=='script' and self.schema: self.ld.append(json.loads(self.data)); self.schema=False

urls=[n.text for n in ET.parse(ROOT/'sitemap.xml').findall('.//{*}loc')]
origin=json.loads((ROOT/'config/site.json').read_text(encoding='utf-8'))['public_origin'].rstrip('/')
assert all(url.startswith(origin+'/') for url in urls), 'Sitemap must use configured public origin'
assert len(urls)==9
titles=set(); descriptions=set(); ctas=0
for url in urls:
 path=urlsplit(url).path
 file=ROOT/('index.html' if path=='/' else path.strip('/') if path.endswith('.html') else path.strip('/')+'/index.html')
 text=file.read_text(encoding='utf-8'); page=Page(); page.feed(text)
 assert page.h1==1,(path,'H1')
 title=text.split('<title>')[1].split('</title>')[0]; assert title not in titles; titles.add(title)
 desc=next(a['content'] for t,a in page.tags if t=='meta' and a.get('name')=='description'); assert desc not in descriptions; descriptions.add(desc)
 assert next(a['href'] for t,a in page.tags if t=='link' and a.get('rel')=='canonical')==url
 assert page.ld[0]['telephone']=='+5551985383120'
 assert all(x not in text for x in ['AW-XXXX','CNPJ: a confirmar','prazo garantido','Equipe certificada','href="#"','wp-content'])
 for tag,a in page.tags:
  for candidate in a.get('srcset', '').split(','):
   if candidate.strip():
    src = urlsplit(candidate.split()[0])
    if not src.scheme and not src.netloc:
     assert (ROOT/unquote(src.path).lstrip('/')).is_file(), (path, src.path)
  if tag=='img':
   assert 'alt' in a
   if a.get('src'): assert a.get('width') and a.get('height'),(path,'image dimensions')
  for attr in ['href','src','data-photo']:
   target=a.get(attr,'')
   if not target: continue
   parsed=urlsplit(target)
   if parsed.scheme or parsed.netloc: continue
   local=ROOT/unquote(parsed.path).lstrip('/') if parsed.path else file
   if local.is_dir(): local=local/'index.html'
   assert local.exists(),(path,target)
   if parsed.fragment:
    p=Page(); p.feed(local.read_text(encoding='utf-8')); assert parsed.fragment in p.ids,(path,target)
  if 'data-whatsapp' in a:
   u=urlsplit(a['href']); assert u.netloc=='wa.me' and u.path=='/5551985383120'
   assert parse_qs(u.query).get('text'); assert a.get('data-service') and a.get('data-location'); ctas+=1
print(f'PASS: {len(urls)} pages; unique titles/descriptions/H1; canonical/schema; all local links, anchors and images; {ctas} WhatsApp CTAs.')
