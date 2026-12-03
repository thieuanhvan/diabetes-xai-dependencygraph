"""Cohen's kappa of coders A and B on the first-round outcome variable, restricted to the 23 papers
that the final codes place in the advice-or-unclear, features-printed set (03/12/2026)."""
import csv, json, glob
from collections import Counter
def load(c):
    d = {}
    for f in sorted(glob.glob(f'coding/coder{c}_batch*.json')):
        for r in json.load(open(f, encoding='utf-8')): d[r['id']] = r
    return d
A, B = load('A'), load('B')
fc = {r['id']: r for r in csv.DictReader(open('coding/final_codes.csv', encoding='utf-8'))}
S = [i for i, r in fc.items() if r['eligible'] == 'yes' and r['intended_use'] in ('advice', 'unclear') and r['features_printed'] == 'yes']
pairs = [(A[i].get('outcome_targeting') or 'NA', B[i].get('outcome_targeting') or 'NA') for i in S]
n = len(pairs); po = sum(a == b for a, b in pairs) / n
ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
print('n', n, 'agreement', round(po, 4), 'kappa', round((po - pe) / (1 - pe), 4))
print('disagreements', [(i, a, b) for i, (a, b) in zip(S, pairs) if a != b])
