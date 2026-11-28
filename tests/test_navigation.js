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

   const firstCard=page.locator('.profile-strip article.char').first();
   assert(await firstCard.locator('h3').count());
   assert(await firstCard.locator('.native[lang]').count());
   assert(await firstCard.getByRole('button',{name:/Read biography of/}).count());
   const speechAudit=await page.evaluate(()=>{
    const blocks=narrationBlocks();
    const cited=blocks.find(b=>b.el.querySelector('.footnote'));
    const original=blocks.filter(b=>['he','grc','arc'].includes(b.lang));
    const cardNames=blocks.filter(b=>b.el.matches('.char > .native'));
    const last=cited&&textRange(cited.el,0,cited.text.length)?.toString();
    return {cited:!!cited,citationOmitted:!cited?.text.match(/\\[\\d+\\]/),rangeMatches:last===cited?.text,original:original.length,cardNames:cardNames.length};
   });
   assert(speechAudit.cited&&speechAudit.citationOmitted&&speechAudit.rangeMatches);
   assert(speechAudit.original>0&&speechAudit.cardNames>0);
   await firstCard.getByRole('button',{name:/Read biography of/}).click();
   await page.waitForSelector('#dialog[open] .bio-native[lang]');
   await page.locator('#closeDialog').click();
   await page.goto('http://127.0.0.1:8765/#he-summary');
   await page.waitForSelector('#he-summary-s1');
   assert.equal(await page.locator('html').getAttribute('lang'),'he');
   assert.equal(await page.locator('html').getAttribute('dir'),'rtl');
   assert.equal(await page.locator('.summary-item').count(),7);
   assert(await page.evaluate(()=>narrationBlocks().every(b=>b.lang==='he')));
   await page.goto('http://127.0.0.1:8765/#he-kids');
   await page.waitForSelector('#he-kids-s1');
   assert.equal(await page.locator('.kid-page').count(),9);
   await page.goto('http://127.0.0.1:8765/#he-adult');
   await page.waitForSelector('#he-adult-s1');
   assert.equal(await page.locator('.he-scene').count(),9);
   await page.goto('http://127.0.0.1:8765/#home');
   assert.equal(await page.locator('html').getAttribute('dir'),'ltr');
   assert.deepEqual(errors,[]);
   console.log(name+' bookmark and touch image viewer passed ('+hash+')');
  }finally{await browser.close()}
 }
})().catch(e=>{console.error(e);process.exit(1)});
