#!/usr/bin/env python3
import hashlib,json,os,pathlib,subprocess,zipfile
root=pathlib.Path(__file__).resolve().parents[1]
apk=root/'dist/antt-reader-0.3.1.apk'
sdk=pathlib.Path(os.environ.get('ANDROID_HOME','/nix/store/jdknvrwakq4hj1q8791jgwhgfx9pifws-androidsdk/libexec/android-sdk'))
aapt=pathlib.Path(os.environ.get('AAPT2','/nix/store/4yg6d481b24gp8cwjk68nplbrjpd3wh9-aapt2-8.13.2-14304508/bin/aapt2'))
manifest=subprocess.check_output([aapt,'dump','badging',apk],text=True)
assert "package: name='app.anttreader'" in manifest
assert "versionCode='4'" in manifest and "versionName='0.3.1'" in manifest
assert "minSdkVersion:'26'" in manifest
assert 'android.permission.INTERNET' not in manifest
assert 'native-code:' not in manifest, 'APK should be independent of ABI'
with zipfile.ZipFile(apk) as z:
 assert 'classes.dex' in z.namelist()
 data=json.loads(z.read('assets/web/course.json'))
 assert data['locales']==['en','ru']
 for path in (root/'web').rglob('*'):
  if path.is_file():
   name='assets/web/'+str(path.relative_to(root/'web'))
   assert z.read(name)==path.read_bytes(),f'APK has stale asset {name}'
def signer(path):
 jdk=pathlib.Path(os.environ.get('JAVA_HOME','/nix/store/swv6469r8n70zcpghv41z3w9ibg58xjw-openjdk-17.0.21.1+2'))
 output=subprocess.check_output([sdk/'build-tools/35.0.0/apksigner','verify','--print-certs',path],text=True,env=dict(os.environ,JAVA_HOME=str(jdk),PATH=str(jdk/'bin')+os.pathsep+os.environ['PATH']))
 return next(line.split(': ',1)[1] for line in output.splitlines() if 'certificate SHA-256 digest:' in line)
certificate=signer(apk)
previous=pathlib.Path(os.environ.get('PREVIOUS_APK',str(root/'dist/antt-reader-0.3.0.apk')))
if previous.exists():assert signer(previous)==certificate,'update must preserve signing identity'
report=dict(version='0.3.1',versionCode=4,signerSha256=certificate,updateSignatureMatches=previous.exists(),exercises=sum(len(l['exercises']) for c in data['chapters'] for l in c['lessons']),bytes=apk.stat().st_size,sha256=hashlib.sha256(apk.read_bytes()).hexdigest(),applicationId='app.anttreader',minimumAndroid=26,languages=data['locales'],coreLessons=sum(len(c['lessons']) for c in data['chapters'] if not c.get('optional')),optionalLessons=sum(len(c['lessons']) for c in data['chapters'] if c.get('optional')),inventory=len(data['inventory']),noInternetPermission=True,assetsMatchSource=True,manifest=manifest)
(root/'validation').mkdir(exist_ok=True)
(root/'validation/apk-results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
(root/'dist/SHA256SUMS').write_text(report['sha256']+'  '+apk.name+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='manifest'},indent=2))
