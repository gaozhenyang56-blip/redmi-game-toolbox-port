import hashlib,json,os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'github'))
from ssh_common import connection,remote_json
from forward_probe import connect_proxy,get_https,ProxyFailure
OLD_XUI='5e0c0078fab365a149e5a5f130696a50bb1af3c706b826e9d28148e759d94199'
OLD_ENGINE='784e0d0ce954b3d34ad88a3566839fd0c7fd93e630b6a6c3e2f03775dca0edab'
binary=Path(os.environ['QINGLIAN_SERVER_BINARY']);engine=Path(__file__).resolve().parents[1]/'export_engine.py';script=Path(__file__).with_name('remote_ops.py').read_text()
with connection() as client:
 stage=remote_json(client,"import tempfile,json,os;os.umask(0o077);print(json.dumps({'stage':tempfile.mkdtemp(prefix='qinglian-forward-proxies-',dir='/root')}))")['stage']
 with client.open_sftp() as sftp:
  for source,name in ((binary,'new-x-ui'),(engine,'new-engine.py')):sftp.put(str(source),stage+'/'+name);sftp.chmod(stage+'/'+name,0o600)
 header='STAGE='+repr(stage)+'\nEXPECTED_OLD_XUI='+repr(OLD_XUI)+'\nEXPECTED_OLD_ENGINE='+repr(OLD_ENGINE)+'\nEXPECTED_XUI='+repr(hashlib.sha256(binary.read_bytes()).hexdigest())+'\nEXPECTED_ENGINE='+repr(hashlib.sha256(engine.read_bytes()).hexdigest())+'\n'
 def remote(mode):return remote_json(client,header+'MODE='+repr(mode)+'\n'+script,timeout=300)
 installed=False
 try:
  result=remote('install')
  if not result.get('ok'):print('FORWARD_PROXY_DEPLOY='+json.dumps(result));raise RuntimeError('Server verification failed')
  installed=True;private=result.pop('private');proxies=private['proxies'];import ssl
  for proxy in proxies:
   for auth,wrong in ((False,False),(True,True)):
    rejected=False
    try:connect_proxy(proxy,'gaozy.tech',443,auth=auth,wrong=wrong).close()
    except (ProxyFailure,ConnectionError,OSError):rejected=True
    assert rejected,'Proxy accepted unauthenticated or invalid credentials'
   status,body=get_https(proxy,'gaozy.tech','/tgweb/healthz');assert status==200 and body==b'tgweb-ok\n'
   rejected=False
   try:get_https(proxy,'127.0.0.1',private['api_base']+'api/v1/quota',11452,ssl.create_default_context(cadata=private['private_ca']))
   except (ProxyFailure,ConnectionError,OSError):rejected=True
   assert rejected,'Proxy reached private management network'
  final=remote('finish');assert final.get('ok'),'Post-probe checks failed'
  final.update(public_protocols=['socks5','http'],anonymous_and_wrong_auth_rejected=True,https_connect_verified=True,private_management_blocked=True,idempotency_verified=True)
  print('FORWARD_PROXY_DEPLOY='+json.dumps(final))
 except Exception as error:
  if installed:
   try:print('FORWARD_PROXY_ROLLBACK='+json.dumps(remote('rollback')))
   except Exception:print('FORWARD_PROXY_ROLLBACK='+json.dumps({'ok':False,'manual_check_required':True}))
  raise SystemExit('Forward proxy deployment stopped; private details suppressed')
