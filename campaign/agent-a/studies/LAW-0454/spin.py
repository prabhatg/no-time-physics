"""Moderate-boost matrix checks in Weyl basis. Not a field equation solver."""
import numpy as np
from scipy.linalg import expm, block_diag
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
g=[np.kron(X,I)]+[np.kron(1j*Y,x) for x in (X,Y,Z)]
h=np.kron(-Z,I)
J=np.eye(4)
sign=[1,-1,-1,-1]
rng=np.random.default_rng(454)
err={}
def check(key,v):
    err[key]=max(err.get(key,0),np.abs(v).max())
def boost(x):
    return expm(x*h/2)
for _ in range(64):
    s=rng.uniform(.15,1.5)
    eta,zeta=rng.uniform(-2,2,2)
    q=-s*h@boost(-2*eta)
    K=[1j*a@q for a in g]
    mass=4*s*np.sinh(eta-zeta)
    cont=0
    U=U0=J
    S=boost(eta)
    for i,a in enumerate(g):
        A=K[i]
        check("sharp",g[0]@A.conj().T@g[0]+A)
        B=boost(zeta)@a@boost(-zeta)
        cont+=sign[i]*(B@A+A@B)/(2j)
        for j,b in enumerate(g):
            check("comm",A@K[j]-K[j]@A-s*s*(a@b-b@a))
        t=rng.uniform(-.7,.7)
        R=g[(i+1)%4]@g[(i+2)%4]*.1
        U=expm(t*A+R)@U
        U0=expm(-1j*t*s*a@h+R)@U0
    check('trace',np.trace(U-U0))
    check('similarity',U-S@U0@boost(-eta))
    check('contraction',cont-mass*J)
    check('clock_square',K[0]@K[0]-s*s*J)
    p=rng.normal(size=3)
    H=g[0]@(mass*J+sum(x*a for x,a in zip(p,g[1:])))
    check('shell',H@H-(mass**2+p@p)*J)
    check('unitary',expm(-1j*H).conj().T@expm(-1j*H)-J)
    for i in [0,1]:
        A=np.zeros((5,5))
        A[i,4]=1
        A[4,i]=sign[i]
        t=rng.uniform(.01,.99)
        a=2*s*t
        v=expm(A*a)[:,4]
        check('endpoint',v[4]-(np.cosh(a) if i==0 else np.cos(a)))
        v[4]-=1
        check('chord',v@np.diag(sign+[-1])@v-2*v[4])
    # Hermitian three-flavour left block, reciprocal right block
    u=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    L=s*u@np.diag(np.exp(rng.uniform(-2,2,3)))@u.conj().T
    Q=block_diag(np.kron(I,L),np.kron(I,-s*s*np.linalg.inv(L)))
    a,b=[np.kron(x,np.eye(3)) for x in g[:2]]
    A,B=1j*a@Q,1j*b@Q
    check("flavour",A@B-B@A-s*s*(a@b-b@a))
assert max(err.values())<1e-9
print('64 cases, seed 454. Each maximum absolute residual < 1e-9:',*sorted(err))
for eta in [0,np.log(2)]:
    t=np.pi/4
    D=np.diag([np.exp(-eta/2),np.exp(eta/2)])
    W=D@expm(-1j*t*X)@np.linalg.inv(D)
    M=W@X@np.linalg.inv(W)@X
    print('echo trace/8, max amplitude per pass, no swap',np.trace(M).real/8,np.linalg.norm(W,2)/2,np.trace(W@np.linalg.inv(W)).real/8)
    assert abs(np.trace(M)/8-(1+2*np.sinh(eta)**2*np.sin(t)**2)/4)<1e-12
