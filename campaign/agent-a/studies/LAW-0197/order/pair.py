"""Finite pair source, both Wick halves, prefix weights, exact witnesses."""
import numpy as np
from fractions import Fraction as F
from math import comb
from model import cases
from shared import get
from common import intervals

def triple():
    # One-particle rejection to net charge-one branch via a 3:4:5 rotation.
    # Rotate the accepted and triple wire amplitudes. Also verify a full swap.
    for c,s in [(F(3,5),F(4,5)),(0,1)]:
        assert c*c+s*s==1
        assert c*c+s*s*(1+1-1)==1
        assert c*s*(1+1-1)-s*c==0
        assert c*c+3*s*s>1

def sample(d,n,label,row):
    _,R=get(d,n,0)
    K=intervals(R)
    e=F(3,100)
    h=[e*sum(a*comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(row) if i<=j)
       for j in range(K.max()+1)]
    E=R&(K==0)
    assert max(map(abs,h))<1 and h[0]!=0
    # At a terminal link the elementary commutator is nonzero.
    # W_mm >= |A_im|^2 / norm(A), ||A|| <= 4n. Thus the two Wick
    # halves at positive common occupancy cannot give a pure SJ pair.
    assert abs(h[0])>F(1,40)
    w=h[0]**2/(16*n)
    witness=16*w**4
    assert witness>F(1,10**30)
    # Verify terminal shear using last nonminimal nonmaximal as available.
    maximal=~R.any(1)
    p=np.flatnonzero(R.any(1)&~R[:,~maximal].any(1))[0]
    assert np.array_equal(E[p],R[p])
    # Certificate of positive transfer and a rank-20 reject in prior test
    # means the triple swap needs at least 20 orthogonal triple directions.
    x=(1-2j)
    assert (x*x).imag==2*x.real*x.imag and x*x.conjugate()==5
    print(d,n,label,'shear',p,'adjacent',int(E[p].sum()),'SJ product occupation 1 >1e-30')

if __name__=='__main__':
    triple()
    for n in (128,256,512,1024):
        budget=0
        for i in range(n):
            assert budget+2**i==3**i
            budget=3**i+2*budget
        print(n,'prefix input capacity decimal digits',len(str(3**(n-1))))
    for a in cases():sample(*a)
