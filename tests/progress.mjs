// Pure progress migration checks against the application's actual JavaScript.
import vm from 'node:vm';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const data=JSON.parse(await fs.readFile(new URL('../web/course.json',import.meta.url),'utf8'));
const source=await fs.readFile(new URL('../web/app.js',import.meta.url),'utf8');
const context=vm.createContext({window:{},navigator:{language:'ru-RU'},document:{addEventListener(){}},localStorage:{setItem(){}},innerWidth:1100,console});
vm.runInContext(source.slice(0,source.lastIndexOf('(async()=>')),context);
context.course=data;
vm.runInContext('data=course;lessons=data.chapters.flatMap(c=>c.lessons.map(l=>({...l,optional:!!c.optional})));lang="ru"',context);
const evaluate=code=>JSON.parse(vm.runInContext('JSON.stringify('+code+')',context));
function load(value){context.saved=value;return evaluate('progress=validate(saved)');}
const notebook={format:'antt-reader',version:1,courseRevision:2,language:'ru',notes:{now:'Моя заметка'},seen:['now','context'],size:'large',last:null,lessons:{now:{complete:true,attempts:5,hints:2,due:456,reviews:2,read:true}}};
const migrated=load(notebook);
assert.equal(migrated.lessons.now.complete,true,'retain a completed lesson even when questions were added');
assert.equal(migrated.lessons.now.exercises.read.complete,true);
assert.equal(migrated.lessons.now.exercises.fill.complete,false,'retain honest per-question history');
assert.equal(migrated.notes.now,notebook.notes.now);assert.equal(migrated.lessons.now.attempts,5);assert.equal(migrated.lessons.now.due,456);
assert.equal(load(migrated).lessons.now.complete,true,'completion survives repeated validation');
// Reviewing one of several new questions cannot revoke a grandfathered completion.
vm.runInContext('active=lessons.find(l=>l.id==="now");exerciseIndex=1;selected=0;typedAnswer="";feedback=null;renderLesson=()=>{};check()',context);
assert.equal(evaluate('progress.lessons.now.complete'),true);
assert.equal(evaluate('progress.lessons.now.exercises.fill.complete'),false);
// New learners still need all questions in the lesson.
vm.runInContext('progress=blank();record("now");exerciseIndex=0;selected=0;check()',context);
assert.equal(evaluate('progress.lessons.now.complete'),false);
// A real v2 notebook records each answered exercise separately.
const v2=structuredClone(notebook);v2.lessons.now=migrated.lessons.now;v2.lessons.now.complete=false;
v2.lessons.now.exercises['choose-code']={...migrated.lessons.now.exercises['choose-code'],attempts:2,hints:1,sessionHints:1,sessionWrong:true,selected:1,checked:false};v2.last={id:'now',stage:'solve',exerciseId:'choose-code'};
const partial=load(v2);assert.equal(partial.lessons.now.complete,false);assert.equal(partial.lessons.now.exercises['choose-code'].selected,1);assert.equal(partial.lessons.now.exercises['choose-code'].sessionHints,1);assert.deepEqual(partial.last,v2.last);
console.log('Completion, per-question history and legacy progress checks passed.');
// Recover the learning position that v2 forgot when returning to the path.
const noBookmark=structuredClone(v2);noBookmark.last=null;
assert.deepEqual(load(noBookmark).last,{id:'now',stage:'solve',exerciseId:'choose-code'});
const earlierGap=structuredClone(noBookmark);earlierGap.lessons.ensures={complete:false,attempts:1,hints:0,read:true,exercises:{read:{complete:true,attempts:1}}};
assert.equal(load(earlierGap).last.id,'now','earlier added questions must not send Continue to the beginning');
const completedLast=structuredClone(noBookmark);completedLast.lessons.now.complete=true;
assert.deepEqual(load(completedLast).last,{id:'old-new',stage:'read',exerciseId:'read'});
const explicit=structuredClone(earlierGap);explicit.last={id:'ensures',stage:'solve',exerciseId:'fill'};
assert.deepEqual(load(explicit).last,explicit.last,'an explicit saved position wins over the fallback');
const fresh=structuredClone(notebook);fresh.lessons={};assert.equal(load(fresh).last,null);
const finished=structuredClone(completedLast);finished.courseRevision=3;assert.equal(load(finished).last,null,'intentional course completion must stay on the path');
console.log('Legacy bookmark inference and explicit resume priority checks passed.');
