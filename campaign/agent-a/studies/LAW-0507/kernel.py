"""Axial projected overlap on a period-two critical compact gauge field."""
import numpy as np
from math import pi, sqrt
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
g=[np.kron(X,a) for a in [X,Y,Z]]+[np.kron(Y,np.eye(2))]
G1,G2,G3,G4=[np.kron(np.eye(2),a) for a in g]
G5=G1@G2@G3@G4
U=np.kron(X,np.eye(4))
V=np.kron(Z,np.eye(4))
I=np.eye(8)
def odd(k,c,s,rho,b0=None):
    # Trace compressed on the right critical projector at the same rho.
    if b0 is None: b0=(2-rho)/2
    s0=sqrt(1-b0*b0)
    b=2-rho-c+2*np.sin(k/2)**2
    R=np.hypot(b,s)
    u=(b*b0+s*s0)/R
    return np.sin(k)*((1+u)/np.hypot(R-1,np.sin(k))+(1-u)/np.hypot(R+1,np.sin(k)))/2

for rho in [.5,1.,1.5]:
    c=(2-rho)/2
    s=sqrt(1-c*c)
    A=c*I-U+1j*s*G2@V
    M=c*U+1j*s*G2@U@V
    P=(I+M)/2
    assert np.linalg.norm(P@P-P)<1e-12 and np.linalg.norm(A@P)<1e-12
    assert np.linalg.matrix_rank(A,tol=1e-11)==4
    for L in [8,32,128,512]:
        for k in [pi/L,-pi/L,.7,2.8]:
            B=A+(1-np.cos(k))*I+1j*np.sin(k)*G3
            H=G5@B
            assert np.allclose(H,H.conj().T)
            e,z=np.linalg.eigh(H)
            D=I+G5@(z*np.sign(e))@z.conj().T
            trace=np.trace(P@G3@D)/(4j)
            assert abs(trace-odd(k,c,s,rho))<1e-11
            assert min(abs(e))>=abs(np.sin(k))-1e-12
        jump=2*odd(pi/L,c,s,rho)
        print('rho %.1f AP length %d compressed jump %.9g derivative lower %.8g'%(rho,L,jump,jump*L/(2*pi)))
    N=2**17
    k=(np.arange(N)+.5)*(2*pi/N)-pi
    for n in [8,32,128,512]:
        amp=np.mean(np.sin(n*k)*odd(k,c,s,rho))
        print('rho %.1f projected separation %d pi*n*amplitude %.10g'%(rho,n,pi*n*amp))
        if n==512: assert abs(pi*n*amp-1)<1.e-4
# Smooth control at rho=1 in the uniform (X=+1) subspace has odd trace sin(k).
assert np.max(abs(odd(k,1.,0.,1.,b0=1.)-np.sin(k)))<1e-12
print('48 eigensystem comparisons and smooth-field control passed')
