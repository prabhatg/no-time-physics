"""Check one exact null test, with no numerical eigensolve or FLINT dependency."""
from shared import get
from fractions import Fraction as F
import json
import numpy as np
q0=json.load(open('witness.json'))
n=1024
q=[q0.get(str(i),0) for i in range(n)]
assert all(type(z)==int for z in q)
sq=sum(z*z for z in q)
assert sq>0
p,r=get(4,n,0)
print('nonzero',sum(z!=0 for z in q),'squared norm bits',sq.bit_length())
for kind in ('dyadic','seven'):
    if kind=='dyadic':
        d=max(float(v).as_integer_ratio()[1] for v in p.flat)
        X=[[int(F(float(v))*d) for v in row] for row in p]
    else:
        d=10**7;X=np.rint(p*d).astype(np.int64).tolist()
    mask=[]
    for i,(t,x,y,z) in enumerate(X):
        row=0
        for j in range(i+1,n):
            s,a,b,c=X[j]
            assert s>=t
            if (s-t)**2>(a-x)**2+(b-y)**2+(c-z)**2:row |= 1<<j
        mask.append(row)
        assert sum(1<<int(j) for j in np.flatnonzero(r[i]))==row
    action=[0]*n;w=[0]*3;count=0
    for i,row in enumerate(mask):
        # Peel minimal successors. Delete each successor's entire future.
        while row:
            edge=row&-row;j=edge.bit_length()-1
            row^=edge; row &= ~mask[j]
            count+=1
            action[i]+=q[j];action[j]-=q[i]
            t,x,y,_=X[i];s,a,b,_=X[j]
            for l,theta in enumerate((t*a-s*x,x*b-y*a,j*j-i*i)):
                w[l]+=q[i]*q[j]*theta
    assert not any(action) and w[2]==0
    print(kind,'covers',count)
    for name,h in zip(('E','B'),w):
        slope=F(abs(h),sq*d*d)
        assert slope>0
        print(name,'sign',1 if h>0 else -1,'abs Rayleigh floor x 1e12',slope*10**12//1)
