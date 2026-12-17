"""Direct Fourier check and a one-site-in-space C* Wilson Fock reconstruction."""
from itertools import combinations
import numpy as np
from scipy.linalg import block_diag,expm
from math import log,pi,asinh,sinh,cosh,acosh
def fmt(*a):return ' '.join('%.10g'%x for x in a)
p=np.arange(1024)*(2*pi/1024)
for x in [.10652,.0668]:
    a=8*asinh(x/2)
    beta=1/(cosh(a)-1)
    y=2*sinh(acosh(1+1/(4*beta))/8)
    z=2*sinh(acosh(1+1/(beta-1/16))/8)
    g=8*asinh(z/2)
    r=np.exp(-g)
    print('x beta halfMass matchedPairMass',fmt(x,beta,y,z))
    assert r>3/5
    print('choices k1 k2 k3 bareCost4')
    for name,angle,idx,u,v in [('original',a,1,0,0),('half',8*asinh(y/2),1,0,0),
                                 ('cos1',g,2,1/3,0),('cos3',g,2,0,1/35)]:
        w=(1+u*np.cos(p)+v*np.cos(3*p))/(2*(cosh(angle)-np.cos(idx*p)))
        def coeff(n):
            def f(k):return np.exp(-abs(k)*angle/idx) if k%idx==0 else 0.
            return f(n)+u*(f(n+1)+f(n-1))/2+v*(f(n+3)+f(n-3))/2
        electric=np.fft.fft(w)/w.sum()
        for j in range(-10,11):
            assert abs(electric[j]-coeff(j))<1e-11
        raw=idx**2/(cosh(angle)-1)+(u+9*v)/(1+u+v)
        assert abs(raw/(1 if name=='original' else 4)-beta)<1e-10
        print(name,fmt(*map(coeff,[1,2,3]),-4*log(coeff(1))))
    inv=2*(cosh(a)-np.cos(p))
    bad=(np.fft.fft(inv)[1]/inv.sum()).real
    assert abs(bad+1/(2*cosh(a)))<1e-11
    print('inverse first and odd-cycle eigenvalues',fmt(bad,bad**3))
    print('winding difference at L4',fmt(4*log(35/(3*r))))
print('axis sign nats',fmt(log(4),log(8)))
# General skew Pfaffian by row/column pivot and Schur complement
def pf(A):
    assert np.linalg.norm(A+A.T)<1e-12
    val=1
    while len(A)>0:
        j=1+np.argmax(abs(A[0,1:]))
        if j!=1:
            A[[1,j]]=A[[j,1]]
            A[:,[1,j]]=A[:,[j,1]]
            val=-val
        a=A[0,1]
        assert abs(a)>1e-12
        val*=a
        u=np.outer(A[0,2:],A[1,2:])
        A=A[2:,2:]-(u-u.T)/a
    return val
I=np.eye(2);Z=np.diag([1.,-1.]);X=I[::-1]
J=np.array([[0,1],[-1,0]])
s=[I,1j*X,1j*Z]
# One spatial point, spin halves each have 2*2 states.
G0=np.kron(Z,np.eye(4))
C=np.kron(J,np.eye(4))
creation=[]
for i in range(4):
    M=np.zeros((16,16))
    for h in range(16):
        if (h>>i)&1==0:M[h|(1<<i),h]=(-1)**((h%2**i).bit_count())
    creation.append(M)
Fsets=[[j for j in range(4) if (h>>j)&1] for h in range(16)]
def gamma(R):
    return np.array([[np.linalg.det(R[np.ix_(a,b)]) if len(a)==len(b) else 0.
                      for b in Fsets] for a in Fsets])
def rot(x):return I*np.cos(x)-J*np.sin(x)
k=5/41
for twist in [False,True]:
    for T in [1,2,3,4]:
        angles=np.random.default_rng(184+T).normal(size=(T,3))
        M=[];D=[]
        for phi in angles:
            U=[rot(2*x) for x in phi]
            if twist:U[0]=U[0]@Z
            B=np.eye(4)-k*sum(np.kron(I,R+R.T) for R in U)
            W=k*sum(np.kron(g,R-R.T) for g,R in zip(s,U))
            D.append(np.block([[B,W],[-W.conj().T,B]]))
            b,E=np.linalg.eigh(B)
            assert min(b)>=11/41-1.e-13
            inv=(E/np.sqrt(b))@E.T
            A=inv@W@inv
            assert np.linalg.norm(A+A.T)<1e-13
            Y=expm(sum(A[i,j]*creation[i]@creation[j] for i,j in combinations(range(4),2)))
            M.append(np.sqrt(np.linalg.det(B))*Y@gamma(np.sqrt(2*k)*inv))
        shift=np.roll(np.eye(T),-1,axis=0);shift[-1]*=-1
        D=block_diag(*D)-k*(np.kron(shift,np.eye(8)-G0)+np.kron(shift.T,np.eye(8)+G0))
        sign0=pf(np.kron(np.eye(T),C))
        ratio=pf(np.kron(np.eye(T),C)@D)/sign0
        assert abs(ratio.imag)<1.e-10 and ratio.real>0
        K=np.eye(16)
        for t in range(T): K=M[(t+1)%T]@M[t].conj().T@K
        assert abs(np.trace(K)-ratio)<1.e-10
        # Sampled kernel Gram test at fixed temporal gauge, spatial weights omitted.
        c=cosh(8*asinh(.10652/2))
        gram=np.prod((c-1)/(c-np.cos(angles[:,None]-angles[None,:])),axis=-1)
        G=np.block([[gram[i,j]*u@v.conj().T for j,v in enumerate(M)] for i,u in enumerate(M)])
        eig=np.linalg.eigvalsh(G)
        assert eig[0]>0
        print('twist',int(twist),'T',T,'trace PfRatio minEigen',fmt(np.trace(K).real,ratio.real,eig[0]))
