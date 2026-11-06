"""Read-only public HTTP/TLS evidence. No credentials, cookies or origin guessing."""
import json, ssl, socket, urllib.request, urllib.error, re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
HEADERS={'location','server','cf-cache-status','cf-ray','strict-transport-security','content-type','cache-control','x-powered-by','x-redirect-by','x-vercel-id','x-vercel-cache'}
class Trace(urllib.request.HTTPRedirectHandler):
 def __init__(self): self.chain=[]
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  self.chain.append({'url':req.full_url,'status':code,'headers':{k.lower():v for k,v in headers.items() if k.lower() in HEADERS}})
  return super().redirect_request(req,fp,code,msg,headers,newurl)
result={'checked_at_utc':datetime.now(timezone.utc).isoformat(),'http':[],'tls':[]}
for url in ['http://jwreformas.com.br/','https://jwreformas.com.br/','http://www.jwreformas.com.br/','https://www.jwreformas.com.br/','https://jwreformas.com.br/robots.txt','https://jwreformas.com.br/sitemap.xml','https://jwreformas.com.br/lp.html','https://jwreformaspagina.vercel.app/']:
 trace=Trace(); opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),trace)
 entry={'requested':url}
 try:
  try: response=opener.open(urllib.request.Request(url,headers={'User-Agent':'JW-Infrastructure-Check/1.0'}),timeout=20)
  except urllib.error.HTTPError as e: response=e
  with response:
   body=response.read(500000).decode('utf-8','replace')
   title=re.search(r'<title[^>]*>(.*?)</title>',body,re.I|re.S)
   entry.update(final_url=response.url,status=response.status,headers={k.lower():v for k,v in response.headers.items() if k.lower() in HEADERS},title=title.group(1).strip() if title else None,suspension_marker=bool(re.search(r'account.{0,20}suspend|conta.{0,20}suspens',body,re.I)))
 except Exception as e: entry['error']=str(e)
 entry['redirects']=trace.chain;result['http'].append(entry)
for host in ['jwreformas.com.br','www.jwreformas.com.br']:
 entry={'host':host}
 try:
  with socket.create_connection((host,443),timeout=20) as raw:
   with ssl.create_default_context().wrap_socket(raw,server_hostname=host) as conn:
    cert=conn.getpeercert()
    entry.update(verified=True,tls=conn.version(),subject=cert.get('subject'),issuer=cert.get('issuer'),not_before=cert.get('notBefore'),not_after=cert.get('notAfter'),san=cert.get('subjectAltName'))
 except Exception as e: entry.update(verified=False,error=str(e))
 result['tls'].append(entry)
target=ROOT/'qa'/'infra-public.json';target.parent.mkdir(exist_ok=True)
target.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
