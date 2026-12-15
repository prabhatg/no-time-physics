import numpy as np
from scipy.linalg import block_diag
from math import pi, sqrt, log
from itertools import product
J=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
def generators(d):
    eye=np.eye(d)
    for a in range(1,d):
        for b in range(a):
            M=np.outer(eye[a],eye[b])
            yield (M+M.T)/2
            yield 1j*(M-M.T)/2
        yield np.diag([1]*a+[-a]+[0]*(d-a-1))/sqrt(2*a*(a+1))
T=list(generators(3))
def comm(A,B):return A@B-B@A
def adj(U):
    return np.real(np.array([[2*np.trace(a@U@b@U.conj().T) for b in T] for a in T]))
assert np.allclose(adj(np.eye(3)),np.eye(8))
F=np.array([[[-2j*np.trace(comm(a,b)@c) for c in T] for b in T] for a in T]).real
A=-1j*F
for i,j in product(range(8),repeat=2):
    assert abs(np.trace(T[i]@T[j])-.5*(i==j))<1e-12
    assert np.max(abs(comm(A[i],A[j])-1j*sum(F[i,j,k]*A[k] for k in range(8))))<1e-12
assert np.allclose(sum(a@a for a in A),3*np.eye(8))
print('64 trace tests, 64 adjoint brackets, C_A=3 passed')
# m-dependent uniform current response. Integrands even under k_i reversal.
def evaluate(L,m,wil):
    k=2*pi*(np.arange(L//2)+.5)/L
    C=np.cos(k)
    S=np.sin(k)**2
    M=2-C[:,None]-C[None,:]
    R=S[:,None]+S[None,:]
    inertia=ward=0.
    for c,s in zip(C,S):
        z=m+(1-c+M if wil else 0)
        E2=R+s+z*z
        E=np.sqrt(E2)
        d1=(1 if wil else c*c)-s*(c+(z if wil else 0))**2/E2
        d2=-s+(z*c if wil else 0)
        inertia+=np.sum(d1/(4*E2*E))
        ward+=np.sum(-(d1+d2)/E)
    norm=(2 if wil else .5)*.5/(L//2)**3
    return inertia*norm,ward*norm
for wil in (True,False):
    print('Wilson' if wil else 'staggered','L m I_color K_color')
    last=0
    for m in (.4,.2,.1,.05):
        for L in (32,64,128,256):
            h,g=evaluate(L,m,wil)
            print(L,m,'%.10f %.10f'%(h,g if abs(g)>5e-11 else 0))
            if L==128:coarse=h
        assert h>last
        if m==.1: assert abs(g)<1e-5 and abs(coarse/h-1)<.001
        if last: print('slope %.10f target %.10f'%((h-last)/log(2),(1 if wil else 2)/(12*pi*pi)))
        last=h
axes=[np.kron(X,t) for t in [X,Y,Z]]
beta=np.kron(Z,J)
sites=list(product(range(2),repeat=3))
def H(wil,links):
    d=4 if wil else 1
    M=np.zeros((8*d*3,8*d*3),complex)
    def loc(r):return slice(3*d*r,3*d*(r+1))
    for r,v in enumerate(sites):
        a=loc(r)
        M[a,a]=np.kron(3.1*beta if wil else [[.1*(-1)**sum(v)]],np.eye(3))
        for i in range(3):
            t=list(v)
            t[i]^=1
            b=loc(sites.index(tuple(t)))
            hop=.5*(1j*axes[i]-beta) if wil else np.array([[.5j*(-1)**sum(v[:i])]])
            M[b,a]+=np.kron(hop,links[r,i])
            M[a,b]+=np.kron(hop,links[r,i]).conj().T
    return M
rng=np.random.default_rng(180394)
def random():
    q=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    q[:,0]/=np.linalg.det(q)
    return q
g=[random() for i in sites]
U=np.eye(3)
for name,x,y in [('identity',U,U),('Pauli',block_diag(1j*X,1),block_diag(1j*Y,1)),('center',np.diag(np.exp(2j*pi*np.arange(3)/3)),np.roll(U,1,axis=0))]:
    W=y.conj().T@x.conj().T@y@x
    for t in (x,y):assert abs(np.linalg.det(t)-1)<1e-12
    adjW=adj(y).T@adj(x).T@adj(y)@adj(x)
    assert np.max(abs(adjW-adj(W)))<1e-12
    assert abs(np.trace(adjW)-(abs(np.trace(W))**2-1))<1e-12
    print(name,'F %.9f%+.9fi adj %.9f'%(np.trace(W).real/3,np.trace(W).imag/3,np.trace(adjW)/8))
    links={(r,i):a for r in range(8) for i,a in enumerate([x,y,U])}
    trans={}
    for (r,i),a in links.items():
        t=list(sites[r])
        t[i]^=1
        trans[r,i]=g[sites.index(tuple(t))]@a@g[r].conj().T
    if name=='identity':zero={}
    for wil in (True,False):
        h=H(wil,links)
        D=block_diag(*[np.kron(np.eye(4 if wil else 1),q) for q in g])
        v=H(wil,trans)
        assert np.max(abs(v-D@h@D.conj().T))<1e-10
        E=np.linalg.eigvalsh(h)
        assert max(abs(np.linalg.eigvalsh(v)-E))<1e-10
        assert E[len(E)//2-1]<0<E[len(E)//2]
        ground=sum(E[:len(E)//2])/8
        if name=='identity':zero[wil]=ground
        elif name=='Pauli':assert abs(ground-zero[wil])>1e-5
        print('Wilson' if wil else 'staggered','sea/cell %.9f change %.9f'%(ground,ground-zero[wil]))
