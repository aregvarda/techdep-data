"""Reproduce the v44 tables and selected research calculations. Python 3.8+, offline."""
import csv, hashlib, json
from pathlib import Path
from decimal import Decimal
from collections import Counter

root=Path(__file__).resolve().parent
def check(ok, message):
    if not ok: raise ValueError(message)
def read(file):
    with (root/file).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))
for line in (root/"SHA256SUMS").read_text().splitlines():
    digest,name=line.split("  ",1)
    check(hashlib.sha256((root/name).read_bytes()).hexdigest()==digest, "Checksum mismatch in "+name)
rows=read("techdep-en.csv")
records={r["record_id"]:r for r in rows}
check(len(rows)==len(records)==5372,"Record IDs")
check(all(r["source"].startswith(("https://","http://")) and r["status"] for r in rows),"Missing URL or status")
entities={r[k] for r in rows for k in ("provider_id","recipient_id")}
mapping=read("profiles.csv")
pages={x['entity_id']:x['profile_id'] for x in mapping}
check(entities==pages.keys() and len(entities)==len(mapping)==1131,"Entity mapping")
check(len(set(pages.values()))==1098 and all(pages[v]==v for v in pages.values()), "Profile grouping")
check(len(set(x['profile_url'] for x in mapping))==1098,"Profile URLs")
eu=set("AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE EU".split())
def side(s):
    c=set(s.split('|'))-{''}
    return 2 if not c or (c&eu and c-eu) else int(bool(c&eu))
def scope(r):
    pair=side(r['provider_countries']),side(r['recipient_countries'])
    return {(0,0):'outside',(0,1):'inward',(1,0):'outward',(1,1):'internal'}.get(pair,'mixed')
eu_rows=[dict(r,eu_scope=scope(r)) for r in rows if scope(r)!='outside']
check(read('eu.csv')==eu_rows, "EU selection")
check(read('review-queue.csv')==[r for r in rows if not r['checked']], "Review queue")
dated=[r for r in rows if r['checked']]
totals={
    "records":len(records), "entities":len(entities), "public_profiles":len(set(pages.values())),
    "main_urls":len({r["source"]for r in rows}), "dated_checks":len(dated),
    "undated_checks":len(rows)-len(dated),
    "dated_access":dict(Counter(r['access'] for r in dated)),
    "time_coverage":sum(bool(r['observation'] or r['start_year'] or r['end_year'])for r in rows),
    "start_years":sum(bool(r['start_year'])for r in rows),
    "end_years":sum(bool(r['end_year'])for r in rows),
    "active_undated":sum(not r['checked'] and r['status']=='active'for r in rows),
    "eu_scope":dict(Counter(map(scope,rows))),
    **{k:dict(Counter(r[k] for r in rows)) for k in ('status','audit','category')}
}
check(totals==json.loads((root/'counts.json').read_text()), "Coverage mismatch")
print(json.dumps(totals,indent=2,sort_keys=True))
pairs=set()
for r in read('research.csv'):
    check(records[r['record_id']]['source']==r['source'], r['record_id'])
    pairs.add((r['record_id'],r['research_url']))
check(len(pairs)==55 and len({u for _,u in pairs})==10, "Brief crosswalk")
check(all(not r['research_url'] or (r['record_id'],r['research_url']) in pairs for r in rows),"Embedded URLs")
w=[r for r in rows if r['warrant_max_shares']]
check(len(w)==2 and all(r['provider_id']=='stm' and r['recipient_id']=='aws' for r in w),"Warrant issuers")
shares=sum(int(r['warrant_max_shares'])for r in w)
check(shares==38400000 and records['TD-2165']['status']=='planned',"Warrants")
m=read("observations.csv")
check(all((r['record_id'],r['research_url']) in pairs for r in m),"Observations")
v={r['measure']:Decimal(r['value']) for r in m if r['unit']!='version'}
print('Research briefs',len({u for _,u in pairs}), 'record links',len(pairs))
print('Maximum shares under warrants',shares)
print('Childress MW gap',v['connection_agreement']-v['available_capacity'])
print('Frontier/typical gap change (%)',round(100*(v['usage_nov']/v['usage_may']-1),2))
print('Connector release in TD-2166',records['TD-2166']['observation'])
print('Difference in target years',v['target_production_year']-v['target_pilot_year'])
print("TechDep v44 verified.")
