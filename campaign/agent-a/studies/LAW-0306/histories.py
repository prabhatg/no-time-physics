from sympy import QQ_I as C
from itertools import product
import numpy as np
from fractions import Fraction as F
one=C(1);p=C(F(1,2),F(1,2))
def children(r):
    for a in range(1<<len(r)):
        anc=[j for j in range(len(r)) if a>>j&1]
        if any(r[j]&~a for j in anc): continue
        counts=[sum(r[j]>>k&1 for j in anc) for k in anc]
        m=counts.count(0)
        yield r+(a,),C(1,F(3*m-4*counts.count(1),3)),p**m*(one-p)**(len(r)-len(anc))
def neighbors(r):
    for j in range(len(r)-1):
        if r[j+1]>>j&1: continue
        s=[a^(3<<j) if ((a>>j)^(a>>(j+1)))&1 else a for a in r]
        s[j:j+2]=s[j:j+2][::-1]
        yield tuple(s)
d={(): (one,one,one)}
for n in range(1,7):
    h={}
    for r,(local,raw,pc) in d.items():
        kids=list(children(r))
        z=sum((x for _,x,_ in kids),C(0))
        assert sum((x for _,_,x in kids),C(0))==one
        for u,x,y in kids:h[u]=local*x/z,raw*x,pc*y
    Z=sum((v[1] for v in h.values()),C(0))
    assert Z
    nrm={u:(x,y/Z,z) for u,(x,y,z) in h.items()}
    bad=[0]*3; lab=[0]*3; examples={}
    for r,v in prev.items() if n>1 else d.items():
        keys=[u for u,_,_ in children(r)]
        for i in range(3):
            s=sum((nrm[u][i] for u in keys),C(0))
            if s!=v[i]:
                bad[i]+=1;examples.setdefault('restriction',(r,str(s),str(v[i])))
    for r,v in nrm.items():
        for u in neighbors(r):
            if r>=u:continue
            for i in range(3):
                if nrm[u][i]!=v[i]:
                    lab[i]+=1;examples.setdefault('labels',(r,u,str(v[i]),str(nrm[u][i])))
    print('size histories normalization restrictions swaps',n,len(h),str(Z),bad,lab,examples)
    assert bad[0]==bad[2]==lab[1]==lab[2]==0
    if n==5:print('five event geometry',*[str(y) for y in nrm[(0,0,3,2,1)]])
    prev=nrm;d=h
assert bad[1]*lab[0]>0
# Four fine alternatives in the two labs. Exact rational vectors on the Bell input.
I=np.eye(2,dtype=int);Z=np.diag([1,-1]);X=I[::-1]
def branch(ops,psi):
    def P(k,s):return F(1,2)*(I+s*ops[k])
    return {s:np.kron(P(1,b)@P(0,a),P(3,d)@P(2,c))@psi
            for s in product([-1,1],repeat=4) for a,b,c,d in [s]}
def score(ops,psi,exact):
    v=branch(ops,psi)
    total=0
    check=lambda a:np.max(abs(a))==0 if exact else np.max(abs(a))<1e-12
    assert check(sum(v.values())-psi)
    for i,j in product(range(2),range(2,4)):
        pairs=list(product([-1,1],repeat=2))
        w=[sum(y for s,y in v.items() if (s[i],s[j])==p) for p in pairs]
        for k,(a,b) in enumerate(pairs):
            assert check(w[k]-F(1,4)*np.kron(I+a*ops[i],I+b*ops[j])@psi)
            assert all(check((w[k]*w[l]).sum()) for l in range(k))
            total+=F(a*b*(-1 if (i,j)==(1,3) else 1),2)*(w[k]**2).sum()
    return total,max(abs((x*y).sum()/2) for a,x in v.items() for b,y in v.items() if a!=b)
psi=np.array([[1],[0],[0],[1]])
r,fine=score([Z,X,F(1,5)*(3*Z+4*X),F(1,5)*(3*Z-4*X)],psi,True)
assert r==F(14,5) and fine>0
print('exact CHSH and largest fine interference',r,fine)
for v in [0.,np.cos(np.pi/8),1.]:
    s,f=score([Z,X,(Z+v*X)/np.hypot(1,v),(Z-v*X)/np.hypot(1,v)],
              np.array([[1,0],[0,0],[0,0],[v,np.sqrt(1-v*v)]]),False)
    assert abs(s-2*np.hypot(1,v))<1e-12
    print('visibility CHSH interference',*(format(x,'.12g') for x in (v,s,f)))
assert max(a*(c+d)+b*(c-d) for a,b,c,d in product([-1,1],repeat=4))==2

