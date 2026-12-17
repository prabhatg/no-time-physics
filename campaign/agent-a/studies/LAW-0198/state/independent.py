"""Independent numerical evaluator by eigensystem and quadrature of the current."""
import json
import numpy as np
import scipy.linalg as la
from fractions import Fraction
from math import comb
from shared import get
def check(d,n,w,record):
    _,r=get(d,n,0)
    _,_,i,j,g,lo,hi,*tests=record
    dists=r*1. @ r
    h=(r & (dists==0)).astype(float)
    h+=h.T
    deg=h.sum(0)
    l,v=la.eigh((np.diag(deg)-h)/max(deg))
    a=np.pi/4
    freq=np.arccosh(3*(2+np.cosh(a))/(3-l)-2)/a
    t=r.sum(0)/(16*n)
    y=abs((v[i]*np.sin((t[i]-t[j])*freq)/freq) @ v[j])
    assert lo-1000<y*1.e18<hi+1000
    f=[]
    for row in w:
        q=list(map(float,map(Fraction,row)))
        tab=np.array([sum(b*comb(k,m)*.03**(m+1)*.97**(k-m) for m,b in enumerate(q) if m<=k)
                       for k in range(int(dists.max())+1)])
        A=r*tab[dists.astype(int)]-np.eye(n)
        source=np.eye(n)[0]
        f.append(la.solve_triangular(A,source)-la.solve_triangular(A,source,trans='T'))
    f=np.array(f).T
    amplitudes=v.T@f
    x,y=np.polynomial.legendre.leggauss(8)
    net=np.zeros(3)
    for z,weight in zip(x,y):
        phase=np.outer(t*(z+1)/2,freq)
        c=v*np.cos(phase)
        s=v*np.sin(phase)
        # Sum current into each site at its own integration time.
        rate=((s/freq)@amplitudes)*((c*freq**2)@amplitudes)-(c@amplitudes)*((s*freq)@amplitudes)
        net+=weight*(t@rate)/2
    for val,b,e in zip(net,tests[::2],tests[1::2]):
        assert b-1000<val*1.e18<e+1000
    print(d,n,'spectral commutator and integrated currents within 1e-15')
table=iter([list(map(int,s.split())) for s in open('orders.log').readlines()[1:]])
for d,u,c,data in json.load(open('witness.json')):
    for n in (128,256,512,1024):
        row=next(table)
        assert row[:2]==[d,n]
        check(d,n,[[2,-4,2] if d==2 else [1,-9,16,-8],u,c],row)
