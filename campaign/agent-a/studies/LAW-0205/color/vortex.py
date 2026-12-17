"""Same 132 four-dimensional sprinkled histories from LAW-0204, no reselection."""
from collections import defaultdict
from csv import DictReader
import numpy as np
from scipy.sparse import csr_matrix
from flint import arb as A,ctx
from sprinkle import paired
from common import intervals
ctx.prec=180
area=A(6)/25*12/25
slab=(A(12)/25)**2
vol=2*A.pi()/3
def tick(y):
    if y==0:return 0
    k=(y*10**8).floor().unique_fmpz()
    assert k!=None
    return int(k)
rows=defaultdict(list)
print('n r N diamonds interior2 interiorMore N11 N21 N12 N22 mixed hits')
for q in DictReader(open('panel.csv')):
    if q['d']!='4' or q['mode']!='poisson':continue
    n,r=int(q['n']),int(q['r'])
    P,R,g,perm=paired(4,n,r)
    assert len(P)==int(q['N'])
    assert [sum(g==j) for j in range(6)]==[int(q['h'+j]) for j in 'ASMCEH']
    X=np.rint(P*10**7).astype('int64')
    for tag,name in [(7400000,'inner'),(9800000,'outer')]:
        t,x,y,z=X[g==4].T
        assert sum((t-10**7)**2>(x-tag)**2+y*y+z*z)==int(q[name])
    I=intervals(R)
    cover=csr_matrix(R & (I==0),dtype=np.int64)
    paths=cover@cover
    u,v=paths.nonzero()
    h=paths.toarray()[u,v]
    M=h*(h-1)//2
    assert (I[u,v]>=h).all()
    two=int(M[I[u,v]==2].sum())
    more=int(M[I[u,v]>2].sum())
    assert two+more==M.sum()
    z=[0]*4
    # Compare exact rational thresholds on binary64 stored coordinates.
    def inside(x,b): # centered at 0, width radius b/100
        a,d=float(x).as_integer_ratio()
        return abs(a)*100<b*d
    for t,x,y,w in P:
        if not inside(y,24) or not inside(w,24):continue
        for j in range(4):
            a,d=float(t).as_integer_ratio()
            if abs(a-d)*100 < (24 if j<2 else 48)*d and inside(x,12 if j%2==0 else 24):
                z[j]+=1
    k=z[3]-z[2]-z[1]+z[0]
    mu=n*area*slab/vol
    assert k>=0
    hit=int(9*mu<10*k<11*mu)
    if not hit:assert 10*k<9*mu or 10*k>11*mu
    print(n,r,len(P),two+more,two,more,*z,k,hit)
    if r!=0:rows[n].append((z,k,hit,two,more))
print('heldout n N hit empty d2 dMore logTheory logPanel meanTheory meanPanel relMeanError compensatedTheory compensatedPanel ticks_1e8')
def chi(group,q):
    base=1-3*q/2
    av=[sum(base**z[j] for z,*_ in group)/len(group) for j in range(4)]
    return -(av[3]*av[0]/(av[2]*av[1])).log()/area
for n,v in sorted(rows.items()):
    assert len(v)==32
    q=A(1)/16
    density=n/vol
    quenched=-(1-3*q/2).log()
    k=sum(r[1] for r in v)
    target=density*slab*3*q/2
    measured=chi(v,q)
    print('heldout',n,len(v),sum(r[2] for r in v),sum(r[1]==0 for r in v),
          sum(r[3] for r in v),sum(r[4] for r in v),
          *(tick(x) for x in [density*slab*quenched,quenched*k/(area*len(v)),target,
             measured,measured/target-1,24*slab/vol,chi(v,A(16)/n)]))
assert len(rows)==4
