"""Validate the English repository snapshot using Python 3."""
import csv, hashlib, json
from pathlib import Path
root = Path(__file__).resolve().parent
def read(name):
    with (root/name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))
for line in (root/"SHA256SUMS").read_text().splitlines():
    digest, filename = line.split("  ", 1)
    if hashlib.sha256((root/filename).read_bytes()).hexdigest() != digest:
        raise ValueError(filename)
release = json.loads((root/"release.json").read_text())
rows = read("techdep-en.csv")
keys = {r["record_id"] for r in rows}
if not len(rows) == len(keys) == release["records"]:
    raise ValueError("relationship IDs")
if len(read("eu.csv")) != release["euRecords"]:
    raise ValueError("EU rows")
pairs = read("research.csv")
if len(pairs) != release["articleRecordPairs"] or any(row["record_id"] not in keys for row in pairs):
    raise ValueError("article links")
print("TechDep", release["version"], len(keys), "unique records,", len(pairs), "article links. Checks passed.")
