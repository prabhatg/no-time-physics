"""Closed walks and two-pulse return. All times in inverse gap units."""
from fractions import Fraction as F
from itertools import permutations
from math import prod, pi
import numpy as np
from scipy.linalg import expm

T=2*pi
def ring(n):
    X=np.zeros((n,n),complex)
    for j in range(n-1): X[j,j+1]=X[j+1,j]=1
    X[1,0]=X[0,1]=2
    X[0,n-1]=1j
    X[n-1,0]=-1j
    return X
def exact(n):
    X=ring(n)
    D=[sum(F(int(abs(X[i,j])**2),i-j) for j in range(n) if i!=j) for i in range(n)]
    dc=sum((D[i]-D[0])**2/prod(i-j for j in range(n) if i!=j) for i in range(n))
    ds=D[1]-D[0]-(D[-1]-D[0])/(n-1)
    return -4*ds*dc
def contour(n,m,rad):
    H=np.diag(np.arange(n))
    X=ring(n)
    # Holomorphic extension of the real-amplitude return probability.
    # Separate the bra evolution. Conjugating complex contour points is invalid.
    amps=rad*np.exp(2j*pi*np.arange(m)/m)
    def pr(Y):
        V=np.array([expm(-1j*T*(H+z*Y)) for z in amps])
        W=np.array([expm(1j*T*(H+z*Y.conj())) for z in amps])
        return (V[:,:,0] @ V[:,0,:].T)*(W[:,:,0] @ W[:,0,:].T)
    d=pr(X)-pr(X.conj())
    return np.fft.fft2(d)/m**2/rad**np.add.outer(np.arange(m),np.arange(m))/T**3
def train(E,X,t,a):
    U=np.eye(len(E),dtype=complex)
    for step,v in zip(t,a):
        U=expm(-1j*step*(np.diag(E)+v*X))@U
    return abs(U)**2
def mixed(E,X,t,i):
    # Evaluate the coefficient of the product of all kick areas on both sides
    # of the density matrix without using paths.
    R=np.zeros_like(X)
    R[i,i]=1
    for b in t:
        A=X*np.exp(1j*np.subtract.outer(E,E)*b)
        R=-1j*(A@R-R@A)
    assert abs(R[i,i].imag)<1e-10
    return R[i,i].real
for n in range(3,10):
    E=np.arange(n)
    X=ring(n)
    a=np.array([.17,.65,-.2])
    t=np.array([.8,1.1,1.35])
    def diff(times,areas):return train(E,X,times,areas)-train(E,X.conj(),times,areas)
    assert np.allclose(np.diag(diff(t,a)), -np.diag(diff(t[::-1],a[::-1])),atol=1e-13)
    assert abs(diff([.7,.9,.7],[.13,.4,.13])[0,0])<1e-13
    for k in range(1,n):
        times=np.arange(k)*.52
        assert abs(mixed(E,X,times,0)-mixed(E,X.conj(),times,0))<1e-11
    # Successive integer energies give unit signed gaps until the last jump.
    # Choose unequal delays to avoid time symmetry.
    times=.05*np.arange(n)**2+.3*np.arange(n)
    M=mixed(E,X,times,0)-mixed(E,X.conj(),times,0)
    assert abs(M)>1e-4
    assert exact(n)!=0
    print('ring',n,'mixed %.8g'%M,'strobe degree',n+6,'coefficient / T^3',exact(n))
for n in [3,4,5,6]:
    for m,rad in [(28,.126),(36,.14)]:
        c=contour(n,m,rad)
        low=max(abs(c[i,j]) for i in range(n+6) for j in range(n+6-i))
        err=abs(c[3,n+3]-float(exact(n)))
        assert low<.002 and err<.002
        print('Cauchy',n,m,'coefficient and lower degrees checked')
# Unresolved mirror pairs, at fixed zero level
E=np.arange(-2,3)
X=np.zeros((5,5),complex)
X[3,2]=X[4,3]=1
X[2,4]=1j
X+=X.T.conj()
X=X-X[::-1,::-1]
A=train(E,X,t,a)
B=train(E,X.conj(),t,a)
assert np.allclose(B,A[::-1,::-1],atol=1.e-12)
assert abs(A[2,2]-B[2,2])<1e-12
assert abs(A[4,4]-B[4,4])>1e-5
print('mirror central %.9f %.9f extreme %.9f %.9f'%(A[2,2],B[2,2],A[4,4],B[4,4]))
# A finite witness and a strobe detuning check
for det in [0,.03]:
    A=train([0,1,2+det],ring(3),[T,T],[.1,.2])
    B=train([0,1,2+det],ring(3).conj(),[T,T],[.1,.2])
    print('two pulses detuning',det,'return %.10f %.10f'%(A[0,0],B[0,0]))
