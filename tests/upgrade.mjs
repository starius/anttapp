// Run the released v2 UI, then replace its assets at the same origin with v3.
import {execFileSync} from 'node:child_process';
import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const {chromium}=await import(process.env.PLAYWRIGHT_MODULE||'/tmp/antt-reader-testing/node_modules/playwright-core/index.mjs');
const base=process.env.READER_URL||'http://127.0.0.1:8791/';
const oldApk=process.env.V2_APK||new URL('../dist/antt-reader-0.2.0.apk',import.meta.url).pathname;
const temporary=await fs.mkdtemp(path.join(os.tmpdir(),'antt-reader-upgrade-'));
execFileSync('python3',['-c','import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])',oldApk,temporary]);
const browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/nix/store/mrgssl54nka59p9kvyjmw4082iaagz2d-ungoogled-chromium-159.0.8154.58/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
function answerData(chapters){
 return chapters.map(c=>({id:c.id,lessons:c.lessons.map(l=>({id:l.id,code:l.code,exercises:l.exercises.map(e=>{
  if(e.kind==='fill')return e;
  const {question,hints,...answer}=e;return answer;
 })}))}));
}
const errors=[],checks=[];
try{
 const context=await browser.newContext({viewport:{width:390,height:844},locale:'ru-RU',reducedMotion:'reduce'}),page=await context.newPage();page.on('pageerror',e=>errors.push(String(e)));
 let oldAssets=true;
 await page.route('**/*',async route=>{
  assert.ok(route.request().url().startsWith(base));if(!oldAssets)return route.continue();
  const relative=new URL(route.request().url()).pathname.replace(/^\//,'')||'index.html';
  const mime=relative.endsWith('.js')?'text/javascript':relative.endsWith('.json')?'application/json':relative.endsWith('.css')?'text/css':relative.endsWith('.ttf')?'font/ttf':'text/html';
  await route.fulfill({body:await fs.readFile(path.join(temporary,'assets/web',relative)),contentType:mime});
 });
 await page.goto(base);await page.waitForFunction(()=>window.readerReady);assert.equal(await page.evaluate(()=>data.courseRevision),2);
 const originalChapters=await page.evaluate(()=>data.chapters);
 // Make genuine progress through v2, including a gap left by an earlier update.
 await page.evaluate(()=>{
  function begin(id){openLesson(id);document.querySelector('[data-ready]').click();}
  function answer(){document.querySelector('[data-option="0"]').click();document.querySelector('[data-check]').click();}
  begin('claim');answer();begin('ensures');answer();begin('now');answer();document.querySelector('[data-next]').click();answer();document.querySelector('[data-next]').click();
  const field=document.querySelector('[data-fragment]');field.value='no';field.dispatchEvent(new Event('input'));document.querySelector('[data-hint]').click();progress.notes.now='Заметка до обновления';progress.size='large';save();
 });
 const explicit=await page.evaluate(()=>JSON.parse(localStorage.getItem('antt-reader-v1')));
 assert.equal(explicit.last.exerciseId,'fill');assert.equal(explicit.lessons.claim.complete,true);assert.equal(explicit.lessons.ensures.complete,false);
 await page.evaluate(()=>navigate('learn'));const onPath=await page.evaluate(()=>JSON.parse(localStorage.getItem('antt-reader-v1')));assert.equal(onPath.last,null,'reproduce v2 bookmark loss');
 oldAssets=false;
 async function reloadWith(value){await page.evaluate(v=>localStorage.setItem('antt-reader-v1',JSON.stringify(v)),value);await page.reload();await page.waitForFunction(()=>window.readerReady);}
 async function assertResumed(){assert.equal(await page.evaluate(()=>active?.id),'now');assert.equal(await page.evaluate(()=>currentExercise().id),'fill');assert.equal(await page.locator('[data-fragment]').inputValue(),'no');assert.equal(await page.locator('.hint').count(),1);assert.equal(await page.locator('html').getAttribute('lang'),'ru');assert.equal(await page.evaluate(()=>progress.notes.now),'Заметка до обновления');assert.equal(await page.evaluate(()=>progress.lessons.claim.complete),true);}
 await reloadWith(explicit);await assertResumed();assert.deepEqual(answerData(await page.evaluate(()=>data.chapters)),answerData(originalChapters),'all exercise identities, source excerpts and answers remain unchanged; all fill exercises stay identical');
 assert.equal(await page.evaluate(()=>progress.lessons.now.attempts),explicit.lessons.now.attempts);assert.equal(await page.evaluate(()=>progress.lessons.now.due),explicit.lessons.now.due);assert.ok(await page.locator('body').evaluate(n=>n.classList.contains('font-large')));
 checks.push('Real v2 assets upgraded at the same origin retain completions, answers, hints, notes, language, text size and review dates','Explicit v2 bookmark resumes the same fill question and typed fragment','All 155 exercise identities and answers, both choice directions and all fill exercises are retained');
 await page.locator('[data-route="learn"]').last().click();assert.equal(await page.evaluate(()=>progress.last.exerciseId),'fill');await page.locator('[data-resume]').click();await assertResumed();
 await page.locator('[data-route="settings"]').click();await page.reload();await page.waitForFunction(()=>window.readerReady);await assertResumed();checks.push('Home, Continue, Settings and reload retain the active question');
 await reloadWith(onPath);await assertResumed();assert.equal(await page.evaluate(()=>nextLesson().id),'now');checks.push('Missing v2 bookmark recovers the furthest studied lesson instead of an early gap');
 // With a completed last lesson, Continue goes forwards.
 const completed=structuredClone(onPath);completed.lessons.now.complete=true;for(const er of Object.values(completed.lessons.now.exercises))er.complete=true;
 await reloadWith(completed);assert.equal(await page.evaluate(()=>active.id),'old-new');checks.push('A completed last lesson advances to the following lesson');
 // Both exercise directions remain accessible on a fresh lesson.
 await page.evaluate(()=>openLesson('invariant'));await page.locator('[data-ready]').click();assert.equal(await page.locator('.option pre').count(),0);assert.ok((await page.locator('.options').textContent()).includes('Позиции строго до i'));await page.locator('[data-option="0"]').click();await page.locator('[data-check]').click();await page.locator('[data-next]').click();assert.equal(await page.locator('.option pre').count(),3);checks.push('Code-to-words and words-to-code choices are both visible');
 // Import into an empty installation also restores the study position.
 await page.evaluate(()=>localStorage.removeItem('antt-reader-v1'));await page.reload();await page.waitForFunction(()=>window.readerReady);await page.evaluate(json=>window.importProgressText(json),JSON.stringify(explicit));await page.locator('[data-merge]').click();await page.locator('[data-route="learn"]').last().click();await page.locator('[data-resume]').click();await assertResumed();checks.push('Importing a v2 export restores its bookmark on a fresh notebook');
 assert.deepEqual(errors,[]);await fs.writeFile('validation/upgrade-results.json',JSON.stringify({version:'0.3.1',oldApk,checks,errors},null,2));console.log(JSON.stringify({checks,errors},null,2));await context.close();
}finally{await browser.close();await fs.rm(temporary,{recursive:true,force:true});}
