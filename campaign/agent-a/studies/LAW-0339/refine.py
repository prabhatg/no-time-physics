"""Trace-class overlap for limiting causal patches."""
import numpy as np
import mpmath as mp
from math import factorial
from scaling import logz
mp.mp.dps=80
a=-.5+.25j;g=.5-a*a
def coefficients(A,M):
    A=mp.mpf(A)
    c=[mp.mpf(0)]+[A*(-A)**(j-1)*factorial(j+1) for j in range(1,M+1)]
    v=[mp.mpc(0)]
    for j in range(1,M+1):
        v.append(c[j]-a*sum(c[k]*v[j-k] for k in range(1,j)))
    return [complex(x) for x in c],[complex(x) for x in v]
def fit(A,M,m):
    c,v=coefficients(A,M)
    J=np.zeros((m+M,m+M));J[0,0]=.5
    for j in range(1,len(J)):
        J[j,j-1]=.5/np.sqrt(4*j*j-1)
        J[j-1,j]=-J[j,j-1]
    U=np.eye(m+M,m)
    C=np.zeros((m*m,m*m));V=np.zeros_like(C,dtype=complex)
    b=np.array([v[j]/factorial(j-1)**2 for j in range(1,M+1)])
    ix=np.arange(1,M+1);h=ix[:,None]+ix
    tr=np.sum(b[:,None]*b/(h*(h-1))**2)
    for j in range(1,M+1):
        U=J@U;W=np.kron(U[:m],U[:m])
        C+=c[j].real*W;V+=v[j]*W
    X=V.T@V
    s,t=np.linalg.slogdet(np.eye(m*m)+g*X)
    det=s*np.exp(t+g*(tr-np.trace(X)))
    # Separate regularized finite sections. Trace of the causal linear part must be zero.
    lc,T,_=logz_compressed(C)
    z0=np.exp(lc+a*np.trace(C))
    z=det**(-.5)
    if abs(z0+z)<abs(z0-z):z=-z
    return z,det,z0,tr
def logz_compressed(C):
    from scipy.linalg import eigvalsh
    Q=C.T@C;R=np.eye(len(C))+.5*(Q-C-C.T)
    w=eigvalsh((C+C.T)/4,R)
    return -.5*(np.linalg.slogdet(R)[1]+np.log(1+1j*w).sum()),np.trace(Q),w
def main():
    rng=np.random.default_rng(339)
    for n in (3,9,21):
        C=np.tril(rng.random((n,n)),-1);V=C@np.linalg.inv(np.eye(n)+a*C)
        assert abs(np.linalg.det(np.eye(n)+g*V.T@V)*np.exp(2*logz(C)[0])-1)<1.e-9
    for A in [.25,1.,4.]:
        emp={}
        for line in open('scaling.log'):
            t=line.split()
            if t[0] in ('zero','mass') and float(t[1])==A and t[2]=='512':
                emp[t[0]]=complex(float(t[11]),float(t[12]))
        prev=0
        for m in [6,10,14,18,22,26]:
            z,det,z0,tr=fit(A,52,m)
            gap=abs(prev/det-1)
            print('A m re im vis dark relDetChange alternateGap',A,m,'%.10g %.10g %.10g %.10g %.7g %.7g'%(z.real,z.imag,abs(z),(1-z.real)/2,gap,abs(z-z0)))
            prev=det
        z2,_,_,t2=fit(A,38,26)
        print('degreeGap traceGap zeroErr massErr','%.8g %.8g %.8g %.8g'%(abs(z-z2),abs(tr-t2),abs(z-emp['zero']),abs(z-emp['mass'])))
        print('pass',gap<.01,abs(z-emp['zero'])<.01)
if __name__=='__main__':main()
