"""LAW-0511. Static square, transverse response and electric polarization, M=1."""
import numpy as np
from math import pi
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
eye=np.eye
kron=np.kron
beta=kron(Z,eye(2))
alpha=[kron(X,a) for a in (X,Y,Z)]
flip=np.zeros((5,5))
flip[3,4]=flip[4,3]=1
Q=kron(beta,flip)
A=np.stack([kron(a,np.diag([0.,0.,0.,0.,1.])) for a in alpha])
D=-Q+0.5j*A
def onsite(r):
    B=np.diag([.5,1.,1.,1.,1.])
    for j in range(4 if model=="A" else 3):
        B[j,j+1]=B[j+1,j]=-r
    return kron(beta,B)+(3*r*G if model=="B" else 0)
# Column momentum wavefunction exp(+ikx), matrix element D from x to x+1.
def ring(r,phi):
    H=kron(eye(4),onsite(r)).astype(complex)
    for j,d in enumerate([D[0],D[1],D[0].conj().T,D[1].conj().T]):
        x=slice(20*j,20*j+20)
        y=slice(20*((j+1)%4),20*((j+1)%4)+20)
        H[y,x]=r*np.exp(1j*phi/4)*d
        H[x,y]=H[y,x].T.conj()
    e=np.linalg.eigvalsh(H)
    assert np.max(abs(e+e[::-1]))<1.e-12 and e[40]>.44
    return e[:40].sum()
def rings():
  for r in [.01,.025,.05]:
    e0,e1,e2,e3=[ring(r,p) for p in [0,pi/2,pi,-pi/2]]
    assert abs(e3-e1)<1.e-12
    K=(e2-e0)/2
    # At .01 in A, extracting K subtracts close levels. Round its ratios.
    fmt='K %.6g K/lead %.6f half-flux/lead %.6f'
    if model=='A' and r==.01: fmt='K %.6g K/lead %.3f half-flux/lead %.3f'
    print('square r',r,fmt%(K,K/lead/r**4,(e1-e0)/lead/r**4))
    assert abs(K/lead/r**4-1)<.5
# Explicit spin/orbital trace sum for a clockwise square
def square():
    V=[D[0],D[1],D[0].conj().T,D[1].conj().T]
    L=-2*kron(eye(4),flip) if model=="A" else np.zeros_like(Q)
    c=np.trace(V[0]@V[1]@V[2]@V[3])/16
    c-=3*np.trace(L@L@V[2]@V[3])/32
    c+=5*np.trace(L@L@L@L)/256
    assert c==-lead/8
    print('square one root',c.real,'all roots',8*c.real)
def adj(x):
    return np.swapaxes(x.conj(),-1,-2)
def response(r,n):
    # k_x fixed per slice, q along y. Charge magnitude one, Kubo kernel.
    p=2*pi*np.arange(n)/n
    y,z=np.meshgrid(p,p,indexing='ij')
    R=np.zeros(6)
    gap=1.
    Xop=Q if model=="A" else G/2
    for x in p:
        H=onsite(r)-2*r*(np.cos(x)+np.cos(y)+np.cos(z))[...,None,None]*Xop
        H=H+r*(np.sin(x)*A[0]+np.sin(y)[...,None,None]*A[1]+np.sin(z)[...,None,None]*A[2])
        e,U=np.linalg.eigh(H)
        gap=min(gap,e[...,10].min())
        J=r*(2*np.sin(x)*Xop+np.cos(x)*A[0])
        W=r*(2*np.cos(x)*Xop-np.sin(x)*A[0])
        M=U[...,:10]
        R[0]+=np.sum((W@M)*M.conj()).real
        for i in range(4):
            target=np.roll(U[...,10:],-i,axis=0)
            de=np.roll(e[...,10:],-i,axis=0)[...,None,:]-e[...,:10,None]
            weight=abs(adj(M)@J@target)**2
            R[2+i]+=2*np.sum(weight/de)
            if i==0:
                R[1]+=2*np.sum(weight/de**3)
    R/=n**3
    assert abs(R[0]-R[2])<1.e-10 and gap>.44
    k2=(2*np.sin(p[1:4]/2))**2
    C=(R[2]-R[3:])/k2
    K=sum(C[i]*np.prod([k2[j]/(k2[j]-k2[i]) for j in range(3) if j!=i]) for i in range(3))
    print('grid',n,'r',r,'gap %.8f D/r2 %.8f electric/lead %.8f'%(gap,R[0]/r**2,R[1]/elec/r**2))
    print('  K(q)/lead %.8f %.8f %.8f extrap %.8f rival %.8f'%(*list(C/lead/r**4),K/lead/r**4,(K+4*(r**2/16)*R[0])/lead/r**4))
    assert K>0 and R[1]>0


# Independent small-r coefficients through length eight. Paths never need
# orbital 0, which would require six onsite steps in addition to a square.
def walks(limit=8):
    dirs=[tuple(v) for v in np.eye(3,dtype=int)]
    zero=(0,0,0)
    V0=(onsite(1.)-onsite(0.))
    keep=np.array([i for i in range(20) if i%5!=0])
    V={zero:V0}
    for i,direction in enumerate(dirs):
        V[direction]=D[i]
        V[tuple(-x for x in direction)]=adj(D[i])
    V={k:v[np.ix_(keep,keep)] for k,v in V.items()}
    b=kron(beta,eye(4))
    L={k:b@v+v@b for k,v in V.items()}
    def add(target,before,W,n):
        for u,H in W.items():
            for d,f in before.items():
                k=tuple(i+j for i,j in zip(d,u))
                if sum(map(abs,k))>limit-n: continue
                z=H@f
                a=d[0]*u[1]
                if a:
                    z[2]+=2*a*z[1]+a*a*z[0]
                    z[1]+=a*z[0]
                if k in target:target[k]+=z
                else:target[k]=z
    E={0:{zero:np.stack([eye(16),np.zeros((16,16)),np.zeros((16,16))]).astype(complex)}}
    ans=np.zeros(limit+1)
    c=1.
    for j in range(1,limit+1):
        T={}
        for n,G in E.items():
            if n+1<=limit:
                add(T.setdefault(n+1,{}),G,L,n+1)
            if n+2<=limit:
                temp={}
                add(temp,G,V,n+1)
                add(T.setdefault(n+2,{}),temp,V,n+2)
        E=T
        c*=((.5-(j-1))/j)
        for n,G in E.items():
            if zero in G:
                a=G[zero][2].trace()
                assert a.imag==0
                ans[n]+=.5*c*a.real
    print('bulk area coefficients',*ans)
    assert ans[4]==lead and np.all(ans[1::2]==0)
    for r in [.01,.025,.05]:
        print('r',r,'through-eight/lead %.8f'%(sum(c*r**n for n,c in enumerate(ans))/lead/r**4))
for model in ("A","B"):
    print("model",model)
    if model=="A":
        lead,elec=.125,.25
    else:
        S=flip.copy()
        S[4,4]=1.
        G=kron(kron(Y,eye(2)),S)
        A=np.stack([kron(a,S) for a in alpha])
        D=-G/2+0.5j*A
        lead,elec=1.75,1.5
    square()
    rings()
    walks()
    for r in [.01,.025,.05]:
        for n in (12,18):
            response(r,n)
