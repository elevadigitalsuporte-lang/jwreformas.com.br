"""Package verified public files; preserve the approved premium commit unchanged."""
from pathlib import Path
import hashlib, json, subprocess, zipfile

root=Path(__file__).resolve().parents[1]
commit='2d4d760d8f5796d1d6759d9d882429579a75816f'
subprocess.run(['node','scripts/package.mjs'],cwd=root,check=True)
dist=root/'dist'; files=sorted(p for p in dist.rglob('*') if p.is_file())
manifest=[]
for p in files:
 name=p.relative_to(dist).as_posix(); data=p.read_bytes()
 approved=subprocess.check_output(['git','show',f'{commit}:{name}'],cwd=root)
 if data!=approved:
  assert p.suffix in {'.html','.css','.js','.xml','.txt'} and data.replace(b'\r\n',b'\n')==approved.replace(b'\r\n',b'\n'), f'Public file differs from approved commit: {name}'
  # Package canonical Git bytes, independent of Windows checkout line endings.
  data=approved; p.write_bytes(data)
 manifest.append({'file':name,'size':len(data),'sha':hashlib.sha1(data).hexdigest(),'sha256':hashlib.sha256(data).hexdigest()})
release=root/'releases'; release.mkdir(exist_ok=True)
archive=release/'jw-premium-2d4d760.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for p in files:
  info=zipfile.ZipInfo(p.relative_to(dist).as_posix(),date_time=(2026,11,6,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
  z.writestr(info,p.read_bytes())
archive_hash=hashlib.sha256(archive.read_bytes()).hexdigest()
report={'source_commit':commit,'file_count':len(files),'zip':archive.name,'zip_sha256':archive_hash,'files':manifest}
(release/'manifest.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
(release/(archive.name+'.sha256')).write_text(archive_hash+'  '+archive.name+'\n',encoding='utf-8')
with zipfile.ZipFile(archive) as z: assert z.testzip() is None
print(json.dumps({'zip':str(archive),'files':len(files),'sha256':archive_hash}))
