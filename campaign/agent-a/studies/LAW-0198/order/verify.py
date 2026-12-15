"""Independent certificate of two super-solutions. Exact, no optimization."""
from fractions import Fraction
import numpy as np
import sys,json
from shared import get
samples={d:(u,c) for d,u,c,_ in json.load(open('witness.json'))}
seen=set()
for line in open(sys.argv[1]):
    d,n,name,reverse,x,y,z=json.loads(line)
    assert (d,n,name) not in seen
    seen.add((d,n,name))
    u,c=samples[d]
    h={'BD':[2,-4,2] if d==2 else [1,-9,16,-8],'U':u,'C':c}[name]
    h=list(map(Fraction,h))
    # Different interval counter, exact at these sizes.
    _,R=get(d,n,0)
    K=(1.*R@R).astype(int)
    layers=[]
    for j in range(K.max()+1):
        v=abs(3*h[0]/100)
        layers.append(-((-10**6*v)//1))
        h=[(97*r+3*s)/100 for r,s in zip(h,h[1:]+[0])]
    T=(np.array(layers)[K]*R).astype(object)
    if not reverse:T=T.T
    x,y,z=[np.array(b,dtype=object) for b in (x,y,z)]
    rec,=[r.split() for r in open('verify.log') if r.startswith(f'{d} {n} {name} vertex ')]
    m,p=map(int,rec[-5:-3])
    assert x.shape==y.shape==z.shape==(n,) and all(type(v) is int for seq in (x,y,z) for v in seq)
    assert np.all(x>0)
    assert np.all(10**6*(y-x)>=T@y)
    assert np.all(10**6*(z-y)>=T.T@z)
    assert np.all(10**6*z<=198855*m*p*x)
assert seen=={(d,n,h) for d in (2,4) for n in (128,256,512,1024) for h in ['BD','U','C']}
print('24 integer Schur witnesses, accepted probability at most .198855')
