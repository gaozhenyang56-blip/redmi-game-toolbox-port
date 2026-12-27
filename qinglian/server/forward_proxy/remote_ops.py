# Executed only via the pinned SSH connection; stdout is one redacted JSON result.
import hashlib,http.client,http.cookies,json,os,pathlib,secrets,shutil,socket,sqlite3,ssl,subprocess,time,urllib.parse,uuid
P=pathlib.Path
stage=P(STAGE);assert stage.parent==P('/root') and stage.name.startswith('qinglian-forward-proxies-')
binary=P('/usr/local/x-ui/x-ui');engine=P('/usr/local/lib/qinglian/export_engine.py');config=P('/etc/x-ui/qinglian.json')
cfg=json.loads(config.read_text());state=cfg['statePath'];phase='preflight';changed=False
class DomainTLS(http.client.HTTPSConnection):
 def connect(self):
  self.sock=socket.create_connection(('127.0.0.1',443),8);self.sock=self._context.wrap_socket(self.sock,server_hostname='gaozy.tech')
def digest(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
def run(*args):return subprocess.check_output(args,text=True,stderr=subprocess.DEVNULL,timeout=45).strip()
def req(path,body=None,cookie='',origin='https://gaozy.tech',xhr=True,form=False,anonymous_token=False):
 c=DomainTLS('gaozy.tech',timeout=15);headers={'User-Agent':'Qinglian-Deploy/1.0'}
 if cookie:headers['Cookie']=cookie
 if origin:headers['Origin']=origin
 if xhr:headers['X-Requested-With']='XMLHttpRequest'
 if anonymous_token:headers['Authorization']='Bearer '+cfg['clientToken']
 data=None
 if body is not None:
  data=urllib.parse.urlencode(body).encode() if form else json.dumps(body).encode();headers['Content-Type']='application/x-www-form-urlencoded' if form else 'application/json'
 try:
  c.request('POST' if body is not None else 'GET',path,body=data,headers=headers);r=c.getresponse();result=(r.status,r.getheaders(),r.read(1024*1024));return result
 finally:c.close()
def value(path,body=None,cookie='',expected=(200,),**kw):
 code,headers,data=req(path,body,cookie,**kw);assert code in expected,'Unexpected panel/API response'
 return json.loads(data)
def shape():
 with sqlite3.connect('file:/etc/x-ui/x-ui.db?mode=ro',uri=True) as db:
  db.row_factory=sqlite3.Row
  return [{k:r[k] for k in r.keys() if k not in ('up','down')} for r in db.execute('SELECT * FROM inbounds ORDER BY id')]
def cleanup():
 f=stage/'fixture.json'
 if not f.exists():return
 meta=json.loads(f.read_text());ident=meta.get('id')
 if not ident:return
 with sqlite3.connect(state) as db:
  row=db.execute('SELECT username,created FROM api_users WHERE id=?',(ident,)).fetchone()
  assert row and row[0]==meta['username'] and row[1]>=meta['started']-2
  assert db.execute('SELECT COUNT(*) FROM device_registrations WHERE user_id=? AND device=?',(ident,meta['device'])).fetchone()[0]==1
  ports=[r[0] for r in db.execute('SELECT port FROM exports WHERE user_id=?',(ident,))];db.execute("UPDATE exports SET status='revoked' WHERE user_id=?",(ident,))
 for attempt in range(40):
  open_ports=[]
  for port in ports:
   with socket.socket() as s:
    s.settimeout(.2)
    if s.connect_ex(('127.0.0.1',port))==0:open_ports.append(port)
  if not open_ports:break
  if attempt==39:raise RuntimeError('Fixture workers did not stop')
  time.sleep(.25)
 with sqlite3.connect(state) as db:
  for table in ('history','api_sessions','device_registrations','guest_sessions','exports','api_export_limit_audit','api_export_limits'):db.execute('DELETE FROM '+table+' WHERE user_id=?',(ident,))
  db.execute('DELETE FROM api_users WHERE id=?',(ident,))
 f.unlink()
def rollback():
 cleanup()
 if (stage/'x-ui.before').exists() and (stage/'engine.before').exists():
  for unit in ('x-ui','qinglian-exports'):subprocess.run(['systemctl','stop',unit],capture_output=True,timeout=45)
  shutil.copy2(stage/'x-ui.before',binary);shutil.copy2(stage/'engine.before',engine)
  for unit in ('x-ui','qinglian-exports'):run('systemctl','start',unit)
  assert req('/')[0]==200
  return True
 return False
def verify_preserved(meta):
 assert digest(config)==meta['config_sha']
 assert digest('/etc/x-ui/qinglian/exports.json')==meta['engine_config_sha']
 assert shape()==meta['inbounds']
 assert {p:req(p)[0] for p in meta['routes']}==meta['routes']
 for unit,identity in meta['identities'].items():assert run('systemctl','show',unit,'--property=MainPID,ActiveEnterTimestampMonotonic')==identity
 with sqlite3.connect('file:/etc/x-ui/x-ui.db?mode=ro',uri=True) as db:
  for ident,up,down in meta['counters']:
   current=db.execute('SELECT up,down FROM inbounds WHERE id=?',(ident,)).fetchone();assert current and current[0]>=up and current[1]>=down
 with sqlite3.connect(state) as db:
  for row in meta['users']:
   current=db.execute('SELECT id,name,username,enabled,history_consent,password_hash,token_hash FROM api_users WHERE id=?',(row[0],)).fetchone();assert list(current)==row
  for ident,up,down in meta['export_counters']:
   current=db.execute('SELECT up,down FROM exports WHERE id=?',(ident,)).fetchone();assert current and current[0]>=up and current[1]>=down
 # Both old IP API listeners retain their exact private CA and exposure boundary.
 with sqlite3.connect('file:/etc/x-ui/x-ui.db?mode=ro',uri=True) as db:
  r=db.execute("SELECT value FROM settings WHERE key='webBasePath'").fetchone();base=r[0] if r else '/'
 for port in (443,11452):
  ctx=ssl.create_default_context(cafile='/etc/x-ui/qinglian/ca.pem');c=http.client.HTTPSConnection('127.0.0.1',port,context=ctx,timeout=8)
  c.request('GET',base+'api/v1/quota',headers={'Authorization':'Bearer '+cfg['clientToken']});r=c.getresponse();assert r.status==200;r.read();c.close()
  c=http.client.HTTPSConnection('127.0.0.1',port,context=ctx,timeout=8);c.request('GET',base+'xui/qinglian/exports');r=c.getresponse();assert r.status==404;r.read();c.close()
try:
 if MODE=='rollback':
  print(json.dumps({'ok':True,'rolled_back':rollback()}))
 elif MODE=='finish':
  cleanup();meta=json.loads((stage/'before.json').read_text());verify_preserved(meta)
  assert run('systemctl','is-active','x-ui')=='active' and run('systemctl','is-active','qinglian-exports')=='active'
  print(json.dumps({'ok':True,'fixtures_removed':True,'original_routes_and_api_preserved':True,'original_accounts_and_counters_preserved':True,'unrelated_services_preserved':True,'url':'https://gaozy.tech'+meta['base']+'xui/qinglian/manage/proxies','backup':str(stage)}))
 elif MODE=='install':
  assert digest(binary)==EXPECTED_OLD_XUI and digest(engine)==EXPECTED_OLD_ENGINE,'Production changed since preflight'
  assert digest(stage/'new-x-ui')==EXPECTED_XUI and digest(stage/'new-engine.py')==EXPECTED_ENGINE
  meta={'config_sha':digest(config),'engine_config_sha':digest('/etc/x-ui/qinglian/exports.json'),'inbounds':shape()}
  units=('qinglian-hy2','qinglian-remote','server-hub','tingyu-music','dsh','dsh-control','openlist-astrbot','openlist-progress','tgweb')
  meta['identities']={u:run('systemctl','show',u,'--property=MainPID,ActiveEnterTimestampMonotonic') for u in units}
  meta['routes']={p:req(p)[0] for p in ('/','/panel/','/panel/health','/music/','/music/api/health','/dsh/','/tgweb/healthz')}
  with sqlite3.connect('file:/etc/x-ui/x-ui.db?mode=ro',uri=True) as db:
   setting=db.execute("SELECT value FROM settings WHERE key='webBasePath'").fetchone();base=setting[0] if setting else '/';meta['base']=base
   owner=db.execute('SELECT username,password FROM users WHERE id=?',(cfg['ownerId'],)).fetchone();assert owner
   meta['counters']=[list(r) for r in db.execute('SELECT id,up,down FROM inbounds')]
   with sqlite3.connect(stage/'panel.before.db') as dest:db.backup(dest)
  with sqlite3.connect(state) as db:
   meta['users']=[list(r) for r in db.execute('SELECT id,name,username,enabled,history_consent,password_hash,token_hash FROM api_users')]
   meta['export_counters']=[list(r) for r in db.execute('SELECT id,up,down FROM exports')]
   with sqlite3.connect(stage/'state.before.db') as dest:db.backup(dest)
  (stage/'before.json').write_text(json.dumps(meta));shutil.copy2(binary,stage/'x-ui.before');shutil.copy2(engine,stage/'engine.before');shutil.copy2(config,stage/'config.before.json')
  phase='replace_services';changed=True
  for unit in ('x-ui','qinglian-exports'):run('systemctl','stop',unit)
  replacement=binary.with_name('.qinglian-forward-proxy-new');shutil.copy2(stage/'new-x-ui',replacement);replacement.chmod(0o755);os.replace(replacement,binary)
  replacement=engine.with_name('.forward-proxy-engine-new');shutil.copy2(stage/'new-engine.py',replacement);replacement.chmod(0o644);os.replace(replacement,engine)
  for unit in ('x-ui','qinglian-exports'):run('systemctl','start',unit)
  for attempt in range(40):
   try:assert req('/')[0]==200 and run('systemctl','is-active','qinglian-exports')=='active';break
   except Exception:
    if attempt==39:raise
    time.sleep(.5)
  phase='panel_login'
  code,headers,body=req(base+'login',{'username':owner[0],'password':owner[1]},form=True);assert code==200 and json.loads(body).get('success')
  jar=http.cookies.SimpleCookie()
  for key,val in headers:
   if key.lower()=='set-cookie':jar.load(val)
  cookie='; '.join(key+'='+v.value for key,v in jar.items());assert cookie
  panel=base+'xui/qinglian/';assert req(panel+'manage/nodes',cookie=cookie)[0]==200
  assert req(panel+'exports',{},cookie=cookie,origin='https://foreign.invalid')[0]==403
  assert req(panel+'exports/'+'a'*32+'/profile',anonymous_token=True)[0]==401
  phase='create_synthetic_account'
  fixture={'username':'proxy-test-'+secrets.token_hex(6),'device':secrets.token_hex(32),'started':int(time.time())}
  (stage/'fixture.json').write_text(json.dumps(fixture))
  with sqlite3.connect(state) as db:assert db.execute('SELECT COUNT(*) FROM api_users WHERE username=?',(fixture['username'],)).fetchone()[0]==0
  # An explicitly consenting synthetic account, never an existing user's account.
  c=DomainTLS('gaozy.tech',timeout=15);body=json.dumps({'username':fixture['username'],'password':secrets.token_hex(24),'historyConsent':'domains-permanent-v1'}).encode();c.request('POST',base+'api/v1/exports/register',body=body,headers={'Content-Type':'application/json','X-Qinglian-Device':fixture['device']});r=c.getresponse();assert r.status==200;r.read();c.close()
  with sqlite3.connect(state) as db:fixture['id']=db.execute('SELECT id FROM api_users WHERE username=?',(fixture['username'],)).fetchone()[0]
  (stage/'fixture.json').write_text(json.dumps(fixture));phase='create_authenticated_proxies';profiles=[]
  limitpath=panel+'api-users/'+fixture['id']+'/export-quota'
  assert value(limitpath,{'weeklyMiB':2},cookie)['quota']['weeklyBytes']==2*1048576
  for protocol in ('socks5','http'):
   data={'userId':fixture['id'],'requestId':str(uuid.uuid4()),'protocol':protocol,'sizeMiB':1,'remark':'Synthetic proxy check'}
   result=value(panel+'exports',data,cookie,expected=(202,));ident=result['id'];assert value(panel+'exports',data,cookie)['id']==ident
   for attempt in range(30):
    code,_,body=req(panel+'exports/'+ident+'/profile',cookie=cookie)
    if code==200:profile=json.loads(body)['profile'];assert 'inbound' not in profile;profiles.append(profile['proxy']);break
    assert code==202
    if attempt==29:raise RuntimeError('Worker readiness timeout')
    time.sleep(.5)
  with sqlite3.connect(state) as db:assert db.execute("SELECT SUM(total),COUNT(*) FROM exports WHERE user_id=? AND kind='export'",(fixture['id'],)).fetchone()==(2*1048576,2)
  assert req(panel+'exports',{'userId':fixture['id'],'requestId':str(uuid.uuid4()),'protocol':'socks5','sizeMiB':1},cookie=cookie)[0]==409
  reduced=value(limitpath,{'weeklyMiB':1},cookie)['quota'];assert reduced['remainingBytes']==0 and reduced['allocatedBytes']==2*1048576
  assert value(limitpath,{'weeklyMiB':4},cookie)['quota']['remainingBytes']==2*1048576
  assert value(limitpath,{'resetDefault':True},cookie)['quota']['weeklyBytes']==256*1024**3
  assert '生成代理'.encode() in req(panel+'manage/proxies',cookie=cookie)[2]
  verify_preserved(meta)
  # The caller must never log this private payload; only aggregate results are printed.
  print(json.dumps({'ok':True,'phase':'ready_for_public_probe','private':{'proxies':profiles,'private_ca':P('/etc/x-ui/qinglian/ca.pem').read_text(),'api_base':base},'backup':str(stage)}))
 else:raise RuntimeError('Unsupported mode')
except Exception as error:
 restored=False
 try:
  if changed or MODE=='finish':restored=rollback()
  else:cleanup()
 except Exception:pass
 print(json.dumps({'ok':False,'phase':phase,'error_type':type(error).__name__,'rolled_back':restored}))
