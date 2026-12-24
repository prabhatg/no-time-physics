# B: is the empty-count law forced on every optimum? min/max P(K=k) over the optimal face of the
# LAW-0473 reduced program (A's LAW-0473 row builder, B's objectives and solve)
import sys; sys.path.insert(0,'.')
from a_hier import mat, comps, mult
import numpy as np
from scipy.optimize import linprog
from math import comb
for e in (0.125,0.25,0.375):
  for N in (2,3,4):
    A,D=mat(N); Ad=-A.toarray().astype(float); n=A.shape[1]
    base=dict(A_ub=Ad,b_ub=np.zeros(A.shape[0]),bounds=[(None,None)]*n,method='highs')
    r=linprog(c=D[2].astype(float),A_eq=D[:2].astype(float),b_eq=[1.0,N*e],**base)
    Aeq=np.vstack([D[:2],D[2]]).astype(float); beq=[1.0,N*e,r.fun]
    # rebuild the column index exactly as mat() does, to locate constant terms
    import a_hier
    out=[]
    for k in range(N+1):
        v=np.zeros(n)
        # recompute labels by calling mat's numbering: constant columns are the first created per histogram
        cols={}
        def num(label): return cols.setdefault(label,len(cols))
        # replay mat's numbering order
        for h in comps(N,4):
            z=h[0];f=h[1:]; first=num((0,z,*sorted(f)))
            if z==k: v[first]+=mult(h)
            if list(f)!=sorted(f): continue
            from itertools import product
            for neg in product(*(range(x+1) for x in f)):
                for t in comps(z,4):
                    for i in range(3):
                        others=sorted([f[j] for j in range(3) if j!=i])
                        for kk,q in enumerate(a_hier.poly(f[i],neg[i])):
                            for l,rr in enumerate(a_hier.poly(z,t[0]+t[i+1])):
                                if kk+l and q*rr: num((kk+l,z-l,f[i]-kk,*others))
        assert len(cols)==n
        lo=linprog(c=v,A_eq=Aeq,b_eq=beq,**base).fun; hi=-linprog(c=-v,A_eq=Aeq,b_eq=beq,**base).fun
        lam=(4*N*e-1)/(2*N-1); G=lam*comb(N,k)/2**N+(1-lam)*{0:.75,1:.25}.get(k,0)
        out.append(f"k{k}: [{lo:.8f},{hi:.8f}] G {G:.8f}")
    print(f"e {e} N {N} "+"; ".join(out))
