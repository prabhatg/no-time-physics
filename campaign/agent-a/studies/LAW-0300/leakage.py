"""Exact determinant leakage in units t=2. No Hilbert space truncation."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
from flint import fmpz_poly as poly
@lru_cache(None)
def data(d,power=1):
    assert d in (1,2,3)
    V=2**d
    a=F(1,V**15)
    b=sum(F(comb(32,j)*(V+1)**(32-j)*(V-1)**j,(2*V)**32*max(j,1)) for j in range(33))
    D=V*(b+F(32*d*V,2**31))
    L=[]
    for r in range(33):
        p=poly([0])
        for j in range(d+1):
            w=poly([1,1])**(d-j)*poly([1,-1])**j
            p+=comb(d,j)*((w-1)**r*(w+1)**(32-r)+(w-1)**(32-r)*(w+1)**r)
        assert p[0]==(V*2**32 if r in (0,32) else 0)
        assert min(p.coeffs())>=0
        L.append(sum(F(V*int(p[i]),i**power*(2*V)**32) for i in range(1,len(p))))
    assert L==L[::-1] and all(L[i]>L[i+1] for i in range(16))
    return a,D,L
if __name__=='__main__':
    for d in range(1,4):
        a,D,L=data(d)
        print('V a D',2**d,float(a),float(D))
        print('L 0..16',*(format(float(l),'.10g') for l in L[:17]))
        for u in (F(1,4),F(1)):
            m=1-u*D
            H=1+u*D
            lower=-u*a-u*u*L[0]/m
            high=-(u*a+u*u*L[0]/H)/(1+u*u*L[0]/H**2)
            first=-u*u*L[1]/m
            odd=u*a-u*u*L[0]/m
            odd_upper=(u*a-u*u*L[0]/H)
            if odd_upper<0:odd_upper/=1+u*u*L[0]/H**2
            print('u, E0, lowest charged lower, other neutral',float(u),*(format(float(i),'.10g') for i in [lower,high,first,odd,odd_upper]))
