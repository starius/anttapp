const {chromium}=await import(process.env.PLAYWRIGHT_MODULE||'/tmp/antt-reader-testing/node_modules/playwright-core/index.mjs');
import assert from 'node:assert/strict';import fs from 'node:fs/promises';import {createHash} from 'node:crypto';
const browser=await chromium.launch({executablePath:process.env.CHROMIUM||'/nix/store/mrgssl54nka59p9kvyjmw4082iaagz2d-ungoogled-chromium-159.0.8154.58/bin/chromium',headless:true,args:['--no-sandbox']});
const checks=[];
try{for(const [locale,expected] of [['en-US','en'],['ru-RU','ru'],['de-DE','en']]){
 const context=await browser.newContext({locale,viewport:{width:390,height:844},reducedMotion:'reduce'});const page=await context.newPage();
 await page.goto(process.env.READER_URL||'http://127.0.0.1:8791/');await page.waitForFunction(()=>window.readerReady);assert.equal(await page.locator('html').getAttribute('lang'),expected);
 await page.locator('[data-lesson="claim"]').first().click();assert.equal(await page.locator('.exercise').textContent().then(x=>x.includes('g x')),false);
 await page.evaluate(()=>window.nativeNotice('fileReadWriteError'));assert.equal(await page.locator('#toast').textContent(),await page.evaluate(()=>tr('fileReadWriteError')));
 await page.locator('[data-ready]').click();await page.locator('[data-option="0"]').click();await page.locator('[data-check]').click();assert.equal(await page.locator('.feedback:not(.wrong)').count(),1);
 await page.evaluate(()=>openLesson('goal'));assert.equal(await page.locator('.reading .flow-caption').textContent().then(s=>s.includes('Γ')),false);
 checks.push({locale,selectedLanguage:expected,localizedNativeMessages:true,basicFirstLessonDiagram:true,goalCaption:true});await context.close();
}
const files=['web/app.js','web/course.json','web/style.css'];const hashes={};for(const file of files)hashes[file]=createHash('sha256').update(await fs.readFile(file)).digest('hex');
await fs.writeFile('validation/final-ui-results.json',JSON.stringify({checks,hashes},null,2));console.log('Final UI checks passed.');
}finally{await browser.close();}
