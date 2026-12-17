"""Projection to the complete three-event poset distribution."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from functools import lru_cache
from finite import cell, A
@lru_cache(None)
def nodes(n):
    x,w=leggauss(n)
    return (x+1)/2,w/2
def laws(a,u,n):
    k=u/((1+u)*a*(1-a));W=1+2*a*(1-a)*u
    x,w=nodes(n)
    def wing(t):
        s=t*x
        prob=6*t*s*(1-(1-u*(1-t)/t)*s)*w/W
        # Past endpoint subdiamonds are flat in a left wing, future ones include the lens.
        F=s*s/W
        G=((1-s)**2+2*k*(t-s)**2*(1-t)**2/(1-s-k*(t-s)*(1-t)))/W
        return np.array([prob.sum(),prob@F/3,prob@G/3,prob@(F*F)/15,prob@(G*G)/15,prob@(F*G)/90])
    mass,c,d,P,R,M=wing(a)+wing(1-a)[[0,2,1,4,3,5]]
    assert abs(mass-1)<1e-13 and abs(c-d)<1e-13
    chain=6*M
    high=3*(P-2*M);low=3*(R-2*M)
    one=3*c-2*(high+low)-3*chain
    return np.array([1-chain-high-low-one,one,high,low,chain])
def matrices(a,u,n):
    h=1e-17
    table=np.array([laws(a,u,n),laws(a+1j*h,u,n).imag/h,laws(a,u+1j*h,n).imag/h])
    assert min(table[0])>0
    def fisher(x):
        d=x[1:]
        return (d/x[0])@d.T
    pair=table.copy()
    pair[:,2]+=pair[:,3]
    return fisher(table),fisher(pair[:,[0,1,2,4]])
print('alpha u full_Iaa full_Iau full_Iuu min_eigen pair_min_eigen')
for a in [1/3,.4,.5,2/3]:
    for u in [0,.25,.5,1.5]:
        full,pair=matrices(a,u,96)
        d,e=matrices(a,u,48)
        mins=[np.linalg.eigvalsh(J)[0] for J in [full,pair]]
        assert max(np.max(abs(full-d)),np.max(abs(pair-e)))<1e-11
        assert min(np.linalg.eigvalsh(full-pair))>=-1e-13
        assert np.max(abs(laws(a,u,96)-laws(1-a,u,96)[[0,1,3,2,4]]))<1e-12
        c=laws(a,u,96)@np.array([0,1,2,2,3])/3
        assert abs(c-float(cell(A(a),0,A(u/((1+u)*a*(1-a))))[2]))<1e-12
        if u==0:assert abs(mins[0])<1e-18
        print(*(f'{y:.8g}' if abs(y)>1e-13 else '0' for y in [a,u,full[0,0],full[0,1],full[1,1],*mins]),'resolved',mins[0]>1e-10)
