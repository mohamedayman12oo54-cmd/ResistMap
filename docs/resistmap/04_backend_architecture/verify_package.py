"""Verify the documentary handoff; no network, install, or model loading."""
from pathlib import Path
import csv, hashlib, json
p=Path(__file__).resolve().parent
with (p/'SHA256_MANIFEST.csv').open(encoding='utf-8',newline='') as f:
    m=list(csv.DictReader(f))
assert len({r['relative_path'] for r in m})==len(m)
actual={x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file() and x.name!='SHA256_MANIFEST.csv'}
assert actual=={r['relative_path'] for r in m}, 'File set mismatch'
for r in m:
    b=(p/r['relative_path']).read_bytes()
    assert len(b)==int(r['size_bytes']) and hashlib.sha256(b).hexdigest()==r['sha256'],r['relative_path']
with (p/'BE-03_Physical_Schema_Dictionary.csv').open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==220 and len({r['table'] for r in rows})==27
j=json.loads((p/'BE-06_OpenAPI_Baseline.json').read_text(encoding='utf-8'))
assert j['info']['version']=='0.5.0' and len(j['paths'])==34
assert sum(len(v) for v in j['paths'].values())==42 and len(j['components']['schemas'])==56
with (p/'BE-05_Operational_Acceptance_Matrix.csv').open(encoding='utf-8-sig',newline='') as f:
    ops=list(csv.DictReader(f))
assert len(ops)==29 and all(r['execution_status']=='NOT_EXECUTED' for r in ops)
print(f'PASS: {len(m)} payload hashes, 27 table specs, 220 columns, 42 operations / 34 paths, 56 schemas, 29 planned OPS scenarios. No runtime tests performed.')
