# Executed only on the pinned, user-authorized production server. No secrets logged.
import hashlib,http.client,json,os,pathlib,shutil,socket,sqlite3,ssl,subprocess,tarfile,tempfile,time
P=pathlib.Path
stage=P('/var/lib/tgweb-deploy');binary=P('/usr/local/x-ui/x-ui');app=P('/opt/tgweb');unit=P('/etc/systemd/system/tgweb.service')
def digest(p):
 h=hashlib.sha256()
 with P(p).open('rb') as f:
  for block in iter(lambda:f.read(1<<20),b''):h.update(block)
 return h.hexdigest()
def run(*args):return subprocess.check_output(args,text=True,stderr=subprocess.DEVNULL,timeout=40).strip()
class LocalTLS(http.client.HTTPSConnection):
 def connect(self):
  self.sock=socket.create_connection(('127.0.0.1',443),5);self.sock=self._context.wrap_socket(self.sock,server_hostname='gaozy.tech')
def request(path,ws=False,public=False,local=False):
 c=http.client.HTTPConnection('127.0.0.1',9187,timeout=30) if local else (http.client.HTTPSConnection('gaozy.tech',timeout=30) if public else LocalTLS('gaozy.tech',timeout=30))
 headers={'Host':'gaozy.tech','User-Agent':'Qinglian-Deploy/1.0'}
 if ws:headers.update({'Origin':'https://gaozy.tech','Connection':'Upgrade','Upgrade':'websocket','Sec-WebSocket-Version':'13','Sec-WebSocket-Key':'dGhlIHNhbXBsZSBub25jZQ==','Sec-WebSocket-Protocol':'binary'})
 try:
  c.request('GET',path,headers=headers);r=c.getresponse();status=r.status;body=b'' if ws else r.read(2048);return status,body
 finally:c.close()
def inbound_shape():
 with sqlite3.connect('file:/etc/x-ui/x-ui.db?mode=ro',uri=True) as db:return list(db.execute('SELECT id,port,protocol FROM inbounds ORDER BY id'))
changed=False;activated=False;backup=None
try:
 assert digest(binary)==EXPECTED_OLD,'Production gateway changed since preflight'
 assert digest(stage/'x-ui')==EXPECTED_XUI and digest(stage/'tgweb.tar.gz')==EXPECTED_PACKAGE
 assert run('systemctl','is-active','x-ui')=='active'
 cfg=P('/etc/x-ui/qinglian.json');cfgsha=digest(cfg);shape=inbound_shape()
 other_units=['qinglian-hy2','qinglian-exports','qinglian-remote','server-hub','tingyu-music','dsh','dsh-control','openlist-astrbot','openlist-progress']
 identities={name:run('systemctl','show',name,'--property=MainPID,ActiveEnterTimestampMonotonic') for name in other_units}
 oldroutes={p:request(p)[0] for p in ('/','/panel/','/panel/health','/music/','/music/api/health','/dsh/')}
 assert oldroutes['/']==200 and oldroutes['/panel/']==200 and oldroutes['/music/']==200 and oldroutes['/dsh/']==401
 backup=P(tempfile.mkdtemp(prefix='tgweb-before-',dir='/root'));backup.chmod(0o700)
 shutil.copy2(binary,backup/'x-ui');shutil.copy2(cfg,backup/'qinglian.json')
 with sqlite3.connect('file:/etc/x-ui/x-ui.db?mode=ro',uri=True) as db,sqlite3.connect(backup/'x-ui.db') as dest:db.backup(dest)
 oldunit=unit.read_bytes() if unit.exists() else None
 if oldunit:(backup/'tgweb.service').write_bytes(oldunit)
 current=app/'current';oldtarget=str(current.resolve()) if current.is_symlink() else None
 release=app/'releases'/EXPECTED_PACKAGE[:16];release.mkdir(parents=True,exist_ok=True)
 with tarfile.open(stage/'tgweb.tar.gz','r:gz') as archive:
  members=archive.getmembers();assert len(members)<30000 and sum(m.size for m in members)<700*1024**2
  for m in members:assert (release/m.name).resolve().is_relative_to(release.resolve()) and (m.isfile() or m.isdir())
  assert shutil.disk_usage('/opt').free>sum(m.size for m in members)+150*1024**2
  archive.extractall(release)
 assert (release/'gateway').is_file() and (release/'web/index.html').is_file() and (release/'web/source.tar.gz').is_file()
 for folder in (app,app/'releases',release):folder.chmod(0o755)
 for f in release.rglob('*'):f.chmod(0o755 if f.is_dir() or f.name=='gateway' else 0o644)
 def link(target):
  temp=app/'current.next'
  if temp.is_symlink():temp.unlink()
  temp.symlink_to(target);os.replace(temp,current)
 link(release);activated=True
 unit.write_text('''[Unit]
Description=Personal Telegram Web K fixed gateway
After=network-online.target
[Service]
Type=simple
DynamicUser=yes
WorkingDirectory=/opt/tgweb/current
ExecStart=/opt/tgweb/current/gateway -root /opt/tgweb/current/web
Restart=on-failure
RestartSec=3
Environment=GOMEMLIMIT=128MiB
NoNewPrivileges=yes
PrivateTmp=yes
PrivateDevices=yes
ProtectSystem=strict
ProtectHome=yes
ProtectKernelTunables=yes
ProtectKernelModules=yes
ProtectControlGroups=yes
RestrictAddressFamilies=AF_INET AF_INET6 AF_UNIX
MemoryMax=192M
TasksMax=128
LimitNOFILE=8192
[Install]
WantedBy=multi-user.target
''')
 run('systemctl','daemon-reload');run('systemctl','enable','tgweb');run('systemctl','restart','tgweb')
 for attempt in range(30):
  try:assert request('/tgweb/healthz',local=True)==(200,b'tgweb-ok\n');break
  except Exception:
   if attempt==29:raise
   time.sleep(.5)
 assert request('/tgweb/_mt/kws2.web.telegram.org/apiws',ws=True,local=True)[0]==101
 # Only the current x-ui binary changes. No certificate/config/database rewrite.
 replacement=binary.with_name('.tgweb-route-new');shutil.copy2(stage/'x-ui',replacement);replacement.chmod(0o755)
 run('systemctl','stop','x-ui');changed=True;os.replace(replacement,binary);run('systemctl','start','x-ui')
 for attempt in range(40):
  try:assert request('/tgweb/healthz')==(200,b'tgweb-ok\n');break
  except Exception:
   if attempt==39:raise
   time.sleep(.5)
 assert request('/tgweb/')[0]==200
 assert request('/tgweb/SOURCE.txt')[0]==200
 assert request('/tgweb/.env')[0]==404 and request('/tgweb/snapshot.html')[0]==404
 assert {p:request(p)[0] for p in oldroutes}==oldroutes
 assert digest(cfg)==cfgsha and inbound_shape()==shape
 assert all(run('systemctl','show',name,'--property=MainPID,ActiveEnterTimestampMonotonic')==identity for name,identity in identities.items())
 # Preserve the original authenticated App API and private-IP exposure boundary.
 settings=json.loads(cfg.read_text())
 with sqlite3.connect('file:/etc/x-ui/x-ui.db?mode=ro',uri=True) as db:
  row=db.execute('SELECT value FROM settings WHERE key=?',('webBasePath',)).fetchone();base=row[0] if row else '/'
 for port in (443,11452):
  c=http.client.HTTPSConnection('127.0.0.1',port,context=ssl.create_default_context(cafile='/etc/x-ui/qinglian/ca.pem'),timeout=10)
  c.request('GET',base+'api/v1/quota',headers={'Authorization':'Bearer '+settings['clientToken']});r=c.getresponse();assert r.status==200;r.read();c.close()
  c=http.client.HTTPSConnection('127.0.0.1',port,context=ssl.create_default_context(cafile='/etc/x-ui/qinglian/ca.pem'),timeout=10)
  c.request('GET','/tgweb/');r=c.getresponse();assert r.status==404;r.read();c.close()
 assert request('/tgweb/healthz',public=True)==(200,b'tgweb-ok\n')
 for dc in range(1,6):
  for suffix in ('','-1'):assert request(f'/tgweb/_mt/kws{dc}{suffix}.web.telegram.org/apiws',ws=True,public=True)[0]==101
 print(json.dumps({'ok':True,'url':'https://gaozy.tech/tgweb/','websocket_paths':10,'original_routes_and_api_preserved':True,'unrelated_services_unchanged':True,'config_and_inbound_shapes_preserved':True,'backup':str(backup)}))
except Exception as e:
 rolled=False
 if changed:
  try:
   subprocess.run(['systemctl','stop','x-ui'],capture_output=True,timeout=40);shutil.copy2(backup/'x-ui',binary);run('systemctl','start','x-ui');rolled=True
  except Exception:pass
 if activated:
  try:
   if oldtarget:link(oldtarget)
   if oldunit:unit.write_bytes(oldunit)
   else:unit.unlink(missing_ok=True)
   run('systemctl','stop','tgweb');run('systemctl','daemon-reload')
   if oldunit:run('systemctl','restart','tgweb')
  except Exception:pass
 print(json.dumps({'ok':False,'rolled_back':rolled,'error_type':type(e).__name__,'phase':'install_or_verify'}))
