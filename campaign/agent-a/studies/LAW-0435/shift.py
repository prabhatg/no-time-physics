"""The exact LAW-0434 pair shift, with no chosen neighbor relation in the cost."""
from math import gcd,pi
import numpy as np
from scipy.linalg import expm
tol=1e-10
for n in [5,7,11,19,31,12]:
    x=np.arange(n)
    def perm(p):return np.eye(n)[:,p%n]
    I=np.eye(n)
    # Fourier columns are exp(+2pi i j k/n); shift by L has eigenphase -2pi k L/n.
    F=np.exp(2j*pi*np.outer(x,x)/n)/np.sqrt(n)
    mats=[]
    for l in range(1,n):
        S=perm(x+l)
        assert np.array_equal(perm(l-x)@perm(-x),S)
        g=gcd(l,n)
        if g==1:
            R=perm(l*x)
            assert np.array_equal(R@perm(x+1)@R.T,S)
        def lift(P,z=1):
            a=np.zeros((1+2*n,1+2*n),complex)
            a[:1+n,:1+n]=z*np.eye(n+1)
            a[1+n:,1+n:]=P
            return a
        W=lift(S)
        T=lift(perm(x+1))
        T[1:1+n,1:1+n]=perm(x+1)
        phases=2*pi*((l*x+n//2)%n-n//2)/n
        H=lift((F*phases)@F.conj().T,0)
        E=np.diag([0]+[1]*n+[2]*n)
        for err in [H@T-T@H,H@E-E@H,H-H.conj().T,expm(-1j*H)-W]:
            assert np.max(abs(err))<tol
        # Projector on each whole local pair at j, plus single states.
        assert np.allclose(abs(W[n+1:,n+1:])**2,S,atol=tol)
        a=np.linalg.norm(H,ord=2)
        assert abs(a-2*pi*((n//g)//2)/(n//g))<tol
        mats.append(a)
    print('N',n,'all shifts',n-1,'min max norm %.10f %.10f'%(min(mats),max(mats)))
# Full number-conserving exchange on two hard-core carriers with three states
# empty, occupied with mark 0 and occupied with mark 1.
I=np.eye(9)
P=I.copy()
for a in (1,2):
    for b in (1,2):P[:,3*a+b]=I[:,3*b+a]
H=(I-P)*pi/2
U=expm(-1j*H)
assert np.linalg.norm(P-U)<tol
for Q in [np.kron(np.diag([0,1,1]),np.eye(3)),np.kron(np.eye(3),np.diag([0,1,1]))]:
    assert np.linalg.norm(Q@H-H@Q)<tol
for gate in [I,U]:
    click=[np.sum(abs(gate[:,3*a+1].reshape(3,3)[:,2])**2) for a in [1,2]]
    print('mark click %.8f %.8f correct %.8f'%(*click,(1+click[1]-click[0])/2))
# Norm pi/2 on centered generator, global phase only.
assert np.linalg.norm(expm(-1j*(H-pi/2*I))-1j*P)<tol
print('centered action %.9f'%(np.linalg.norm(H-pi/2*I,2)))
