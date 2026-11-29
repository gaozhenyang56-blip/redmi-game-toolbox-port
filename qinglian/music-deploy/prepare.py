import sys,json
from pathlib import Path
sys.path.insert(0,str(Path('qinglian/server/github').resolve()))
from ssh_common import connection,remote_json
script=r'''
import json,subprocess,os,shutil
from pathlib import Path
p=Path('/var/lib/tingyu-deploy');p.mkdir(mode=0o700,parents=True,exist_ok=True)
key=p/'transfer.pem'
if not key.exists():
 subprocess.run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:3072','-out',str(key)],check=True,capture_output=True)
 key.chmod(0o600)
public=subprocess.check_output(['openssl','pkey','-in',str(key),'-pubout'],text=True)
node=subprocess.run(['node','--version'],capture_output=True,text=True) if shutil.which('node') else None
print(json.dumps({'publicKey':public,'architecture':os.uname().machine,'node':node.stdout.strip() if node else None,'xuiActive':subprocess.run(['systemctl','is-active','--quiet','x-ui']).returncode==0,'python':sys.version.split()[0] if False else 'available'}))
'''
with connection() as c:r=remote_json(c,script)
Path('qinglian/music-deploy/server-public.pem').write_text(r.pop('publicKey'))
Path('qinglian/music-deploy/readiness.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
