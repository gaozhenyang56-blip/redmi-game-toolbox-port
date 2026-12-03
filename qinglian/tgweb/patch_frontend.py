"""Minimal reproducible patch to the pinned GPL Telegram Web K source."""
from pathlib import Path
import json,subprocess,sys
PIN='4cef169d5e1657e26440020c617f413927b50dfa'
root=Path(sys.argv[1]).resolve()
assert subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()==PIN

def replace(file,old,new):
 p=root/file;s=p.read_text();assert s.count(old)==1,(file,old);p.write_text(s.replace(old,new))
replace('vite.config.ts',"  base: '',","  base: '/tgweb/',")
replace('src/lib/mtproto/dcConfigurator.ts',
 'const chosenServer = `wss://${App.suffix.toLowerCase()}ws${dcId}${suffix}.web.telegram.org/${path}`;',
 'const chosenServer = `wss://${location.host}${import.meta.env.BASE_URL}_mt/${App.suffix.toLowerCase()}ws${dcId}${suffix}.web.telegram.org/${path}`;')
replace('src/lib/mtproto/dcConfigurator.ts',
 "chosenServer = 'https://' + subdomain + '.web.telegram.org/' + path;",
 "chosenServer = location.origin + import.meta.env.BASE_URL + '_mt/' + subdomain + '.web.telegram.org/' + path;")
# No raw-IP HTTP fallback: all MTProto transports must use the fixed TLS gateway.
replace('src/lib/mtproto/dcConfigurator.ts', 'if(Modes.ssl || !Modes.http) {','if(true) {')
for name in ('site.webmanifest','site_apple.webmanifest'):
 p=root/'public'/name;manifest=json.loads(p.read_text());manifest['id']='/tgweb/';manifest['start_url']='/tgweb/';manifest['scope']='/tgweb/';manifest.pop('scope_extensions',None);p.write_text(json.dumps(manifest))
# Preserve matching PWA assertions after our deployment-specific identity change.
p=root/'src/tests/webManifest.test.ts';s=p.read_text().replace("'https://web.telegram.org/k/'","'https://web.telegram.org/tgweb/'").replace("toBe('/k/')","toBe('/tgweb/')").replace("toBe('./')","toBe('/tgweb/')").replace('toEqual(EXPECTED_SCOPE_EXTENSIONS)','toBeUndefined()');p.write_text(s)
(root/'public'/'SOURCE.txt').write_text('Personal Telegram Web K deployment. Not operated by Telegram.\nUpstream: https://github.com/morethanwords/tweb\nCommit: '+PIN+'\nLicense: GPL-3.0-only\nLocal patch and source: https://github.com/gaozhenyang56-blip/redmi-game-toolbox-port/tree/codex/qinglian-routing-and-presence/qinglian/tgweb\n')
(root/'public'/'LICENSE.txt').write_bytes((root/'LICENSE').read_bytes())
