from pathlib import Path
import csv, hashlib, zipfile
root = Path(__file__).resolve().parent
manifest = root / "SHA256_MANIFEST.csv"
with manifest.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
expected = {r["relative_path"] for r in rows}
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p != manifest}
if len(expected) != len(rows) or expected != actual:
    raise SystemExit(f"Manifest coverage mismatch: missing={expected-actual}, extra={actual-expected}")
for r in rows:
    p = root / r["relative_path"]
    if p.stat().st_size != int(r["size_bytes"]) or hashlib.sha256(p.read_bytes()).hexdigest() != r["sha256"]:
        raise SystemExit(f"Hash/size mismatch: {p}")
    if p.suffix == ".zip":
        with zipfile.ZipFile(p) as z:
            if z.testzip() is not None:
                raise SystemExit(f"Nested ZIP CRC failure: {p}")
print(f"PASS: {len(rows)} payload hashes, exact file coverage, nested ZIP CRC. Documentation only; no runtime acceptance.")
