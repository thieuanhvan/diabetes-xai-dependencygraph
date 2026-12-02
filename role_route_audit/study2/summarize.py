"""Merge coder A/B with adjudication into final codes; print gate counts."""
import json,glob,csv
from collections import Counter
def load(c):
    d={}
    for f in sorted(glob.glob(f'coding/coder{c}_batch*.json')):
        for r in json.load(open(f,encoding='utf-8')): d[r['id']]=r
    return d
A,B=load('A'),load('B')
adj=json.load(open('coding/adjudication.json',encoding='utf-8'))
man={r['id']:r for r in json.load(open('manifest.json',encoding='utf-8'))}
VARS=['eligible','intended_use','features_printed','outcome_targeting','restricts_features','reports_actionability_metric']
final={}
for i,m in man.items():
    if i not in A:
        final[i]={'id':i,'doi':m['doi'],'status':'no_fulltext'}; continue
    f={'id':i,'doi':m['doi'],'status':'coded'}
    for v in VARS:
        f[v]=A[i].get(v) if A[i].get(v)==B[i].get(v) else 'DISPUTED'
    final[i]=f
for a in adj:
    v=a['variable']
    if v.startswith('check_'): continue
    final[a['id']][v]=a['final']
# gate: OT only meaningful for eligible advice/unclear printed
for f in final.values():
    if f['status']!='coded': continue
    if f['eligible']!='yes':
        for v in VARS[1:]: f[v]=None
    elif f['intended_use'] not in ('advice','unclear') or f['features_printed']!='yes':
        f['outcome_targeting']=None
left=[(f['id'],v) for f in final.values() for v in VARS if f.get(v)=='DISPUTED']
print('unresolved',left)
c=Counter(f['status'] for f in final.values()); print(c)
el=[f for f in final.values() if f.get('eligible')=='yes']; print('eligible',len(el))
print('intended_use',Counter(f['intended_use'] for f in el))
adv=[f for f in el if f['intended_use'] in ('advice','unclear') and f['features_printed']=='yes']
print('advice/unclear printed',len(adv),Counter((f['intended_use'],f['outcome_targeting']) for f in adv))
print('restricts (advice/unclear printed)',Counter(f['restricts_features'] for f in adv))
print('metric (eligible)',Counter(f['reports_actionability_metric'] for f in el))
print('OT yes ids',[f['id'] for f in adv if f['outcome_targeting']=='yes'])
with open('coding/final_codes.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.DictWriter(fh,['id','doi','status']+VARS); w.writeheader()
    for i in sorted(final): w.writerow(final[i])
