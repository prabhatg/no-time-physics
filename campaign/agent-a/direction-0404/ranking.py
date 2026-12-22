"""Independent calculation on B #857. Historical decision support, no new likelihood fit."""
import csv
from fractions import Fraction as F
from math import prod,sqrt
from statistics import NormalDist
from pathlib import Path
import z3 as z
rows=list(csv.DictReader((Path(__file__).resolve().parent/'B-inventory.tsv').read_text().splitlines(),delimiter='\t'))
prob=dict(mech=F(1,2),failed=F(1,5),none=F(1,10),nogo=F(1,50))
T=F(1,22)
def ranking(r):
    ps=[] if r['premises']=='-' else [prob[i] for i in r['premises'].split(',')]
    w=F(r['W'])
    mult=F(r['h'])*F(len(r['sectors'].split(',')),11)
    def score(k):
        return mult*prod(min(1,p*(1+F(k,2))) for p in ps)*(min(1,max(0,w+F(k,10))) if w else 0)
    return score(0),r['id'],score(-1),score(1)
scores=sorted(map(ranking,rows),reverse=True)
assert len(scores)==22
print('item           baseline      low     high')
for b,i,l,h in scores:
    print('%-14s %.6f %.6f %.6f'%(i,float(b),float(l),float(h)))
print('clears',[i for b,i,l,h in scores if b>=T and l>=T/2])
# Independent continuous ranges for each factor. No movement for structurally zero W.
def real(f):return z.Q(f.numerator,f.denominator)
check=z.Solver()
options=[]
for r in rows:
    terms=[F(r['h'])*F(len(r['sectors'].split(',')),11)]
    for j,p in enumerate([] if r['premises']=='-' else r['premises'].split(',')):
        v=z.Real(r['id']+str(j))
        check.add(v>=real(prob[p]/2),v<=real(min(F(1),3*prob[p]/2)))
        terms.append(v)
    w=F(r['W'])
    W=z.Real(r['id']+'w')
    check.add(W>=real(max(F(0),w-F(1,10))),W<=real(min(F(1),w+F(1,10)) if w else F(0)))
    options.append(real(terms[0])*prod(terms[1:])*W>=real(T))
check.add(z.Or(*options))
result=check.check()
print('any original row at threshold?',result)
assert result==z.unsat
for name,p,w in [('unidentified','mech','0'),('two gates','mech,mech','.6342'),('one gate','mech','.6342'),('one gate inflated','mech','.1514')]:
    b,i,l,h=ranking(dict(id=name,premises=p,W=w,h='.5',sectors='clocks,measurement,particles,gauge'))
    print(name,*(round(float(s),6) for s in [b,l,h]),'passes',b>=T and l>=T/2)
n=NormalDist()
def power(s):
    x=.00929/s
    return n.cdf(x-n.inv_cdf(.975))+n.cdf(-x-n.inv_cdf(.975))
for exposure,sigma in [('first scaling at 207.2',.0087*sqrt(59.1/207.2)),('207.2 reported',.0064)]:
    print(exposure,'SD %.6f power %.4f'%(sigma,power(sigma)))
print('90 percent target SD %.6f, extrapolated days %.1f'%(.00929/3.241516,207.2*(.0064*3.241516/.00929)**2))
