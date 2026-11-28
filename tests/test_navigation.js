const assert=require('node:assert/strict');
const {chromium,webkit,devices}=require('playwright');
(async()=>{
 for(const [name,engine,device] of [['Chromium',chromium,devices['Pixel 7']],['WebKit',webkit,devices['iPhone 13']]]){
  const browser=await engine.launch({headless:true});
  try{
   const page=await browser.newPage({...device});
   await page.route('**/*',route=>route.request().url().startsWith('http://127.0.0.1:8765/')?route.continue():route.abort());
   const errors=[];page.on('pageerror',e=>errors.push(e.message));
   await page.goto('http://127.0.0.1:8765/#adult');
   await page.waitForSelector('#prologue-s2-b1');
   const history=await page.evaluate(()=>history.length);
   await page.evaluate(()=>{const el=document.getElementById('prologue-s2-b1');const r=el.getBoundingClientRect();const line=viewportBounds().line;document.documentElement.style.scrollBehavior='auto';scrollTo(0,scrollY+r.top+r.height*.3-line)});
   await page.waitForFunction(()=>location.hash.startsWith('#prologue-s2-b1~'));
   const hash=await page.evaluate(()=>location.hash);
   assert.equal(await page.evaluate(()=>history.length),history);
   await page.reload();
   await page.waitForSelector('#prologue-s2-b1');
   await page.waitForFunction(()=>!restoringReading);
   const restored=await page.evaluate(()=>{const [id,p]=location.hash.slice(1).split('~');const r=document.getElementById(id).getBoundingClientRect();return Math.abs((viewportBounds().line-r.top)/r.height-Number(p)/1000)});
   assert(restored<.15,'reading position not restored: '+restored);
   const image=page.locator('.story-lead .raster-art img:not(.placeholder-image)').first();
   await image.scrollIntoViewIfNeeded();
   await image.tap();
   await page.waitForSelector('#imageViewer[open]');
   assert.equal(await page.locator('#expandedImage').evaluate(el=>getComputedStyle(el).objectFit),'contain');
   await page.waitForFunction(()=>document.querySelector('#expandedImage').naturalWidth>0);
   await page.locator('#closeImageViewer').tap();
   await page.waitForSelector('#imageViewer[open]',{state:'detached'});
   const note=page.locator('[data-audio-scene="prologue:0"] .footnote a').first();
   await note.scrollIntoViewIfNeeded();
   const target=await note.getAttribute('data-footnote');
   assert(target.startsWith('adult-ref-'));
   await note.tap();
   await page.waitForFunction(id=>location.hash==='#'+id&&!restoringReading,target);
   assert(await page.locator('#'+target+' a').count());
   await page.goBack();
   await page.waitForFunction(()=>!location.hash.startsWith('#adult-ref-')&&!restoringReading);
   assert(await note.count());
   assert(await page.locator('.methodology a[href="https://github.com/barakplasma/hammer-and-flame"]').count());
   assert.deepEqual(errors,[]);
   console.log(name+' bookmark and touch image viewer passed ('+hash+')');
  }finally{await browser.close()}
 }
})().catch(e=>{console.error(e);process.exit(1)});
