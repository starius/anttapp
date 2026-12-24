#!/usr/bin/env python3
"""Build and sign an offline universal APK with the Android SDK and JDK, no Maven."""
import argparse, os, pathlib, shutil, subprocess, tempfile, zipfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--sdk', default=os.environ.get('ANDROID_HOME', '/nix/store/jdknvrwakq4hj1q8791jgwhgfx9pifws-androidsdk/libexec/android-sdk'))
parser.add_argument('--jdk', default=os.environ.get('JAVA_HOME', '/nix/store/swv6469r8n70zcpghv41z3w9ibg58xjw-openjdk-17.0.21.1+2'))
parser.add_argument('--signing', default=os.environ.get('ANTT_SIGNING_PROPERTIES', str(pathlib.Path.home()/'leanapp-signing/signing.properties')))
parser.add_argument('--keystore', default=None)
parser.add_argument('--unsigned', action='store_true')
parser.add_argument('--aapt2', default=os.environ.get('AAPT2'))
a = parser.parse_args()
sdk, jdk = pathlib.Path(a.sdk), pathlib.Path(a.jdk)
tools = sdk / 'build-tools/35.0.0'
aapt = pathlib.Path('/nix/store/4yg6d481b24gp8cwjk68nplbrjpd3wh9-aapt2-8.13.2-14304508/bin/aapt2')
if a.aapt2: aapt = pathlib.Path(a.aapt2)
elif not aapt.exists(): aapt = tools / 'aapt2'
platform = sdk / 'platforms/android-36/android.jar'
env = dict(os.environ, JAVA_HOME=str(jdk), PATH=f'{jdk}/bin:' + os.environ['PATH'])
def run(*args): subprocess.run([str(x) for x in args], check=True, env=env)
(ROOT/'dist').mkdir(exist_ok=True)
run('python3', ROOT/'content/build.py')
with tempfile.TemporaryDirectory(prefix='antt-reader-apk-') as temporary:
 b = pathlib.Path(temporary)
 for d in ['classes','dex','assets/web']: (b/d).mkdir(parents=True)
 shutil.copytree(ROOT/'web', b/'assets/web', dirs_exist_ok=True)
 run(aapt, 'compile', '--dir', ROOT/'android/res', '-o', b/'resources.zip')
 run(aapt, 'link', '-o', b/'base.apk', '--manifest', ROOT/'android/AndroidManifest.xml', '-I', platform, '--min-sdk-version', '26', '--target-sdk-version', '35', '-A', b/'assets', b/'resources.zip')
 run(jdk/'bin/javac', '-encoding','UTF-8','-source','8','-target','8','-bootclasspath',str(platform)+os.pathsep+str(tools/'core-lambda-stubs.jar'),'-d',b/'classes',*sorted((ROOT/'android/src').rglob('*.java')))
 run(tools/'d8', '--lib',platform,'--min-api','26','--output',b/'dex',*sorted((b/'classes').rglob('*.class')))
 with zipfile.ZipFile(b/'base.apk','a',compression=zipfile.ZIP_DEFLATED) as apk:
  apk.write(b/'dex/classes.dex','classes.dex')
 # Normalize ZIP metadata so timestamps and source paths do not change the build.
 with zipfile.ZipFile(b/'base.apk') as source, zipfile.ZipFile(b/'normalized.apk','w') as target:
  for name in sorted(source.namelist()):
   old=source.getinfo(name)
   info=zipfile.ZipInfo(name,date_time=(2000,1,1,0,0,0))
   info.compress_type=old.compress_type
   info.create_system=3
   info.external_attr=0o100644 << 16
   target.writestr(info,source.read(name),compresslevel=9)
 run(tools/'zipalign','-f','4',b/'normalized.apk',b/'aligned.apk')
 if a.unsigned:
  out=ROOT/'dist/antt-reader-0.3.1-unsigned.apk'
  shutil.copyfile(b/'aligned.apk',out)
  print(out)
  raise SystemExit(0)
 # Credentials stay in memory and private temporary files. Never print them or store them in the repo.
 props = {}
 for line in pathlib.Path(a.signing).read_text().splitlines():
  if '=' in line and not line.lstrip().startswith('#'):
   k,v=line.split('=',1); props[k.strip()]=v.strip()
 for kind in ['storePassword','keyPassword']:
  p=b/kind; p.write_text(props[kind]); p.chmod(0o600)
 keystore = pathlib.Path(a.keystore) if a.keystore else pathlib.Path(a.signing).parent / pathlib.Path(props['storeFile']).name
 out=ROOT/'dist/antt-reader-0.3.1.apk'
 run(tools/'apksigner','sign','--ks',keystore,'--ks-key-alias',props['keyAlias'],'--ks-pass','file:'+str(b/'storePassword'),'--key-pass','file:'+str(b/'keyPassword'),'--v1-signing-enabled','false','--v4-signing-enabled','false','--out',out,b/'aligned.apk')
 run(tools/'apksigner','verify','--verbose','--print-certs',out)
 run(tools/'zipalign','-c','4',out)
 print(out)
