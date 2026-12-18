"""Exact scaled integer group enumeration and Molien traces."""
from itertools import combinations,product,permutations
from collections import Counter
import numpy as np
import sympy as s
I=np.eye(4,dtype=np.int64)
B=[I[list(p)]*np.array(e) for p in permutations(range(4)) for e in product([-1,1],repeat=4)]
H=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
roots={tuple(x*I[i]+y*I[j]) for i,j in combinations(range(4),2) for x,y in product([-1,1],repeat=2)}
G={tuple((2*b).flat):2*b for b in B}
for h in [H,H@np.diag([-1,1,1,1])]:
    for b in B:G[tuple((b@h).flat)]=b@h
def check(gs):
    z=s.symbols('z')
    classes=Counter()
    for g in gs:
        assert np.array_equal(g.T@g,4*I)
        assert {tuple(g@r) for r in roots}=={tuple(2*t for t in r) for r in roots}
        for b in [H,2*np.diag([-1,1,1,1]),2*I[[1,0,2,3]],2*I[[3,0,1,2]]]:
            assert not ((g@b)%2).any() and tuple((g@b//2).flat) in G
        classes[tuple(s.Matrix(g).charpoly().all_coeffs())]+=1
    out=Counter()
    for poly,count in classes.items():
        h=[s.S.One]
        for j in range(1,13):
            h.append(-sum(poly[i]*h[j-i]/2**i for i in range(1,min(j,4)+1)))
        for j in [2,4,6,8,10,12]:
            out['scalar',j]+=count*h[j]
        for j in [2,4,6]:
            out['vector',j-1]+=count*h[1]*h[j-1]
            out['ward',j]+=count*(h[2]*h[j]-h[1]*h[j+1])
    print('order',len(gs),'characteristic polynomials',len(classes))
    for name in ['scalar','vector','ward']:
        print(name,[(j,v/len(gs)) for (k,j),v in sorted(out.items()) if k==name])
    return out
check([2*b for b in B])
o=check(list(G.values()))
assert len(G)==1152 and o['scalar',4]==o['ward',4]==o['vector',3]==1152
p=s.symbols('p:4')
q=sum(t*t for t in p)
def moment(n):
    return sum(sum(int(i)*j for i,j in zip(r,p))**n for r in roots)
assert s.expand(moment(4)-12*q**2)==0
assert s.expand(moment(6)-60*q*sum(t**4 for t in p)+48*sum(t**6 for t in p))==0
print('root moments exact, triangles per site',sum(tuple(r[i]-t[i] for i in range(4)) in roots for r in roots for t in roots)//6)
