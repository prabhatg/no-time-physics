"""Exploratory convex relaxation. Counts can mix different towers. No new physical spectrum assumed."""
import numpy as np,itertools,json
from scipy.optimize import linprog
from search import solve,kernel
cfg=list(itertools.product([.3,1,2,3,4,6,8],range(1,5),[0,1]))
def raw(n):return np.stack([kernel(*row,n)*(-1 if row[0]==.3 else 1) for row in cfg])
J=raw(64);u=solve(np.zeros(7))[:7];A=(solve(J.T)[:,:7]-u).T
cons=list(np.eye(7)[[1,2,3,5,6]])
for it in range(100):
    C=np.stack(cons)
    result=linprog(np.ones(len(cfg)),A_ub=-C@A,b_ub=C@u-1,bounds=(0,None),method='highs')
    assert result.success
    x=result.x
    V=solve(x@J)
    a,b,c=V[3:6]
    eig,Z=np.linalg.eigh([[a,b],[b,c]])
    if eig[0]>.999999:break
    r,t=Z[:,0]
    cons.append([0,0,0,r*r,2*r*t,t*t,0])
print('relaxed optimum',result.fun,'min eig',eig[0],'iterations',it+1)
# Scale toward strict feasibility and round complete multiplets.
mult=np.array([(2 if m==.3 else 8)*k for m,k,t in cfg])
best=None
for k in np.arange(1.,3.,.001):
    n=np.rint(k*x/mult).astype(int)*mult
    v=solve(n@J)
    if min(v[1],v[2],v[-1])>1 and (best is None or n.sum()<best.sum()): best=n
if best is not None:
    print('rounded degrees',sum(best),'config counts',[(cfg[i],int(v)) for i,v in enumerate(best) if v])
    for cut in (64,128):
        print('coeff and spectrum',cut,solve(best@raw(cut)))
else: print('simple rounding failed')
