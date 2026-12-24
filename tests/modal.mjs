// Touch regression checks with the normal animated UI, at a narrower phone size.
const {chromium}=await import(process.env.PLAYWRIGHT_MODULE||'/tmp/antt-reader-testing/node_modules/playwright-core/index.mjs');
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/nix/store/mrgssl54nka59p9kvyjmw4082iaagz2d-ungoogled-chromium-159.0.8154.58/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
try{
 const context=await browser.newContext({viewport:{width:360,height:740},deviceScaleFactor:2,isMobile:true,hasTouch:true,locale:'ru-RU',reducedMotion:'no-preference'}),page=await context.newPage();
 const errors=[];page.on('pageerror',e=>errors.push(String(e)));await page.goto(process.env.READER_URL||'http://127.0.0.1:8791/');await page.waitForFunction(()=>window.readerReady);
 await page.evaluate(()=>openLesson('now'));await page.locator('[data-ready]').click();await page.locator('[data-option="0"]').click();await page.locator('[data-check]').click();await page.locator('[data-next]').click();await page.locator('[data-option="1"]').click();await page.locator('[data-hint]').click();await page.waitForTimeout(500);
 await page.evaluate(()=>instantScroll(0,650));const y=await page.evaluate(()=>scrollY),top=await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top);await page.evaluate(()=>openInventoryModal());
 const cdp=await context.newCDPSession(page);
 async function swipe(x1,y1,x2,y2){await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:x1,y:y1}]});for(let i=1;i<=10;i++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x1+(x2-x1)*i/10,y:y1+(y2-y1)*i/10}]});await page.waitForTimeout(20);}await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await page.waitForTimeout(400);}
 await swipe(220,600,220,250);assert.ok(await page.locator('.modal').evaluate(n=>n.scrollTop)>0);assert.equal(await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top),top);
 await page.locator('.modal').evaluate(n=>n.scrollTop=n.scrollHeight);await swipe(220,600,220,250);assert.equal(await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top),top);
 await swipe(3,600,3,250);assert.equal(await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top),top,'backdrop does not scroll the lesson');
 await page.evaluate(()=>openTerm('axiom'));const pre=page.locator('.modal .codebox pre');await pre.scrollIntoViewIfNeeded();assert.ok(await pre.evaluate(n=>n.scrollWidth>n.clientWidth));const box=await pre.boundingBox();await swipe(box.x+box.width-20,box.y+25,box.x+20,box.y+25);assert.ok(await pre.evaluate(n=>n.scrollLeft)>0,'long code can still pan horizontally');
 await page.screenshot({path:'validation/modal-touch-ru.png'});await page.evaluate(()=>window.readerBack());await page.waitForTimeout(500);assert.equal(await page.evaluate(()=>scrollY),y);assert.equal(await page.evaluate(()=>exerciseIndex),1);assert.equal(await page.locator('[data-option="1"]').getAttribute('aria-pressed'),'true');assert.equal(await page.locator('.hint').count(),1);
 // The reference explanation and new questions fit a narrow phone with larger text.
 await page.evaluate(()=>{progress.size='large';renderLesson();});assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1),false);
 await page.evaluate(()=>openTerm('context'));assert.ok((await page.locator('.modal .prose').textContent()).includes('Γ'));await page.keyboard.press('Escape');assert.equal(await page.evaluate(()=>modalScroll),null);
 assert.deepEqual(errors,[]);const report={version:'0.3.1',viewport:{width:360,height:740},normalMotion:true,verticalTouchScroll:true,backgroundStable:true,boundaryAndBackdropGestures:true,horizontalCodeTouchScroll:true,exactScrollRestored:true,activeQuestionChoiceAndHintsPreserved:true,largeTextFits:true,errors};
 await fs.writeFile('validation/modal-results.json',JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));await context.close();
}finally{await browser.close();}
