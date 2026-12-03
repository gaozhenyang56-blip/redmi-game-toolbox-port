// Unauthenticated integration only: no phone number, login code or messages.
const {createRequire} = require('module');
const requireUpstream = createRequire(process.env.TGWEB_TWEB + '/package.json');
const {chromium} = requireUpstream('@playwright/test');
let stage='launch';
(async () => {
 const local = new URL(process.env.TGWEB_TEST_URL).hostname === '127.0.0.1';
 const args=['--host-resolver-rules=MAP *.telegram.org ~NOTFOUND, MAP web.telegram.org ~NOTFOUND'];
 if(local) {
  if(!/^[A-Za-z0-9+/]{43}=$/.test(process.env.TGWEB_TEST_SPKI || ''))throw Error('Missing loopback test certificate pin');
  args.push('--ignore-certificate-errors-spki-list='+process.env.TGWEB_TEST_SPKI);
 }
 const browser=await chromium.launch({headless:true,args});
 try {
  const context=await browser.newContext({viewport:{width:1280,height:900}});
  const page=await context.newPage();
  const missing=[];let receivedFrames=0, sockets=0;
  page.on('response',res=>{if(res.status()>=400 && new URL(res.url()).pathname.startsWith('/tgweb/')) missing.push({path:new URL(res.url()).pathname,status:res.status()});});
  page.on('websocket',socket=>{sockets++;socket.on('framereceived',()=>receivedFrames++);if(!new URL(socket.url()).pathname.startsWith('/tgweb/_mt/')) throw Error('Unexpected WebSocket target');});
  stage='load';
  await page.goto(process.env.TGWEB_TEST_URL+'/tgweb/',{waitUntil:'domcontentloaded',timeout:60000});
  stage='qr';
  await page.locator('canvas[class*="qrCanvas"]').waitFor({state:'visible',timeout:90000});
  console.log(JSON.stringify({stage:'qr-rendered'}));stage='service-worker';
  const scope=await page.evaluate(async()=>{const registration=await Promise.race([navigator.serviceWorker.ready,new Promise((_,reject)=>setTimeout(()=>reject(Error('SW_TIMEOUT')),20000))]);return new URL(registration.scope).pathname;});
  if(scope!=='/tgweb/' || missing.length) throw Error(JSON.stringify({scope,sockets,receivedFrames,missing}));
  // Tests persistence plumbing, without storing or reading any login credentials.
  const stores=await page.evaluate(async()=>({databases:(await indexedDB.databases()).length,secure:isSecureContext}));
  if(!stores.secure || stores.databases<1)throw Error('Missing secure storage');
  console.log(JSON.stringify({qrRendered:true,scope,sockets,receivedFrames,assetErrors:missing.length,secureStorage:true}));
 } finally {await browser.close();}
})().catch(error=>{console.error(JSON.stringify({failure:true,stage,errorType:error.name}));process.exit(1);});
