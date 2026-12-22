"""Trace candidate claims and verify distinctions between BR, bound and power."""
import csv,re,hashlib,math
from pathlib import Path
for name in ['claims.tsv','follow.tsv']:
    print(name,hashlib.sha256(Path(name).read_bytes()).hexdigest())
with open('claims.tsv') as f:
    claims=list(csv.DictReader(f,delimiter='\t'))
with open('follow.tsv') as f:
    follow=list(csv.reader(f,delimiter='\t'))
assert len(claims)==872 and len(follow)==55
lines=[(x['LAW'],x['claim']) for x in claims]+[(x[0],x[3]) for x in follow]
assert set(x for x,_ in lines)=={f'LAW-{n:04}' for n in range(1,406)}
print('coverage',len(claims),len(follow),len(set(x for x,_ in lines)))
for term in ('emergen|fundamental metric|record law|ontology|spacetime','everpresent|[cC]ount.driven|vacuum|[Ff]our.volume',
             'DESI|Hubble|Pantheon|redshift|quasar|BAO|dilation|CMB|Holometer|Holograph|JUNO',
             'data|published|measured|measurement|laboratory|experimental|observed|likelihood|evidence|[Bb]ayes'):
    found={x[-4:] for x,s in lines if re.search(term,s,re.I)}
    print(term,len(found),*sorted(found))
print("Physical comparisons from archived summaries, never combined")
print("0274 exp(-109) %.6g"%math.exp(-109))
print("0298 1/11.4 %.7g"%(1/11.4))
print("0389 BF95 .0118442 conditional approximation %.6f"%(.0118442*131072/49348))
print("0390 BF95 .0015033 live .014796")
print("0395 fixed and free ratios %.6g %.6g"%(math.exp(-80.42),math.exp(-32)))
# Exact toy marginal and conditional check with a survival event.
from fractions import Fraction as F
p,q=(F(1,3),F(2,3)),(F(1,7),F(5,7))
keep=F(4,5),F(1,5)
def integral(f): return sum(w*x for w,x in zip(p,f))
raw=integral([a*b for a,b in zip(q,keep)])
live=raw/integral(keep)
assert live!=raw
print("same-law exact rational example raw and live",raw,live,"BF",raw/raw,live/live)
