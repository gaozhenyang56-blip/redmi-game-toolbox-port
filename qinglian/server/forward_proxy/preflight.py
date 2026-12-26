import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'github'))
from ssh_common import connection,remote_json
SCRIPT=r'''
import hashlib,http.client,json,pathlib,sqlite3,subprocess,shutil
P=pathlib.Path
cfg=json.loads(P('/etc/x-ui/qinglian.json').read_text())
with sqlite3.connect(cfg['statePath']) as db:
 users=db.execute('SELECT COUNT(*),COALESCE(SUM(enabled AND history_consent),0) FROM api_users WHERE id NOT IN (SELECT user_id FROM guest_sessions)').fetchone()
 nodes=dict(db.execute('SELECT status,COUNT(*) FROM exports GROUP BY status'))
units={}
for name in ('x-ui','qinglian-exports','qinglian-hy2','tgweb','dsh','tingyu-music','server-hub'):
 r=subprocess.run(['systemctl','is-active',name],capture_output=True,text=True,timeout=5);units[name]=r.stdout.strip()
routes={}
for path in ('/','/panel/','/music/','/dsh/','/tgweb/healthz'):
 try:
  c=http.client.HTTPSConnection('gaozy.tech',timeout=10);c.request('GET',path,headers={'User-Agent':'Qinglian-Deploy/1.0'});r=c.getresponse();routes[path]=r.status;c.close()
 except Exception as e:routes[path]=type(e).__name__
result={'xui_sha256':hashlib.sha256(P('/usr/local/x-ui/x-ui').read_bytes()).hexdigest(),'export_engine_sha256':hashlib.sha256(P('/usr/local/lib/qinglian/export_engine.py').read_bytes()).hexdigest(),'account_count':users[0],'enabled_consented_accounts':users[1],'node_status_counts':nodes,'units':units,'public_routes':routes,'disk_free_bytes':shutil.disk_usage('/opt').free}
assert units['x-ui']=='active' and units['qinglian-exports']=='active'
print(json.dumps(result))
'''
with connection() as client:print('FORWARD_PROXY_PREFLIGHT='+json.dumps(remote_json(client,SCRIPT,timeout=90)))
