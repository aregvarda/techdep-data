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
profiles = read("profiles.csv")
people = {x["entity_id"]:x["profile_id"] for x in profiles}
if len(people) != len(profiles) or len(people) != release["entities"] or len(set(people.values())) != release["profiles"]:
    raise ValueError("profile counts")
if not all(x["provider_id"] in people and x["recipient_id"] in people for x in rows):
    raise ValueError("endpoint")
for name in ["origins.csv","evidence.csv"]:
    table = read(name)
    if {r["record_id"] for r in table} != keys or len(table) != len(rows):
        raise ValueError(name)
evidence = read("evidence.csv")
checks = read("comparisons.csv")
if {r["record_id"] for r in checks} != {r["record_id"] for r in evidence if r["comparison_date"]} or len(checks) != release["comparisons"]:
    raise ValueError("comparison IDs")
if len({r["source"] for r in rows}) != release["sourceURLs"]:
    raise ValueError("source count")
if sum(r["first_observed_release"] == str(release["version"]) for r in evidence) != release["added"]:
    raise ValueError("new records")
print("TechDep", release["version"], len(keys), "unique records,",len(people),"entities,",len(pairs),"article links. Checks passed.")
