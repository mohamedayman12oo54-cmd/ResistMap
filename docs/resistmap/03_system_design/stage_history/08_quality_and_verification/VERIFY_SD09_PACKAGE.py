#!/usr/bin/env python3
from pathlib import Path
import csv, hashlib, sys, zipfile
base=Path(__file__).resolve().parent.parent
man=base/'08_quality_and_verification'/'SHA256_MANIFEST.csv'
fail=[]
rows=list(csv.DictReader(man.open(encoding='utf-8-sig')))
listed=set()
for row in rows:
 f=base/row['Relative_Path'];listed.add(row['Relative_Path'])
 if not f.is_file():fail.append('missing '+row['Relative_Path']);continue
 b=f.read_bytes()
 if len(b)!=int(row['Bytes']) or hashlib.sha256(b).hexdigest()!=row['SHA256']:
  fail.append('integrity mismatch '+row['Relative_Path'])
for p in base.rglob('*'):
 if p.is_file():
  rel=p.relative_to(base).as_posix()
  if rel not in listed and rel not in ['08_quality_and_verification/SHA256_MANIFEST.csv','08_quality_and_verification/PACKAGE_QA.json']:
   fail.append('untracked '+rel)
for q in list((base/'06_original_stage_archives').glob('*.zip'))+list((base/'07_upstream_source_archives').glob('*.zip')):
 with zipfile.ZipFile(q) as z:
  if z.testzip() is not None: fail.append('zip corruption '+q.name)
with (base/'03_controlled_registers'/'BA_REQUIREMENTS_66_SOURCE_STATUS_UNCHANGED.csv').open(encoding='utf-8-sig',newline='') as f:r=list(csv.DictReader(f))
with (base/'03_controlled_registers'/'BA_AUTHORITY_GATES_12_UNCHANGED.csv').open(encoding='utf-8-sig',newline='') as f:g=list(csv.DictReader(f))
if len(r)!=66 or len(set(x['Requirement_ID'] for x in r))!=66 or any(x['Implementation_Authorization']!='NO' for x in r):fail.append('requirement count/authorization')
if len(g)!=12 or len(set(x['Gate_ID'] for x in g))!=12 or any(x['Implementation_Authorization']!='NO' for x in g):fail.append('gate count/authorization')
print('Checked',len(rows),'manifest entries and',len(list((base/'06_original_stage_archives').glob('*.zip')))+len(list((base/'07_upstream_source_archives').glob('*.zip'))),'archives')
if fail:
 for x in fail:print('FAIL',x)
 sys.exit(1)
print('PASS: file hashes, source archives, controlled source authority statuses')
