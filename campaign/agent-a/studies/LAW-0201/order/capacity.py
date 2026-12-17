from itertools import product
from shared import get
from flint import arb as A,ctx
import numpy as np
from z3 import Solver,Ints,Or,And,unsat
ctx.prec=148
# Distinct labels in each two-site cell must be close in every coordinate.
x,y,i=Ints('x y i')
z=Solver();z.add(2*i<=x,x<2*i+2,2*i<=y,y<2*i+2,Or(x-y>=2,y-x>=2))
assert z.check()==unsat
for w in [16,32,64]:
    rad=w/(2*A.pi())
    r=int((rad+A(1)/2).floor().unique_fmpz())
    assert rad+A(1)/2<r+1
    for d in [2,4]:
        sites=set()
        for pt in product(range(-r,r+1),repeat=d-1):
            low=sum(max(0,2*abs(i)-1)**2 for i in pt)
            if low<4*rad**2:sites.add(pt)
            else:assert low>4*rad**2
        cells=set(tuple(i//2 for i in x) for x in sites)
        print(w,d,'sites, cells',len(sites),len(cells))
        for n in [128,256,512,1024]:
            P,R=get(d,n,0)
            p=np.rint(P[:,1:]*10**7).astype(np.int64)
            assert (p**2).sum(1).max()<10**14
            h=np.zeros(n,int)
            for i in range(n):h[i]=1+h[R[:,i]].max(initial=0)
            size=np.bincount(h)
            chosen=np.flatnonzero(h==size.argmax())
            assert not R[np.ix_(chosen,chosen)].any()
            def place(i):
                pt=tuple(int((rad*int(x)/10**7+A(1)/2).floor().unique_fmpz()) for x in p[i])
                assert pt in sites
                return pt
            actual=list(map(place,chosen))
            occ={tuple(i//2 for i in t) for t in actual}
            print(d,n,'max layer',len(chosen),'excluded',int(len(chosen)>len(cells)),'used',len(set(actual)),len(occ))
