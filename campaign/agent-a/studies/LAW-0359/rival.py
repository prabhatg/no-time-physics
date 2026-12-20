"""Independent two-band Hamiltonian and analytic continuation tests."""
import numpy as np
from scipy.linalg import expm
from numpy.linalg import solve, norm
m, M = .0656413936337, 1.25114250128
t = (2-np.array([2*m,m+M,.4]))/2
def band(E,t):
    x = (2-E)/(2*t)
    return x + 1j*np.sqrt(1-x*x+0j) if E <= 2 else x - np.conj(1j*np.sqrt(1-x*x+0j))

def test(J,K,g):
    I = np.eye(len(J))
    def R(j):
        return solve(I - K*j, I)
    def F(j):
        return np.vdot(g, j*(R(j)@g))
    T = R(J)@K
    r = J.imag
    S = I+2j*np.sqrt(r[:,None]*r)*T
    w = r*abs(R(J)@g)**2
    f = F(J)
    assert abs(f.imag-w.sum()) < 1e-10
    assert norm(S.conj().T@S-I)<1e-10
    d = []
    for i in range(2):
        j = J.copy()
        j[i]=j[i].conjugate()
        d.append(abs(f-F(j)))
    a = abs(S.diagonal()[:2])
    h = np.array(d)*a
    return f, w[1]/sum(w[:2]), d[1]/sum(d), h[1]/sum(h), min(a)

E = np.linspace(1.98,2.02,401)
K = np.array([[.17,.42,.85],[.42,-.15,-.12],[.85,-.12,.3]])
g = np.array([1.,.95,.64])
for n in [2,3]:
    values=[]
    for e in E:
        J = band(e,t[:n])
        f,p,u,v,a=test(J,K[:n,:n],g[:n])
        # A third port only loading the doorway contributes additively
        # in the inverse propagator, hence cancels from each cut difference.
        if n==2:
            def inv(z):
                return 2-e-.031*band(e,t[2])-.02*z
            for i in range(2):
                j=J.copy()
                j[i]=j[i].conjugate()
                z=g[:2]@(j*solve(np.eye(2)-K[:2,:2]*j,g[:2]))
                assert abs((inv(z)-inv(f))/.02-(f-z))<1e-12
        values.append([abs(p-u),abs(p-v),a])
    v=np.array(values)
    print('ports',n,'max raw and corrected errors, min elastic modulus',
          *(f'{x:.8f}' for x in [*v.max(axis=0)[:2],v[:,2].min()]))
    assert v[:,1].max()<1e-10
    if n==2: assert v[:,0].max()<1e-10
    else: assert v[:,0].max()>.01

K=np.array([[0.,.9],[.9,0.]])
P=[]
for e in np.r_[E,.5,1.,2.9]:
    J=band(e,t[:2])
    f,p,*_=test(J,K,[1,1j])
    z,q,*_=test(J,K,[1,-1j])
    assert abs(z-f)<1e-10
    if e<1.98 or e>2.02: assert p==q==0
    else: P.append([p,q])
p,q=np.array(P).T
print('phase rivals min plus max minus',f'{min(p):.9f}',f'{max(q):.9f}')
assert min(p)-max(q)>.5

# Finite chains and an explicit six-mode upstream block coupled through X.
n=10
def H(sign):
    A=np.diag(np.r_[np.linspace(2.1,3.1,6),np.full(2*n+1,2.)]).astype(complex)
    A[:6,6]=A[6,:6]=np.arange(1,7)/100
    for j in range(2):
        s=7+n*j
        for i in range(s,s+n-1):
            A[i,i+1]=A[i+1,i]=-t[j]
        A[s,6]=.1*np.sqrt(t[j])*[1,sign*1j][j]
        A[6,s]=A[s,6].conjugate()
    A[7,7+n]=A[7+n,7]=-.9*np.sqrt(t[0]*t[1])
    return A
A,B=H(1),H(-1)
assert np.linalg.eigvalsh(A).min()>0
for z in [0,-2,-4,1.3+.2j,2+.05j]:
    def R(H):
        return np.linalg.inv(H-z*np.eye(len(H)))[:7,:7]
    assert norm(R(A)-R(B))<1e-10
for d in [1.,4.,10.,20.]:
    U,V=[expm(-1j*H*d) for H in (A,B)]
    assert norm(U[:7,:7]-V[:7,:7])<1e-10
    def frac(U):
        return norm(U[7+n:,6])**2/norm(U[7:,6])**2
    print('finite time, conditional LH probabilities',d,f'{frac(U):.8f}',f'{frac(V):.8f}')
print('minimum finite energy',f'{np.linalg.eigvalsh(A).min():.8f}')

D=np.unique(np.r_[np.linspace(0,4,40001),2-2*t[:2],2+2*t[:2],E])
x=1-((D[:,None]-2)/(2*t[:2]))**2
a,b=np.sqrt(np.maximum(x,0)).T
def smooth(x,eps):
    h=np.hypot(x,eps)
    return np.sqrt((np.maximum(x,0)+h)/2)*np.where(x>=0,1,eps/np.sqrt(h*(h-x.clip(max=0))))
for eps in [.01,.0001,1e-8]:
    u,v=smooth(x,eps).T
    assert np.max(abs(v*v-(x[:,1]+np.hypot(x[:,1],eps))/2))<1e-12
    err=.95*np.max(abs(a*v/u-b))
    bound=1.9*np.sqrt(eps/2)
    print('smoothing, max sampled drift, uniform bound',eps,f'{err:.10f}',f'{bound:.10f}')
    assert err<=bound
