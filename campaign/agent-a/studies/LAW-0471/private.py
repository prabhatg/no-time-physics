"""Two-use extension LP with fresh private local references in both slots."""
from itertools import product
from fractions import Fraction as F
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
import numpy as np
from causal import U,label
D=range(4)
inputs=list(product(U,repeat=2))
def k(i,a,b):return 16*i+4*a+b
def equations(kind):
    # constants in rhs, auxiliary unknown visibility is last column
    if kind=='strong':
        for i,(x,y) in enumerate(inputs):
            for a in D:
                yield {**{k(i,a,b):4 for b in D},1024:1-4*(a==label(x))},1
                yield {**{k(i,b,a):4 for b in D},1024:1-4*(a==label(y))},1
    for x in ([] if kind=='strong' else U):
        for parity in range(2):
            for a in D:
                ids=[i for i,(u,v) in enumerate(inputs) if x==u and sum(v)%2==parity]
                yield {**{k(i,a,b):1 for b in D for i in ids},1024:1-4*(a==label(x))},1
                yield {**{k((i%8)*8+i//8,b,a):1 for b in D for i in ids},1024:1-4*(a==label(x))},1
    if kind=='local':
        for x in U:
            for a in D:
                for y in U[:4]:
                    ids=[i for i,(u,v) in enumerate(inputs) if x==u and v in (y,tuple(1-t for t in y))]
                    yield {**{k(i,a,b):2 for b in D for i in ids},1024:1-4*(a==label(x))},1
                    yield {**{k((i%8)*8+i//8,b,a):2 for b in D for i in ids},1024:1-4*(a==label(x))},1
    for i in ([] if kind=='strong' else range(64)):
        yield {k(i,a,b):1 for a,b in product(D,repeat=2)},1
    for m,n in inputs[1:]:
        S=[i for i in range(3) if m[i] or n[i]]
        if len(S)<3 and (sum(m)%2 or sum(n)%2):continue
        # Single-flag modes already fixed and valid under strong calibration.
        for a,b in product([-1]+S,repeat=2):
            if a==b==-1 or (kind=="strong" and min(a,b)==-1):continue
            yield {k(i,p,q):(-1)**sum(h*g for h,g in zip(m+n,x+y))
                   for i,(x,y) in enumerate(inputs) for p,q in product(D,repeat=2) if (a==-1 or p==a+1) and (b==-1 or q==b+1)},0
def lp(kind):
    rows=list(equations(kind))
    A=lil_matrix((len(rows),1025),dtype=int)
    for j,(row,_) in enumerate(rows):
        for i,v in row.items():A[j,i]=v
    A=A.tocsr()
    b=np.array([v for _,v in rows])
    c=np.zeros(1025,dtype=int)
    c[-1]=-1
    res=linprog(c,A_eq=A,b_eq=b,method='highs')
    assert res.success
    from math import lcm
    from pathlib import Path
    vals={'weak':F(5,8),'local':F(5,9),'strong':F(1,2)}
    opt=vals[kind]
    fn=Path(kind+'.cert')
    if not fn.exists():
        data=[]
        for vec in (res.x,res.eqlin.marginals):
            qs=[F(float(t)).limit_denominator(10**6) for t in vec]
            den=lcm(*(i.denominator for i in qs))
            data.append(' '.join(map(str,[den]+[int(i*den) for i in qs])))
        fn.write_text('\n'.join(data)+'\n')
    # Verify independently with arbitrary-precision Python integers.
    (h,*p),(g,*y)=[list(map(int,line.split())) for line in fn.read_text().splitlines()]
    assert h>0 and g>0 and len(p)==1025 and min(p)>=0 and len(y)==len(rows)
    dual=[0]*1025
    for (row,rhs),weight in zip(rows,y):
        assert sum(val*p[i] for i,val in row.items())==h*rhs
        for i,val in row.items():dual[i]+=weight*val
    assert max(dual[:-1])<=0 and dual[-1]<=-g
    assert F(p[-1],h)==-F(sum(w*r for w,(_,r) in zip(y,rows)),g)==opt
    assert abs(res.fun+float(opt))<1e-8
    print(kind,'rows',len(rows),'primal and dual',opt,'denominators',h,g)
    P=np.array(p[:-1]).reshape(8,8,4,4)
    # Check single-slot drift at the archived optimum, each direction.
    for R in [P,P.transpose(1,0,3,2)]:
        M=R.sum(axis=3)
        target=np.array([[(h-p[-1])+4*int(i==label(x))*p[-1] for i in D] for x in U])
        delta=4*M-target[:,None,:]
        print('worst TV conditional',F(int(abs(delta).sum(axis=2).max()),8*h),
              'local',F(int(abs(delta+delta[:,::-1]).sum(axis=2).max()),16*h))
        # Independently verify all 4^3 reference-dependent maps with no flag access.
        if kind!='weak':
            from junction import sign
            for maps in product(list(product(range(2),repeat=2)),repeat=3):
                ids=[U.index(sign(tuple(maps[i][r[i]] for i in range(3)),r)) for r in U]
                assert not delta[:,ids].sum(axis=1).any()
    # Independent direct normalization. Contract random deterministic
    # double-slot operations with all open rows, including both references.
    from junction import sign
    import random
    rng=random.Random(471)
    trans=[[U.index(sign(x,r)) for x in U] for r in U]
    flags=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
    for _ in range(100):
        f=[[rng.randrange(4) for _ in range(16)] for _ in range(3)]
        mass=0
        for i,r in enumerate(U):
            for j,t in enumerate(U):
                for a,u in enumerate(flags):
                    for b,v in enumerate(flags):
                        xy=[f[l][8*r[l]+4*t[l]+2*u[l]+v[l]] for l in range(3)]
                        x,y=[sum(((z>>shift)&1)<<(2-k) for k,z in enumerate(xy)) for shift in (0,1)]
                        mass+=int(P[trans[i][x],trans[j][y],a,b])
        assert mass==64*h
    print('100 additional deterministic wirings normalized')
if __name__=='__main__':
    for mode in ['weak','local','strong']:lp(mode)
