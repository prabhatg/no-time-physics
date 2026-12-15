"""Full determinant Hessian in a fixed, quantized magnetic background."""
import numpy as np
from math import pi,cos
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
I=np.eye(4)
gx,gz,gt=[np.kron(X,g) for g in (X,Y,Z)]
gy=np.kron(Z,np.eye(2))
m=.1
b=np.cosh(8*np.arcsinh(.10652/2))
def links(L,F):
    x,y=np.indices((L,L)).reshape(2,-1)
    phi=2*pi*F/L**2
    ux=np.exp(-1j*phi*L*y*(x==L-1))
    uy=np.exp(1j*phi*x)
    dx=((x+1)%L)*L+y
    dy=x*L+(y+1)%L
    assert max(abs(ux*uy[dx]*ux[dy].conj()*uy.conj()-np.exp(1j*phi)))<1e-12
    return x,ux,uy,dx,dy
def op(L,F,pz,pt,eps=0):
    x,ux,uy,dx,dy=links(L,F)
    uy*=np.exp(1j*eps*np.cos(2*pi*x/L))
    D=(4+m-cos(pz)-cos(pt))*I+1j*(np.sin(pz)*gz+np.sin(pt)*gt)
    M=np.kron(np.eye(L**2),D)
    for g,u,d in [(gx,ux,dx),(gy,uy,dy)]:
        i=np.arange(L**2)
        a=(4*i[:,None,None]+np.arange(4)[None,:,None])
        c=(4*d[:,None,None]+np.arange(4))
        M[a,c]-=u[:,None,None]*(I-g)/2
        M[c,a]-=u[:,None,None].conj()*(I+g.T)/2
    # Vertex dD/dA_y is a weighted permutation.
    ids=4*np.arange(L**2)[:,None]
    rows=np.zeros(len(M),dtype=int)
    weight=np.zeros(len(M),dtype=complex)
    for j in range(4):
        a=ids[:,0]+j;c=ids[dy,0]+j
        if j<2:rows[a]=c;weight[a]=1j*uy.conj()
        else:rows[c]=a;weight[c]=-1j*uy
    return M,rows,weight
def block(L,F,pz,pt):
    D,r,w=op(L,F,pz,pt)
    S=np.linalg.inv(D)
    return S[:,r]*w[None,:]
def check():
    L=3;F=1
    pz=.31;pt=.73
    u=np.cos(2*pi*links(L,F)[0]/L)
    V=block(L,F,pz,pt)
    def ln(e):
        D,r,w=op(L,F,pz,pt,e)
        return -np.linalg.slogdet(D)[1]
    D,r,w=op(L,F,pz,pt)
    f=V*np.repeat(u,4)[None,:]
    d2=(f*f.T).sum().real-(np.linalg.inv(D)[np.arange(len(D)),r]*abs(w)*np.repeat(u**2,4)*np.where(np.arange(len(D))%4<2,-1j*w,1j*w)).sum().real
    e=.001
    assert abs(d2-(ln(e)+ln(-e)-2*ln(0))/e**2)<1e-5
def temporal():
    L=3;F=2;size=4*L*L;pz=.73
    nd=size*L
    def ln(e,constant):
        D=np.zeros((nd,nd),dtype=complex)
        for j in range(L):
            S=slice(j*size,(j+1)*size)
            a=(j+1)%L
            T=slice(a*size,(a+1)*size)
            M,r,w=op(L,F,pz,0)
            delta=e*(1 if constant else np.sqrt(2)*np.cos(2*pi*j/L))
            M[r,np.arange(size)]*=np.exp(1j*delta*np.where(np.arange(size)%4<2,-1,1))
            D[S,S]=M+np.eye(size)
            D[S,T]=np.kron(np.eye(L*L),(gt-I)/2)*(1 if a else -1)
            D[T,S]=np.kron(np.eye(L*L),(-gt-I)/2)*(1 if a else -1)
        return -np.linalg.slogdet(D)[1]
    e=.001
    finite=sum(ln(j*e,False)-ln(j*e,True) for j in [-1,1])/e**2
    seq=[block(L,F,pz,(2*t+1)*pi/L) for t in range(L)]
    theory=sum(((seq[t-1]-seq[t])*seq[t].T).real.sum() for t in range(L))
    assert abs(finite-theory)<1e-5
check()
temporal()
print('finite difference checks passed')
def response(L,N,F):
    x=np.repeat(links(L,F)[0],4)
    coeff=np.cos(2*pi*(x[:,None]-x[None,:])/L)-1
    total=np.zeros(3)
    for j in range(N//2+1):
        pz=2*pi*j/N
        vals=np.zeros(3)
        for t in range(L):
            P=block(L,F,pz,(2*t+1)*pi/L)
            if t==0:first=P
            pp=(P*P.T).real
            vals[0]+=(pp*coeff).sum()
            vals[1]-=pp.sum()
            vals[2]+=pp.sum()
            if t:vals[1]+=(P*prev.T).real.sum()
            prev=P
        vals[1]+=(first*prev.T).real.sum()
        total+=vals*(1 if j in [0,N//2] else 2)
    total/=N*L**3*4*np.sin(pi/L)**2
    return total[:2]
print('L Nz F bareX inducedX inducedT bare v corrected v halfX correctedHalfV')
for L,N in [(8,4),(8,8),(12,4),(12,12)]:
    for F in [0,2,5,10,20]:
        p=cos(2*pi*F/L**2)
        a=(b*p-1)/(b-p)**2
        c=1/(b-1)
        i,j=response(L,N,F)
        assert c+j>0
        def slope(y):return np.sqrt(y) if y>=0 else np.nan
        bh=1+(b-1)/4
        q=cos(pi*F/L**2)
        ah=np.nan if F%2 else (bh*q-1)/(4*(bh-q)**2)
        print(L,N,F,*(f'{x:.8f}' for x in [a,i,j,slope(a/c),slope((a+i)/(c+j)),ah,slope((ah+i)/(c+j))]),flush=True)
