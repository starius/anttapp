#!/usr/bin/env python3
"""Check complete companions against an external AnTT source checkout."""
import argparse,json,os,pathlib,subprocess,tempfile,shutil
root=pathlib.Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--antt-source',default=os.environ.get('ANTT_SOURCE'),help='AnTT directory containing lib/ and lib/native/ in an upstream Rattle checkout')
p.add_argument('--antt',default=os.environ.get('ANTT'),help='built AnTT executable; defaults to ANTT_SOURCE/target/release/antt')
a=p.parse_args()
if not a.antt_source:p.error('set ANTT_SOURCE or pass --antt-source /path/to/rattle/antt')
source=pathlib.Path(a.antt_source).expanduser().resolve()
checker=pathlib.Path(a.antt).expanduser().resolve() if a.antt else source/'target/release/antt'
if not (source/'lib/native').is_dir():p.error('AnTT source directory must contain lib/native')
if not checker.is_file():p.error('built checker not found; pass --antt or build AnTT in its upstream checkout first')
(root/'validation').mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(prefix='antt-reader-examples-') as name:
 d=pathlib.Path(name);shutil.copytree(root/'examples/src',d/'src')
 (d/'antt-project.json').write_text(json.dumps({'name':'reader','mounts':{'std':str(source/'lib'),'native':str(source/'lib/native')},'native-extensions':['nat']}))
 def run():return subprocess.run([str(checker),'check','--no-cache',str(d/'src')],capture_output=True,text=True)
 result=run();print(result.stdout,result.stderr);assert result.returncode==0,'companion examples refused'
 with (d/'src/Lib.antt').open('a') as f:f.write('\nwrong : ◌≡◌ {A = ℕ} 7 8\nwrong = refl\n')
 wrong=run();assert wrong.returncode!=0,'wrong equality was accepted'
 assert 'wrong' in wrong.stdout+wrong.stderr
 out={'checker':str(checker),'anttSource':str(source),'positiveExit':result.returncode,'negativeExit':wrong.returncode,'positive':result.stdout+result.stderr,'negative':wrong.stdout+wrong.stderr}
 (root/'validation/antt-results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print('Complete examples accepted. Deliberately wrong equality refused.')
