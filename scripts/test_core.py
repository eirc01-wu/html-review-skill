#!/usr/bin/env python3
import json, os, pathlib, subprocess, sys, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
def run(cmd):
    p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
    if p.returncode: raise RuntimeError(f'{cmd}\n{p.stdout}\n{p.stderr}')
    return p
# JavaScript syntax check
node=subprocess.run(['node','--check','editor.html'],cwd=ROOT,text=True,capture_output=True)
# node --check does not accept HTML, extract scripts
html=(ROOT/'editor.html').read_text(encoding='utf8')
with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf8') as f:
    import re
    f.write('\n'.join(re.findall(r'<script(?:[^>]*)>(.*?)</script>',html,re.S))); js=f.name
try: run(['node','--check',js])
finally: pathlib.Path(js).unlink(missing_ok=True)
# inspector end-to-end
sample=ROOT/'examples/saas-dashboard-v1.html'; run([sys.executable,'scripts/inspect-prototype.py',str(sample)])
# leakage scan
bad=['dee'+'pexi','deep'+'works','广东'+'交通','/'+ 'users' +'/','ei'+'rc','滴'+'普','无卡'+'通行','.'+'deep'+'works']
for p in ROOT.rglob('*'):
    if not p.is_file() or '.git' in p.parts: continue
    try: text=p.read_text(encoding='utf8')
    except UnicodeDecodeError: continue
    low=text.lower().replace('github.com/'+'ei'+'rc01-wu/html-review-skill','')
    hits=[x for x in bad if x.lower() in low]
    if hits: raise RuntimeError(f'sensitive leakage in {p}: {hits}')
print('PASS: editor.html JavaScript syntax')
print('PASS: inspect-prototype.py end-to-end')
print('PASS: strict sensitive-word scan (0 leaks)')
print('ALL CORE TESTS PASSED')
