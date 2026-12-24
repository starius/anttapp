const {chromium}=await import(process.env.PLAYWRIGHT_MODULE||'/tmp/antt-reader-testing/node_modules/playwright-core/index.mjs');
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const data=JSON.parse(await fs.readFile(new URL('../web/course.json',import.meta.url),'utf8'));
const base=process.env.READER_URL||'http://127.0.0.1:8791/';
const all=data.chapters.flatMap(c=>c.lessons),core=data.chapters.filter(c=>!c.optional).flatMap(c=>c.lessons);
const browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/nix/store/mrgssl54nka59p9kvyjmw4082iaagz2d-ungoogled-chromium-159.0.8154.58/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const errors=[],report={languages:{},checks:[],screenshots:[]};
async function open(locale='en',width=390){
 const context=await browser.newContext({viewport:{width,height:844},locale:locale==='en'?'en-US':'ru-RU',hasTouch:true,reducedMotion:'reduce'});
 const page=await context.newPage();page.on('pageerror',e=>errors.push(String(e)));
 await page.route('**/*',r=>{assert.ok(r.request().url().startsWith(base),'offline assets only');return r.continue();});
 await page.goto(base);await page.waitForFunction(()=>window.readerReady);return {context,page};
}
const click=(page,selector)=>page.locator(selector).first().click();
const overflow=page=>page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);
async function success(page,e){
 if(e.kind==='fill')await page.locator('[data-fragment]').fill(e.accepted[0]);else await click(page,'[data-option="'+e.correct+'"]');
 await click(page,'[data-check]');assert.equal(await page.locator('.feedback:not(.wrong)').count(),1);
}
try{
for(const lang of data.locales){
 const {context,page}=await open(lang);assert.equal(await page.locator('html').getAttribute('lang'),lang);
 await page.screenshot({path:`validation/home-${lang}.png`,fullPage:true});report.screenshots.push(`home-${lang}.png`);
 let checked=0,questions=0,hints=0,fills=0;
 for(const chapter of data.chapters){
  console.log('Checking',lang,chapter.id);
  const head=page.locator(`[data-chapter="${chapter.id}"]`),fromHome=await head.count()>0;
  if(fromHome&&await head.getAttribute('aria-expanded')!=='true')await head.click();
  for(let li=0;li<chapter.lessons.length;li++){
   const l=chapter.lessons[li];if(li===0&&fromHome)await click(page,`[data-lesson="${l.id}"]`);
   assert.equal(await page.locator('h1').textContent(),l.title[lang]);assert.ok((await page.locator('.reading .prose').textContent()).length>100);
   assert.equal(await page.locator('[data-option],[data-fragment]').count(),0,'read before solving');await click(page,'[data-ready]');
   for(let ei=0;ei<l.exercises.length;ei++){
    const e=l.exercises[ei];assert.equal(await page.locator('.exercise h2').textContent(),e.question[lang]);
    assert.ok((await page.locator('.exercise-progress').textContent()).includes(`${ei+1}`));
    assert.equal(await page.locator('.hint').count(),0,'hints belong to each question');
    await click(page,'[data-check]');assert.equal(await page.locator('.feedback').count(),0,'no empty completion');
    if(e.kind==='fill'){
     fills++;assert.equal(await page.locator('.fill-template').textContent(),e.template);
     if(e.palette.length){await click(page,'[data-symbol]');assert.equal(await page.locator('[data-fragment]').inputValue(),e.palette[0]);}
     await page.locator('[data-fragment]').fill('__not_a_fragment__');
    }else{await click(page,'[data-option="1"]');if(e.kind==='code-choice')assert.equal(await page.locator('.option pre').count(),3);}
    await click(page,'[data-check]');assert.ok((await page.locator('.feedback.wrong').textContent()).includes(e.kind==='fill'?e.incorrect[lang]:e.options[1].feedback[lang]));
    assert.equal(await page.evaluate(id=>progress.lessons[id].complete,l.id),false,'lesson awaits all questions');
    for(let h=1;h<=3;h++){await click(page,'[data-hint]');assert.equal(await page.locator('.hint').count(),h);hints++;}
    if(li===0){
     await click(page,`[data-term="${l.terms[0]}"]`);assert.equal(await page.locator('body').evaluate(n=>n.classList.contains('modal-open')),true);
     await click(page,'[data-close]');assert.equal(await page.locator('.hint').count(),3);
     if(e.kind==='fill')assert.equal(await page.locator('[data-fragment]').inputValue(),'__not_a_fragment__');else assert.equal(await page.locator('[data-option="1"]').getAttribute('aria-pressed'),'true');
    }
    if(e.kind==='fill'){
     await page.locator('[data-fragment]').fill('  '+e.accepted[0]+'  ');await page.locator('[data-fragment]').press('Enter');
    }else await success(page,e);
    assert.equal(await page.locator('.feedback:not(.wrong)').count(),1);assert.ok((await page.locator('.feedback').textContent()).includes(e.kind==='fill'?e.feedback[lang]:e.options[e.correct].feedback[lang]));
    assert.equal(await page.evaluate(id=>progress.lessons[id].complete,l.id),ei===l.exercises.length-1,'complete only after every question');
    assert.equal(await overflow(page),false,l.id+'/'+e.id+' overflow');
    if(ei===l.exercises.length-1){await page.locator('.reflection').fill(`${lang} note ${l.id}`);if(['now','model','project-adds','goal'].includes(l.id)){await page.screenshot({path:`validation/${l.id}-${lang}.png`,fullPage:true});report.screenshots.push(`${l.id}-${lang}.png`);}}
    questions++;await click(page,'[data-next]');
   }
   checked++;
  }
 }
 assert.equal(await page.evaluate(()=>completed()),core.length);await page.reload();await page.waitForFunction(()=>window.readerReady);assert.equal(await page.evaluate(()=>completed()),core.length);
 await page.locator('[data-route="inventory"]').last().click();
 await page.locator('[data-search]').fill(lang==='en'?'precondition':'предуслов');assert.ok(await page.locator('.term-card').count()>0);
 await page.locator('[data-search]').fill('≡');assert.ok(await page.locator('.term-card').count()>0);await click(page,'.term-card');await page.keyboard.press('Escape');assert.equal(await page.locator('.modal').count(),0);
 await page.locator('[data-search]').fill('');await page.screenshot({path:`validation/inventory-${lang}.png`,fullPage:true});
 await click(page,'[data-route="review"]');assert.equal(await page.locator('.review-card').count(),all.length);
 await click(page,'[data-route="settings"]');const downloaded=page.waitForEvent('download');await click(page,'[data-export]');const download=await downloaded;const exported=JSON.parse(await fs.readFile(await download.path(),'utf8'));
 assert.equal(Object.values(exported.lessons).filter(r=>r.complete).length,all.length);assert.equal(Object.values(exported.lessons).flatMap(r=>Object.values(r.exercises)).filter(r=>r.complete).length,questions);
 const before=await page.evaluate(()=>JSON.stringify(progress));await page.evaluate(()=>window.importProgressText('{"invalid":true}'));assert.equal(await page.evaluate(()=>JSON.stringify(progress)),before);
 await page.evaluate(json=>window.importProgressText(json),JSON.stringify(exported));await click(page,'[data-merge]');assert.equal(await page.evaluate(()=>completed()),core.length);assert.equal(await page.evaluate(()=>modalScroll),null);
 await click(page,'[data-size="large"]');assert.ok(await page.locator('body').evaluate(n=>n.classList.contains('font-large')));
 await click(page,'[data-reset]');await page.locator('[data-close]').last().click();assert.equal(await page.evaluate(()=>completed()),core.length);
 report.languages[lang]={lessons:checked,questions,completions:fills,hintReveals:hints,wrongAnswers:true,emptyAnswers:true,notes:true,exportImport:true,persistence:true,noPageOverflow:true};await context.close();
}
// Migrate the user's one-question notebook without marking new questions complete.
{
 const {context,page}=await open();const legacy={format:'antt-reader',version:1,language:'ru',lessons:{claim:{complete:true,attempts:2,hints:1,reviews:1,due:123,read:true},now:{complete:true,attempts:5,hints:2,reviews:2,due:456,read:true}},seen:['now','context'],notes:{now:'Моя прежняя заметка'},size:'large',last:null};
 await page.evaluate(v=>localStorage.setItem('antt-reader-v1',JSON.stringify(v)),legacy);await page.reload();await page.waitForFunction(()=>window.readerReady);
 const migrated=await page.evaluate(()=>progress);assert.equal(migrated.lessons.claim.complete,true);assert.equal(migrated.lessons.now.complete,true);assert.equal(migrated.lessons.now.exercises.read.complete,true);assert.equal(migrated.lessons.now.exercises['choose-code'].complete,false);assert.equal(migrated.lessons.now.attempts,5);assert.equal(migrated.lessons.now.due,456);assert.equal(migrated.notes.now,legacy.notes.now);for(const id of legacy.seen)assert.ok(migrated.seen.includes(id));
 await page.evaluate(()=>openLesson('now'));await click(page,'[data-ready]');assert.equal(await page.evaluate(()=>currentExercise().id),'choose-code');await success(page,all.find(l=>l.id==='now').exercises[1]);await click(page,'[data-next]');
 await page.locator('[data-fragment]').fill('no');await click(page,'[data-hint]');await page.locator('[data-language]').selectOption('en');assert.equal(await page.locator('[data-fragment]').inputValue(),'no');assert.equal(await page.locator('.hint').count(),1);
 await page.reload();await page.waitForFunction(()=>window.readerReady);assert.equal(await page.locator('[data-fragment]').inputValue(),'no');assert.equal(await page.locator('.hint').count(),1);assert.equal(await page.evaluate(()=>currentExercise().id),'fill');
 await page.evaluate(json=>window.importProgressText(json),JSON.stringify(legacy));await click(page,'[data-merge]');assert.equal(await page.evaluate(()=>progress.lessons.now.exercises['choose-code'].complete),true);assert.equal(await page.evaluate(()=>progress.notes.now),legacy.notes.now);
 // Malformed subrecords must not alter saved progress.
 const broken=await page.evaluate(()=>JSON.parse(JSON.stringify(progress)));broken.lessons.now.exercises.fill.attempts=-1;const before=await page.evaluate(()=>JSON.stringify(progress));await page.evaluate(json=>window.importProgressText(json),JSON.stringify(broken));assert.equal(await page.evaluate(()=>JSON.stringify(progress)),before);
 report.checks.push('Legacy progress preserves completed lessons, answers, notes and due dates; added questions remain available','Resume and language switching preserve fill answer, current exercise and hints','Legacy imports preserve newly completed questions','Malformed per-question records are rejected without changing progress');await context.close();
}
// Real touch input over the Inventory, its edges and nested definitions.
{
 const {context,page}=await open();await page.evaluate(()=>openLesson('now'));await click(page,'[data-ready]');await page.evaluate(()=>instantScroll(0,Math.min(650,document.documentElement.scrollHeight-innerHeight)));
 const y=await page.evaluate(()=>scrollY);assert.ok(y>0);const backgroundTop=await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top);
 await page.evaluate(()=>openInventoryModal());assert.equal(await page.locator('#app').evaluate(n=>n.inert),true);assert.equal(await page.locator('body').evaluate(n=>getComputedStyle(n).position),'fixed');
 const cdp=await context.newCDPSession(page);
 async function swipe(from,to){await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:220,y:from}]});for(let i=1;i<=8;i++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:220,y:from+(to-from)*i/8}]});await page.waitForTimeout(20);}await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await page.waitForTimeout(250);}
 const top=await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top);assert.ok(Math.abs(top-backgroundTop)<1);
 await swipe(650,250);assert.ok(await page.locator('.modal').evaluate(n=>n.scrollTop)>0,'Inventory scrolls under a finger');assert.ok(Math.abs(await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top)-top)<1);
 await page.locator('.modal').evaluate(n=>n.scrollTop=n.scrollHeight);await swipe(650,250);await page.mouse.move(220,400);await page.mouse.wheel(0,1200);await page.waitForTimeout(100);assert.equal(await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top),top,'no chaining at bottom');
 await page.locator('.modal').evaluate(n=>n.scrollTop=0);await swipe(250,650);assert.equal(await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top),top,'no chaining at top');
 await page.locator('#overlay [data-search]').fill('Γ');await click(page,'#overlay .term-card');assert.equal(await page.locator('body').evaluate(n=>n.classList.contains('modal-open')),true);await click(page,'[data-close]');assert.equal(await page.locator('#overlay [data-search]').inputValue(),'Γ');assert.equal(await page.locator('.reading').evaluate(n=>n.getBoundingClientRect().top),top);
 await page.keyboard.press('Escape');assert.equal(await page.evaluate(()=>scrollY),y);assert.equal(await page.locator('#app').evaluate(n=>n.inert),false);assert.equal(await page.locator('body').evaluate(n=>n.classList.contains('modal-open')),false);
 await page.evaluate(()=>openInventoryModal());await page.evaluate(()=>window.readerBack());assert.equal(await page.evaluate(()=>scrollY),y);
 await page.evaluate(()=>openTerm('now'));await page.evaluate(()=>navigate('settings'));assert.equal(await page.evaluate(()=>modalScroll),null);assert.equal(await page.locator('#app').evaluate(n=>n.inert),false);
 await click(page,'[data-source]');await page.keyboard.press('Tab');assert.equal(await page.locator('.modal').evaluate(n=>n.contains(document.activeElement)),true);await page.keyboard.press('Escape');
 await click(page,'[data-reset]');await click(page,'[data-clear]');assert.equal(await page.locator('.modal').count(),0);assert.equal(await page.locator('#app').evaluate(n=>n.inert),false);
 report.checks.push('Touch swipes scroll Inventory without moving background','Top/bottom touch and wheel overscroll do not chain to lesson','Nested Inventory definitions keep background locked and preserve search','Closing restores exact lesson scroll position','Android back, navigation, reset and imports release modal lock','Modal keyboard focus stays inside dialog');await context.close();
}
// Larger reading size and desktop code-choice layout.
{
 const {context,page}=await open('ru',1100);await page.evaluate(()=>{progress.size='large';openLesson('recursive-filter');});await click(page,'[data-ready]');await success(page,all.find(l=>l.id==='recursive-filter').exercises[0]);await click(page,'[data-next]');assert.equal(await overflow(page),false);await page.screenshot({path:'validation/desktop-ru.png',fullPage:true});await context.close();report.checks.push('Desktop and larger text code-choice layout');
}
assert.deepEqual(errors,[]);report.errors=errors;await fs.writeFile('validation/browser-results.json',JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));
}finally{await browser.close();}
