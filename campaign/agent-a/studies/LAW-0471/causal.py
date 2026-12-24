"""Exact finite strategies for a causal mixture. Labels 0,1,2,3 mean none,A,B,C."""
from itertools import product
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
bits=range(2)
U=list(product(bits,repeat=3))
def flag(x,y,z):
    return ((1-y)*z,(1-z)*x,(1-x)*y)
def label(u):
    return sum((i+1)*v for i,v in enumerate(flag(*u)))
def strategies(first,t,orders):
    # First flag decided now. Next lab depends on first input only if dynamic.
    # Last may use both earlier inputs and its own. Never emit two ones.
    rows=set()
    for s in orders:
        second=(first+s)%3
        last=3-first-second
        V=[u for u in U if u[first]==t]
        for a in bits:
            for b in product(bits,repeat=2):
                for c in product(bits,repeat=4):
                    r=[]
                    for j,u in enumerate(V):
                        h=[0]*3
                        h[first],h[second],h[last]=a,b[u[second]],c[j]
                        if sum(h)>1: break
                        r.append(sum((i+1)*v for i,v in enumerate(h)))
                    if len(r)==4: rows.add(tuple(r))
    return sorted(rows)
def vertices(dynamic):
    rows=set()
    for i,orders in product(range(3),[[1,2]] if dynamic else [[1],[2]]):
        for r,s in product(strategies(i,0,orders),strategies(i,1,orders)):
            j,k=[p for p in range(3) if p!=i]
            rows.add(tuple((r,s)[u[i]][2*u[j]+u[k]] for u in U))
    return sorted(rows)
if __name__=='__main__':
    goal=np.array([label(u) for u in U])
    for dyn in (False,True):
        V=np.array(vertices(dyn))
        print('dynamic',dyn,'rows',len(V),'score',np.mean(V==goal,axis=1).max())
        H=np.eye(4)[V].reshape(len(V),32)
        d=np.eye(4)[goal].ravel()-.25
        A=np.column_stack((H.T,-d))
        m=linprog([0]*len(V)+[-1],A_eq=A,b_eq=[.25]*32,method='highs')
        assert m.success
        p={i:F(float(m.x[i])).limit_denominator(100000) for i in np.where(m.x>1e-9)[0]}
        assert all(sum(p[i]*F(A[j,i]) for i in p)==F(1,4) for j in range(32))
        print('visibility',p[len(V)],'terms',len(p)-1)
        # Dual minimized negative visibility. Verify all vertices and the ray exactly.
        q=[F(float(x)).limit_denominator(100000) for x in m.eqlin.marginals]
        assert sum(q)/4==-p[len(V)] and sum(a*F(b) for a,b in zip(q,d))==1
        assert max(sum(q[4*j+k] for j,k in enumerate(row)) for row in V)==0
        assert p[len(V)]==(F(5,9) if dyn else F(3,7))
        print('dual',*q)
        for i in p:
            if i<len(V): print(''.join(map(str,V[i])),p[i])
