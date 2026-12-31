"""Independent finite spatial and Euclidean-frequency response. Pure NumPy."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from math import pi, sqrt
from numpy.polynomial.legendre import leggauss

def eval_zone(m,n,qrel):
    t,w=leggauss(n)
    k=(t+1)**2*pi/8
    w=w*(t+1)/2
    x=np.sin(k[:,None,None])**2
    y=np.sin(k[None,:,None])**2
    z=np.sin(k[None,None,:])**2
    R=x+y+z+m*m
    E=np.sqrt(R)
    q=qrel*m
    ep=np.sqrt(x+z+np.sin(k[None,:,None]+q/2)**2+m*m)
    em=np.sqrt(x+z+np.sin(k[None,:,None]-q/2)**2+m*m)
    param0=-(1-x)*(1-x/R)/(2*E)
    paramq=-(1-x)*(1+(R-2*x-np.sin(q/2)**2)/(ep*em))/(2*(ep+em))
    paramu=param0*((2*E)**2/((2*E)**2+q*q))
    magnetic=(paramq-param0)/(q*q)
    electric=(paramu-param0)/(q*q)
    dia=x/(2*E)
    ee=(1-x)*(1-x/R)/(8*R*E)
    bb=(1-x)*((1-y)-(1-2*y)*x/R)/(8*R*E)
    gap=x*((2-y-z)*(x+m*m)+(y-z)**2)/(16*R**2*E)
    def avg(f):
        return np.einsum('i,j,k,ijk->',w,w,w,f)
    a,b=avg(ee),avg(bb)
    assert abs(avg(dia+param0))<2.e-9
    assert abs(a-b-avg(gap))<2.e-10
    return np.array([avg(electric),avg(magnetic)]), np.array([a,b]),m*avg(1/E)/2

print('m   E(.05m)   B(.05m)   E(.025m)  B(.025m)  E(0)      B(0)      sublattice imbalance')
for m in [1.,.30,.10,.03,.01,.003]:
    a,ref,imb=eval_zone(m,96,.05)
    b,ref2,_=eval_zone(m,112,.025)
    ext=(4*b-a)/3
    assert max(abs(ref-ref2))<1e-8
    assert max(abs(ext-ref2))<2e-7
    print('%5.3f'%m,*['%.7f'%v for v in (*a,*b,*ref2,imb)])
print('continuum per-site log slope %.8f'%(1/(3*pi*pi)))

# Independent site-basis check of the bond instability. Even side, antiperiodic twist.
from itertools import product
def finite(m,t,L=6):
    sites=list(product(range(L),repeat=3))
    num={a:j for j,a in enumerate(sites)}
    H=np.zeros((L**3,L**3),complex)
    for a,i in num.items():
        H[i,i]=(-1)**sum(a)*m
        for axis in range(3):
            b=list(a)
            b[axis]=(b[axis]+1)%L
            j=num[tuple(b)]
            sign=(-1)**(sum(a[:axis])+(b[axis]==0))
            scale=sqrt(1-t*t)+(-1)**a[0]*t if axis==0 else 1
            H[i,j]=-.5j*sign*scale
            H[j,i]=H[i,j].conjugate()
    evals,U=np.linalg.eigh(H)
    k=(2*np.array(sites)+1)*pi/L
    p=np.sin(k)**2
    r=m*m+p.sum(axis=1)
    assert np.max(abs(np.sort(evals**2)-np.sort(r+t*t*(1-2*p[:,0]))))<1e-11
    assert abs((evals**2).mean()-m*m-1.5)<1e-11
    density=(abs(U[:,:L**3//2])**2).sum(axis=1)
    return evals[:L**3//2].sum()/L**3,density

print('6-cube per-site determinant energies, equal auxiliary cost')
for m in [0.,.03,.3,1.]:
    f0,_=finite(m,0.)
    f1,r1=finite(m,.1)
    f2,r2=finite(-m,.1)
    assert abs(f1-f2)<1e-11 and f1<f0
    assert np.max(abs((r1+r2)/2-.5))<1e-11
    print('m%.3f uniform %.8f alternated %.8f isolated-dimer lower bound %.8f'%
          (m,f0,f1,-.5*sqrt(m*m+1.5)))
