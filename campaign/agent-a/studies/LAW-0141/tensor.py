"""Check unexpanded ten-index vertices, Gaussian covariance and Clifford traces
against the proper-time series at fixed Schwinger lengths. No integration here."""
import numpy as np
import sympy as S
from scipy.linalg import expm
from itertools import combinations,product
from functools import reduce
import heat as h
E=np.zeros((10,10),complex)
E[0,1]=1j;E[1,0]=-1j
I=np.eye(10)
R=np.diag([1.]*6+[-1.]*4)
V=(I+R)/2;H=I-V
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1]);Y=-1j*Z@X
gm=np.array([reduce(np.kron,[Z]*i+[p]+[np.eye(2)]*(4-i)) for i in range(5) for p in (X,Y)])
chir=(np.eye(32)+reduce(np.kron,[Z]*5))/2
twist=reduce(np.matmul,gm[6:10])
J=1j*gm[0]@gm[1]
def dot(a,b):return np.sum(a*b)
def direct(s,z,y,B,kind):
    w=B*z*s
    d=np.zeros((3,10));d[:,4]=z
    if kind!='37':d[:,6]=np.sqrt(y)*np.array([1,-1,0])
    G=[expm(-2*u*E) for u in w]
    orb=lambda x:x/np.sinh(x) if x else 1.
    O=np.prod([orb(x) for x in w])
    L=[]
    for i in range(3):
        l=I[:4,:4].copy()/s[i]
        if w[i]:l[0,0]=l[1,1]=B*z[i]/np.tanh(w[i])
        L.append(l)
    A=np.linalg.inv(sum(L))
    O*=np.sqrt(np.linalg.det(A))*sum(1/s)**2
    cov=np.zeros((3,3,10,10),complex)
    for i,j in product(range(3),repeat=2):
        cov[i,j]=np.outer(d[i],d[j])
        l=L[i]-z[i]*B*E[:4,:4];r=L[j]-z[j]*B*E[:4,:4]
        cov[i,j,:4,:4]+=((l if i==j else 0)-l@A@r)/2
    assert np.max(abs(cov.sum(axis=0)))<1e-12
    T=G.copy()
    if kind=='twist':T[2]=G[2]@R
    elif kind=='37':T=[H,H,V@G[2]]
    # Yang-Mills vertex with coefficients of the three independent incoming momenta.
    vertex=np.zeros((3,10,10,10,10))
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        e=np.einsum('ij,kl->ijkl',I,I).transpose(np.argsort([j,k,i,3]))
        vertex[j]+=e;vertex[k]-=e
    A3=-.5*np.einsum('iABCM,AD,BE,CF,jDEFN,ijMN->',vertex,*T,vertex,cov,optimize=True)
    if kind=='37':A3-=6*y
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        if kind!='37':A3-=dot(cov[i,j],T[k])
        # Both orientations are included in the prefactor.
        if kind=='twist' and k!=2:
            ins=twist
        elif kind=='37':
            ins=(np.eye(32)+(-1 if i!=2 else 1)*twist)/2
        else:ins=np.eye(32)
        P=expm(-w[i]*J);Q=expm(w[j]*J)
        F=0j
        for l,m in zip(*np.nonzero(cov[i,j])):
            M=gm[l]@P
            for a,b in zip(*np.nonzero(T[k])):
                F+=cov[i,j,l,m]*T[k][a,b]*np.trace(chir@ins@gm[a]@M@gm[b]@gm[m]@Q)
        A3-=F/2
    quart=[]
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        if kind=='37' and k==2: continue
        P,Q=T[i],T[j]
        if kind=='twist' and k==2:P,Q=R@P,R@Q
        tr=np.trace(P)*np.trace(Q)-np.trace(P@Q)
        if kind!='37':tr+=dot(G[i],G[j])-np.trace(G[i]@G[j])
        quart.append(.5*tr*orb(w[i])*orb(w[j]))
    return np.array([A3*O,*quart])
# Use three successively halved fields to resolve the first omitted B^6 term.
times=np.array([.72,1.13,.49])
for label,z0 in [('parent',[1,1,-2]),('twist',[1,1,-2]),('twist',[1,-1,0]),('37',[1,0,-1])]:
    zz=list(map(S.Integer,z0))
    nd=[S.sqrt(h.y),-S.sqrt(h.y),0] if label!='37' else [0]*3
    sun,pin=h.kernel(zz,zz,nd,label=='37',label=='parent')
    params={h.e:0,h.y:.31,h.a:times[0],h.b:times[1],h.c:times[2],
        h.U:sum(a*b for a,b in combinations(times,2))}
    co=np.array([[float(S.sympify(f).subs(params)) for f in row] for row in [sun]+[v for _,v in pin]])
    errors=[]
    for B in [.04,.02,.01]:
        raw=direct(times,np.array(z0),.31,B,label)
        error=max(abs(raw-co@np.array([1,B*B,B**4])))
        errors.append(error)
    print(label,z0,'absolute errors',*['%.2e'%u for u in errors],flush=True)
    assert errors[0]>45*errors[1] and errors[1]>45*errors[2] and errors[2]<1e-8
