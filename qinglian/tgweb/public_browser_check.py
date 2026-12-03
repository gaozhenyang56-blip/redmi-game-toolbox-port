import asyncio,json,os,urllib.parse
from playwright.async_api import async_playwright
async def main():
 proxy=None
 raw=os.environ.get('HTTPS_PROXY') or os.environ.get('HTTP_PROXY')
 if raw:
  parsed=urllib.parse.urlparse(raw);proxy={'server':f'{parsed.scheme}://{parsed.hostname}:{parsed.port}'}
  if parsed.username:proxy['username']=urllib.parse.unquote(parsed.username)
  if parsed.password:proxy['password']=urllib.parse.unquote(parsed.password)
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,proxy=proxy)
  try:
   context=await browser.new_context(viewport={'width':1280,'height':900})
   page=await context.new_page();missing=[]
   def response(res):
    path=urllib.parse.urlparse(res.url).path
    if res.status>=400 and path.startswith('/tgweb/'):missing.append({'path':path,'status':res.status})
   page.on('response',response)
   response=await page.goto('https://gaozy.tech/tgweb/',wait_until='domcontentloaded',timeout=60000)
   assert response.status==200
   await page.locator('canvas[class*="qrCanvas"]').wait_for(state='visible',timeout=90000)
   scope=await page.evaluate('''async()=>{const r=await Promise.race([navigator.serviceWorker.ready,new Promise((_,reject)=>setTimeout(()=>reject(Error('SW_TIMEOUT')),20000))]);return new URL(r.scope).pathname}''')
   assert scope=='/tgweb/' and not missing
   rotated=None
   if os.environ.get('TGWEB_LONG_CHECK')=='1':
    original=await page.locator('canvas[class*="qrCanvas"]').evaluate('(canvas)=>canvas.toDataURL()')
    await page.wait_for_function("(original)=>{const canvas=document.querySelector('canvas[class*=\"qrCanvas\"]');return canvas && canvas.toDataURL()!==original}",arg=original,timeout=70000)
    rotated=True
    await page.reload(wait_until='domcontentloaded',timeout=60000)
    await page.locator('canvas[class*="qrCanvas"]').wait_for(state='visible',timeout=60000)
   assert not missing and urllib.parse.urlparse(page.url).path=='/tgweb/'
   print(json.dumps({'qr_rotation_and_reload':rotated,'public_https':True,'qr_rendered':True,'service_worker_scope':scope,'missing_assets':missing,'final_path':urllib.parse.urlparse(page.url).path}))
  finally:await browser.close()
try:asyncio.run(main())
except Exception as e:print(json.dumps({'ok':False,'error_type':type(e).__name__}));raise SystemExit(1)
