"""Read-only, pinned SSH inventory. Never reads Telegram account data."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'server/github'))
from ssh_common import connection, remote_json
SCRIPT = r'''
import concurrent.futures,hashlib,http.client,json,os,pathlib,ssl,subprocess,time

def probe(host,path,websocket=False):
 start=time.monotonic()
 try:
  c=http.client.HTTPSConnection(host,timeout=12,context=ssl.create_default_context())
  headers={'User-Agent':'Qinglian-Tgweb-Preflight/1.0'}
  if websocket:headers.update({'Connection':'Upgrade','Upgrade':'websocket','Sec-WebSocket-Version':'13','Sec-WebSocket-Key':'dGhlIHNhbXBsZSBub25jZQ==','Sec-WebSocket-Protocol':'binary','Origin':'https://web.telegram.org'})
  c.request('GET',path,headers=headers);r=c.getresponse();status=r.status;c.close()
  return {'host':host,'status':status,'ms':round((time.monotonic()-start)*1000)}
 except Exception as e:return {'host':host,'error':type(e).__name__}
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 jobs=[pool.submit(probe,'web.telegram.org','/k/')]
 for dc in range(1,6):
  for suffix in ('','-1'):jobs.append(pool.submit(probe,f'kws{dc}{suffix}.web.telegram.org','/apiws',True))
 rows=[j.result() for j in jobs]
p=subprocess.run(['systemctl','show','x-ui.service','--property=MainPID'],capture_output=True,text=True,check=True)
pid=p.stdout.strip().split('=',1)[1];binary=pathlib.Path('/proc')/pid/'exe'
h=hashlib.sha256()
with binary.open('rb') as f:
 for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
checks={}
for path in ('/','/panel/','/music/','/dsh/','/tgweb/'):
 try:
  c=http.client.HTTPSConnection('gaozy.tech',timeout=12);c.request('GET',path);r=c.getresponse();checks[path]=r.status;c.close()
 except Exception as e:checks[path]=type(e).__name__
print(json.dumps({'upstreams':rows,'xui_binary_sha256':h.hexdigest(),'xui_binary_bytes':binary.stat().st_size,'public_routes':checks,'memory_available_kib':next((line.split()[1] for line in pathlib.Path('/proc/meminfo').read_text().splitlines() if line.startswith('MemAvailable:')),None),'disk_available_bytes':os.statvfs('/opt').f_bavail*os.statvfs('/opt').f_frsize}))
'''
with connection() as client:
    print('TGWEB_PREFLIGHT=' + json.dumps(remote_json(client, SCRIPT, timeout=90)))
