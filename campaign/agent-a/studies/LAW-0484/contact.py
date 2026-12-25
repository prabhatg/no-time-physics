"""One-pulse upper bound, six and nine address constructions, label model."""
from math import sqrt, exp
import numpy as np

# Pair order xx, xy, xz, yx,... Use the exchange projector in all nine.
I=np.eye(9)
S=(I+I.reshape(3,3,9).swapaxes(0,1).reshape(9,9))/2
w=np.eye(3).flatten()/sqrt(3)
P=np.outer(w,w)
target=S-2*P
def check(A,B):
    assert np.max(np.abs(A-B))<1e-10
def analyze(V,g,b,d):
    A=np.array(V).T
    check(A@A.conj().T,np.eye(3))
    U=np.stack([np.kron(v,v) for v in V],axis=1)
    C=(U*np.array(g))@U.conj().T
    check(C,b*S+d*P)
    Z=C.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
    check(np.linalg.eigvalsh(Z),sorted([2*b+d/3]+[b/2+d/3]*5+[b/2-d/3]*3))
    leak=np.trace((U*np.square(g))@U.conj().T-C@C).real
    assert leak>=10*d*d/3-1e-10
    print("sites %d b %.7f d %.7f ranks %d %d leakage/6 %.8f"%(
        len(g),b,d,np.linalg.matrix_rank(C),np.linalg.matrix_rank(Z),leak/6))
    T=np.diag(U.conj().T@target@U).real
    assert min(T)>-1e-12 and sum(T)<3+1e-11
    for t in np.linspace(0,2*np.pi,65):
        K=S+(U*(np.exp(-1j*np.array(g)*t)-1))@U.conj().T
        tr=np.trace(target@K)
        check(tr,4+np.dot(T,np.exp(-1j*np.array(g)*t)-1))
        a=np.trace(K.conj().T@K).real
        assert a<=6+1e-10 and (a+abs(tr)**2)/42<=11/21+1e-10

def nine(b,d):
    # Exact frame for 0 <= d/b < 3/2.
    h=2*b+d/3
    a=(1+sqrt(1-2*b/h))/2
    c=-(1+2*d/(3*b))/2
    z=c+1j*sqrt(1-c*c)
    V=[]
    g=[]
    for i in range(3):
        for p,r in [(-c/(1-c),1),(.5/(1-c),z),(.5/(1-c),z.conjugate())]:
            v=np.zeros(3,dtype=complex)
            v[i]=sqrt(p*a)
            v[(i+1)%3]=r*sqrt(p*(1-a))
            V.append(v)
            g.append(h/p)
    analyze(V,g,b,d)
for d in [0,.0107,.25,1,1.49]:
    nine(1,d)
phi=(1+sqrt(5))/2
V=[np.roll([0,1,s*phi],k)/sqrt(2*(1+phi**2)) for k in range(3) for s in [1,-1]]
analyze(V,[10/3]*6,2/3,1)
# Real phase-scattering rival: oriented fixed frame matches a single transition.
# First row of the coordinate transform is the spin quantization axis.
A=np.array([[1,1,1],[1,-1,0],[1,1,-2]])/np.sqrt([[3],[2],[6]])
check(A@A.T,np.eye(3))
U=np.stack([np.kron(v,v) for v in A.T],axis=1)
for t in np.linspace(0,2*np.pi,65):
    K=S+(np.exp(-1j*t)-1)*U@U.T
    R=S+(np.exp(-1j*t)-1)*P
    check(K[:,0],R[:,0])
    check(K@w,R@w)
print("One input copied for all 65 test phases by an anisotropic fixed three-site device")
# Five area choices. Factorization uses a common internal register, same for all species.
x=np.array([-2.,-1.,0.,1.,2.])
delta=x[:,None]-x[None,:]
G=np.exp(-delta**2/8)
L=np.linalg.cholesky(G)
check(L@L.T,G)
K=np.exp(-delta**2/4)
check((L@L.T)**2,K)
print("Gram rank %d minimum eigenvalue %.9f"%(np.linalg.matrix_rank(G),min(np.linalg.eigvalsh(G))))
# Realize weak coincidence by measuring projected same-coordinate density,
# not by a measurement of overlap on one specimen.
for n in [401,801,1601]:
    t=np.linspace(-14,14,n)
    psi=np.exp(-(x[:,None]-t)**2/4)/(2*np.pi)**.25
    check((psi@psi.T)*28/(n-1),G)
    check((psi**2@(psi**2).T)*28/(n-1)*2*np.sqrt(np.pi),K)
print("Gaussian amplitude and independent-packet density overlap: 401/801/1601 points matched")
