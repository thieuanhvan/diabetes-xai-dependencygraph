import json,glob
from collections import Counter
def load(c):
    d={}
    for f in sorted(glob.glob(f'coding/coder{c}_batch*.json')):
        for r in json.load(open(f,encoding='utf-8')): d[r['id']]=r
    return d
A,B=load('A'),load('B')
def gate(r):
    if r.get('eligible')!='yes': return None
    return r
def ot(r):
    if r.get('eligible')!='yes' or r.get('intended_use') not in ('advice','unclear') or r.get('features_printed')!='yes': return 'NA'
    return r.get('outcome_targeting') or 'NA'
def kappa(pairs):
    n=len(pairs); po=sum(a==b for a,b in pairs)/n
    ca=Counter(a for a,_ in pairs); cb=Counter(b for _,b in pairs)
    pe=sum(ca[k]*cb[k] for k in set(ca)|set(cb))/n/n
    return n,po,(po-pe)/(1-pe) if pe<1 else 1
ids=sorted(set(A)&set(B))
el=[(A[i]['eligible'],B[i]['eligible']) for i in ids]
both=[i for i in ids if A[i]['eligible']=='yes' and B[i]['eligible']=='yes']
iu=[(A[i]['intended_use'],B[i]['intended_use']) for i in both]
o=[(ot(A[i]),ot(B[i])) for i in both]
print('coded',len(ids)); print('eligible kappa',kappa(el)); print('intended_use kappa',kappa(iu)); print('outcome_targeting(gated) kappa',kappa(o))
print('\nDISAGREEMENTS')
dis=[]
for i in ids:
    d=[]
    for k in ('eligible','intended_use','features_printed','restricts_features','reports_actionability_metric'):
        if A[i].get(k)!=B[i].get(k): d.append(f'{k}:{A[i].get(k)}|{B[i].get(k)}')
    if ot(A[i])!=ot(B[i]): d.append(f'OT:{ot(A[i])}|{ot(B[i])}')
    if d: dis.append(i); print(i,'; '.join(d))
json.dump(dis,open('coding/disagreements.json','w'))
print(len(dis))
