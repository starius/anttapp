#!/usr/bin/env python3
"""Create a self-contained source archive, excluding outputs and private material."""
from pathlib import Path
import zipfile,hashlib
root=Path(__file__).resolve().parents[1]
out=root/'dist/antt-reader-0.3.1-source.zip'
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(root.rglob('*')):
  rel=p.relative_to(root)
  if not p.is_file() or any(x in {'dist','validation','node_modules','__pycache__','.git','.direnv','keys','signing','.secrets'} for x in rel.parts):continue
  if rel.parts[0].startswith('result') or p.name=='signing.properties' or p.name=='.env' or p.name.startswith('.env.') or p.suffix.lower() in {'.jks','.keystore','.p12','.pfx','.pk8','.pem','.key'}:continue
  z.write(p,Path('antt-reader')/rel)
 for name in ['browser-results.json','wording-results.json','upgrade-results.json','modal-results.json','antt-results.json','apk-results.json','nix-results.json','android-results.json','android-status.json','final-ui-results.json']:
  p=root/'validation'/name
  if p.exists():z.write(p,Path('antt-reader/validation')/name)
items=[root/'dist/antt-reader-0.3.1.apk',out]
(root/'dist/SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in items))
print(out)
