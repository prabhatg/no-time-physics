"""SU(2),SU(3) character recursion, fundamental tensor products."""
from collections import defaultdict
import numpy as np
from scipy.special import jv
from math import pi
def neighbors(r,d):
    a,b=r
    if d==2:
        yield a+1,0
        if a: yield a-1,0
    else:
        yield a+1,b
        if a: yield a-1,b+1
        if b: yield a,b-1
def calc(d,k,t,n):
    coeff=defaultdict(complex)
    v={(0,0):1}
    for j in range(n+1):
        temp=defaultdict(complex)
        for r,h in v.items():
            coeff[r]+=h
            for s in neighbors(r,d):
                temp[s]+=1j*k*h/(j+1)/(1 if d==2 else 2)
            if d==3:
                for s in neighbors(r[::-1],d):
                    temp[s[::-1]]+=1j*k*h/(j+1)/2
        v=temp
    C=lambda a,b:a*(a+2)/4 if d==2 else (a*a+b*b+a*b+3*(a+b))/3
    assert abs(sum(abs(h)**2 for h in coeff.values())-1)<1e-10
    assert abs(sum(C(*r)*abs(h)**2 for r,h in coeff.items())-k*k*({2:.75,3:2/3}[d]))<1e-10
    wave={r:h*np.exp(-1j*t*C(*r)) for r,h in coeff.items()}
    return sum(h*wave.get(s,0).conjugate() for r,h in wave.items() for s in neighbors(r,d))/d
for k,t in [(0,pi/4),(.5,0),(.5,pi/4)]:
    for d in [1,2,3]:
        if d==1:
            c=jv(1,2*k*np.sin(t))
        else:
            c=calc(d,k,t,24)
            assert abs(c-calc(d,k,t,16))<1e-10 and abs(c.imag)<1e-10
        W=abs(c)**2
        assert (W>.00001 if k*t else W<1e-23)
        print('k,t/pi,d',k,t/pi,d,'W=%.12f'%W)
        if k*t:
            for m in (2,8,32,128,512,2048):
                print(m,'joint sum_C %.6f'%((23/4)*k*k*m),'count tension %.9f'%(-np.log(W)/np.sqrt(m)))
