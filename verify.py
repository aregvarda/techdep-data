"""Run with Python 3.8+ and a v28 English TechDep CSV. No network calls."""
import csv,sys,json
from collections import Counter
from pathlib import Path
from decimal import Decimal
folder=Path(__file__).resolve().parent
def read(p):
 with open(p,encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
rows=read(sys.argv[1] if len(sys.argv)>1 else folder/'techdep-en.csv')
byid={r['record_id']:r for r in rows}
assert len(rows)==len(byid)==2393
assert all(r['source'].startswith(('http://','https://')) and r['status'] for r in rows)
eu=set("AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE EU".split())
def side(s):
 c=set(s.split('|'))-{''}
 return 2 if not c or (c&eu and c-eu)else int(bool(c&eu))
def scope(r):
 p=side(r['provider_countries']),side(r['recipient_countries'])
 return {(0,0):'outside',(0,1):'inward',(1,0):'outward',(1,1):'internal'}.get(p,'mixed')
print('Distinct profiles',len({r[x]for r in rows for x in ('provider_id','recipient_id')}))
print('Distinct main URLs',len(set(r['source']for r in rows)))
for key in ('status','audit','category','status_review'):print(key,Counter(r[key]or 'blank'for r in rows))
print('Access with a check date',Counter(r['access']for r in rows if r['checked']))
print('EU network',Counter(map(scope,rows)))
print('Check dated',sum(bool(r['checked'])for r in rows))
print('Unreviewed',sum(not r['checked']for r in rows))
print('Active without a check date',sum(not r['checked'] and r['status']=='active'for r in rows))
for key in ('start_year','end_year'):print(key,sum(bool(r[key])for r in rows))
print('Time coverage',sum(bool(r['observation']or r['start_year']or r['end_year'])for r in rows))
print('Article links',Counter(r['research_url']for r in rows if r['research_url']))
w=[r for r in rows if r['warrant_max_shares']]
assert len(w)==2 and all(r['provider_id']=='stm' and r['recipient_id']=='aws' for r in w)
assert sum(int(r['warrant_max_shares'])for r in w)==38400000
assert byid['TD-2165']['status']=='planned'
assert len(set(r['research_url']for r in rows if r['research_url']))==5
assert all(r['checked'] and r['status']for r in rows if int(r['record_id'][3:])>2160)
p=folder/'observations.csv'
if p.exists():
 m=read(p)
 assert all(byid[r['record_id']]['research_url']==r['research_url'] for r in m)
 vals={r['measure']:Decimal(r['value']) for r in m if r['unit']!='version'}
 print('Childress MW gap',vals['connection_agreement']-vals['available_capacity'])
 print('Frontier/typical gap change (%)',round(100*(vals['usage_nov']/vals['usage_may']-1),2))
 print('Earliest documented connector release in this sample',byid['TD-2166']['observation'])
 print('Difference in target years',vals['target_production_year']-vals['target_pilot_year'])

