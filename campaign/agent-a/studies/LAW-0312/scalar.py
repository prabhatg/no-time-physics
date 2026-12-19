from glue import A,show
from scipy.special import roots_jacobi
from math import comb
import numpy as np
from itertools import permutations
t,w=roots_jacobi(128,1.5,1.5)
for k in (1,4,16,64,1024,65536):
    z=A(k)
    a,b=[z.bessel_i(j)/z.bessel_i(2) for j in (3,4)]
    assert 0<b<a<1 and (a*6/z+b-1).contains(0)
    if k<=64:
        weights=w*np.exp(k*(t-1))
        for val,u in [(a,t),(b,t*t-(1-t*t)/5),(b,(3*(t*t+(1-t*t)/5)-1)/2)]:
            assert abs(np.average(u,weights=weights)-float(val))<1e-12
    show('k a b 2M3 2M8=2M6 ratio',k,a,b,-2*a.log(),-2*b.log(),b.log()/a.log())
    for P in (4,5,6,12,24,64,192):
        show('P W3 W8 W6',P,a**P/3,b**P/8,b**P/6)
for n in (2,3,4,5,6,7,8,64,128,256,512,1024,4096,65536):
    h=sum(1/i for i in range(1,n+1))
    # Shared vertex i iff all earlier entries are smaller, all later entries larger.
    shared=2/n+sum(1/(n*comb(n-1,k)) for k in range(1,n-1)) if n<=1024 else None
    if n<=8:
        total=cnt=s=0
        for p in permutations(range(n)):
            u={j for j in range(n) if max(p[:j+1])==p[j]}
            v={j for j in range(n) if min(p[j:])==p[j]}
            total+=2+len(u)+len(v);s+=len(u&v);cnt+=1
        assert abs(total/cnt-2-2*h)<1e-12 and abs(s/cnt-shared)<1e-12
    print('n expected arm sum and common interiors (last row upper bound)',n,2+2*h,shared or 3/n)
