"""Layer only runtime public assets under the freshly built bundle."""
import shutil,sys
from pathlib import Path
root=Path(sys.argv[1]);out=root/'dist'
for name in ('assets','changelogs'):
 shutil.copytree(root/'public'/name,out/name,dirs_exist_ok=True)
for name in ('site.webmanifest','site_apple.webmanifest','browserconfig.xml','version','embed.html','SOURCE.txt','LICENSE.txt','decoderWorker.min.js','encoderWorker.min.js','waveWorker.min.js','encoderWorker.min.wasm','decoderWorker.min.wasm','recorder.min.js'):
 p=root/'public'/name
 if p.exists():shutil.copyfile(p,out/name)
assert (out/'index.html').is_file()
assert not (out/'snapshot.html').exists()
assert '/tgweb/' in (out/'index.html').read_text()
