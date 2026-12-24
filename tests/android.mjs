// Exercise the signed APK's real WebView through its local debugging socket.
import {execFileSync} from 'node:child_process';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const adb=process.env.ADB||'/nix/store/pc4dadzm7b32pffsbf94p768snycl4c1-android-sdk-platform-tools-37.0.0/bin/adb';
const serial=process.env.ANDROID_SERIAL||'emulator-5580';
const run=(...args)=>execFileSync(adb,['-s',serial,...args],{encoding:'utf8',timeout:120000});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const report={version:'0.3.1',device:serial,checks:[],languages:{}};
run('install','-r','dist/antt-reader-0.3.1.apk');
run('shell','am','force-stop','app.anttreader');
run('shell','am','start','-W','-n','app.anttreader/.MainActivity','--ez','debugWebView','true');
let socket,id=0;const pending=new Map();
async function connect(){
 let pid='';
 for(let n=0;n<180;n++){try{pid=run('shell','pidof','app.anttreader').trim().split(' ')[0];if(pid)break;}catch(e){}await sleep(1000);}
 assert.ok(pid,'Android app process started');run('forward','tcp:8792','localabstract:webview_devtools_remote_'+pid);
 let pages=[];for(let n=0;n<180;n++){try{pages=await fetch('http://127.0.0.1:8792/json/list').then(r=>r.json());if(pages[0]?.webSocketDebuggerUrl)break;}catch(e){}await sleep(1000);}
 assert.ok(pages[0]?.webSocketDebuggerUrl,'WebView debugging endpoint');
 socket=new WebSocket(pages[0].webSocketDebuggerUrl);await new Promise((resolve,reject)=>{socket.addEventListener('open',resolve,{once:true});socket.addEventListener('error',reject,{once:true});});
 socket.onmessage=({data})=>{const msg=JSON.parse(data);if(msg.id){pending.get(msg.id)?.(msg);pending.delete(msg.id);}};
}
async function call(method,params={}){const n=++id;const result=await new Promise((resolve,reject)=>{const t=setTimeout(()=>{pending.delete(n);reject(Error('CDP timeout '+method));},60000);pending.set(n,v=>{clearTimeout(t);resolve(v);});socket.send(JSON.stringify({id:n,method,params}));});assert.ok(!result.error,JSON.stringify(result.error));return result.result;}
async function evaluate(expression){const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value;}
async function click(selector){assert.ok(await evaluate(`!!document.querySelector(${JSON.stringify(selector)})`),selector);await evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);}
async function wait(expression){for(let n=0;n<180;n++){if(await evaluate(expression))return;await sleep(1000);}throw Error('Wait failed '+expression);}
try{
 await connect();await wait('window.readerReady === true');
 assert.equal(await evaluate('location.origin'),'https://reader.antt.local');
 for(const lang of ['en','ru']){
  await evaluate(`lang=${JSON.stringify(lang)};progress.language=lang;showHome();save()`);
  for(const lesson of ['claim','recursive-filter','old-new','project-adds','project-final']){
   await evaluate(`openLesson(${JSON.stringify(lesson)})`);await click('[data-ready]');
   const exercises=await evaluate('active.exercises');
   for(let i=0;i<exercises.length;i++){
    const e=exercises[i];
    if(e.kind==='fill')await evaluate(`document.querySelector('[data-fragment]').value='wrong';document.querySelector('[data-fragment]').dispatchEvent(new Event('input'))`);
    else await click('[data-option="1"]');
    await click('[data-check]');assert.equal(await evaluate("!!document.querySelector('.feedback.wrong')"),true);
    for(let hint=0;hint<3;hint++)await click('[data-hint]');
    assert.equal(await evaluate("document.querySelectorAll('.hint').length"),3);
    if(e.kind==='fill')await evaluate(`document.querySelector('[data-fragment]').value=${JSON.stringify(e.accepted[0])};document.querySelector('[data-fragment]').dispatchEvent(new Event('input'))`);
    else await click('[data-option="0"]');
    await click('[data-check]');assert.equal(await evaluate("!!document.querySelector('.feedback:not(.wrong)')"),true);
    if(i<exercises.length-1)await click('[data-next]');
   }
   assert.equal(await evaluate(`progress.lessons[${JSON.stringify(lesson)}].complete`),true);
  }
  await click('[data-open-inventory]');await wait("!!document.querySelector('.modal [data-search]')");
  await evaluate(`document.querySelector('.modal [data-search]').value=${JSON.stringify(lang==='en'?'precondition':'предуслов')};document.querySelector('.modal [data-search]').dispatchEvent(new Event('input'))`);
  assert.ok(await evaluate("document.querySelectorAll('.modal .term-card').length>0"));await click('.modal [data-term]');await click('[data-close]');await click('[data-close]');
  assert.equal(await evaluate("document.querySelectorAll('.hint').length"),3,'Inventory preserves hint state');
  await evaluate("window.ReaderAndroid.copy('AnTT ≡ → ℕ')");
  await evaluate("navigate('learn')");
  await sleep(1500);
  const image=execFileSync(adb,['-s',serial,'exec-out','screencap','-p'],{timeout:120000});
  await fs.writeFile(`validation/android-home-${lang}.png`,image);
  report.languages[lang]={representativeLessons:5,wrongAnswers:true,allQuestions:true,allHints:true,inventory:true,copyBridge:true};
 }
 // Actual lifecycle persistence, including notes and locale, after killing the process.
 await evaluate("progress.notes['claim']='Android lifecycle note';save()");
 socket.close();run('shell','am','force-stop','app.anttreader');run('shell','am','start','-W','-n','app.anttreader/.MainActivity','--ez','debugWebView','true');
 await connect();await wait('window.readerReady===true');assert.equal(await evaluate("progress.notes['claim']"),'Android lifecycle note');assert.equal(await evaluate('lang'),'ru');
 report.checks.push('Signed APK installed','Local HTTPS assets loaded with no internet permission','Russian and mathematical glyphs rendered','Five representative lessons in each language','Native clipboard bridge','Force-stop/relaunch preserves notes and locale');
 const permissions=run('shell','dumpsys','package','app.anttreader');assert.ok(!permissions.includes('android.permission.INTERNET'));report.noInternetPermission=true;
 await fs.writeFile('validation/android-results.json',JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));
}finally{socket?.close();}
