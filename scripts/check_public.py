"""Check the deployed site anonymously, without cookies or authentication."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import urllib.request, json, hashlib, concurrent.futures
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
BASE=json.loads((ROOT/'config/site.json').read_text(encoding='utf-8'))['public_origin'].rstrip('/')
class Page(HTMLParser):
 def __init__(self): super().__init__();self.tags=[]
 def handle_starttag(self,t,a): self.tags.append((t,dict(a)))
def fetch(path,agent='JW-Public-Release-Check/1.0'):
 opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
 with opener.open(urllib.request.Request(BASE+path,headers={'User-Agent':agent}),timeout=30) as r:
  assert r.status==200,(path,r.status)
  assert urlsplit(r.url).netloc==urlsplit(BASE).netloc,(path,r.url)
  assert 'noindex' not in r.headers.get('X-Robots-Tag','').lower(),(path,'noindex header')
  return r.read(),r.headers.get('Content-Type',''),r.url
paths=[urlsplit(n.text).path for n in ET.parse(ROOT/'sitemap.xml').findall('.//{*}loc')]
resources=set(); checked=[]
for path in paths:
 body,mime,final=fetch(path); assert 'text/html' in mime
 text=body.decode('utf-8');p=Page();p.feed(text)
 canonical=next(a['href'] for t,a in p.tags if t=='link' and a.get('rel')=='canonical')
 assert canonical==BASE+path,(path,canonical)
 assert 'https://jwreformas.com.br' not in text
 assert text.count('src="/assets/site.js"')==1
 assert all('noindex' not in a.get('content','').lower() for t,a in p.tags if t=='meta' and a.get('name')=='robots')
 for t,a in p.tags:
  if t=='img' and a.get('src'):resources.add(a['src'])
  if t=='script' and a.get('src'):resources.add(a['src'])
  if t=='link' and a.get('rel') in ['stylesheet','icon']:resources.add(a['href'])
 checked.append({'path':path,'status':200,'canonical':canonical,'final_url':final})
def check_resource(path):
 data,mime,final=fetch(path)
 assert data==(ROOT/'dist'/path.lstrip('/')).read_bytes(),(path,'content differs from release')
 return {'path':path,'status':200,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: assets=list(pool.map(check_resource,sorted(resources)))
robots,mime,_=fetch('/robots.txt'); assert 'text/plain' in mime and (BASE+'/sitemap.xml').encode() in robots
sitemap,mime,_=fetch('/sitemap.xml'); assert 'xml' in mime
assert sitemap==(ROOT/'dist/sitemap.xml').read_bytes()
for agent in ['Mozilla/5.0','Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)','AdsBot-Google (+http://www.google.com/adsbot.html)']:
 body,_,_=fetch('/',agent);assert b'GTM-' not in body or b'GTM-MM2R96B3' in body
 assert b'Restaura' in body
report={'origin':BASE,'pages':checked,'resources':assets,'robots':'passed','sitemap':'passed','anonymous_browser_googlebot_adsbot':'passed'}
(ROOT/'qa/public-production.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'PASS: {len(checked)} public pages, {len(assets)} resources match release, sitemap/robots, browser/Googlebot/AdsBot user agents; no login or noindex.')
