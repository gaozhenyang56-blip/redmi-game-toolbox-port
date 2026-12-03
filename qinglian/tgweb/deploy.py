import hashlib,json,os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server/github'))
from ssh_common import connection,remote_json
old='b85a225e595fabf1d7015c90dc7126e61a19934762bd073c9215fa2fffd2a5d9'
package=Path(os.environ['TGWEB_PACKAGE']);binary=Path(os.environ['TGWEB_XUI'])
with connection() as client:
 remote_json(client,"import pathlib,json;p=pathlib.Path('/var/lib/tgweb-deploy');p.mkdir(mode=0o700,exist_ok=True);p.chmod(0o700);print(json.dumps({'ok':True}))")
 with client.open_sftp() as sftp:
  for source,name in ((package,'tgweb.tar.gz'),(binary,'x-ui')):
   sftp.put(str(source),'/var/lib/tgweb-deploy/'+name);sftp.chmod('/var/lib/tgweb-deploy/'+name,0o600)
 header='EXPECTED_OLD='+repr(old)+'\nEXPECTED_XUI='+repr(hashlib.sha256(binary.read_bytes()).hexdigest())+'\nEXPECTED_PACKAGE='+repr(hashlib.sha256(package.read_bytes()).hexdigest())+'\n'
 result=remote_json(client,header+Path(__file__).with_name('install_remote.py').read_text(),timeout=300)
 print('TGWEB_DEPLOY='+json.dumps(result))
 if not result.get('ok'):raise SystemExit('Deployment checks failed; see rollback status')
