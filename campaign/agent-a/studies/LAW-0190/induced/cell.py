"""Reassemble A from all real-space links on one periodic box."""
from acoustic import kernel
import numpy as np
from numpy import cos,sin,pi
def assemble(L,m,q,seed,opt=None):
    N=L**4
    x=np.indices((2*L,)*4).reshape(4,-1)
    b=(x%2).sum(axis=0)
    wt=1.5*2.**b/81
    up=np.stack([np.roll(np.arange(16*N).reshape((2*L,)*4),-1,axis=i).ravel() for i in range(4)])
    dn=up.argsort(axis=1)
    a=np.random.default_rng(seed).normal(size=16*N)
    gauge=a-a[up]
    phase=np.zeros_like(gauge)
    phase[0]=.5*cos((q[0]*x[1]+q[1]*x[2])/2)
    if opt is not None:
        phase[0]*=sum(b*(-1.)**(np.sum(x[[1,2,3]]*((k>>np.arange(3))&1)[:,None],axis=0)) for k,b in enumerate(opt))
    A=np.zeros((16*N,N),complex)
    def f(t,g):
        U=np.exp(1j*(t*phase+g*gauge))
        A[b==0]=np.eye(N)
        for k in range(1,5):
            A[b==k]=0
            for i in range(4):
                j=np.where((b==k)&(x[i]%2==1))[0]
                r=dn[i,j]
                A[j]+=(U[i,j,None]*A[up[i,j]]+U[i,r,None].conj()*A[r])/(2*k)
        H=(1.5+m*m)*np.eye(N)-(A.conj().T*wt)@A
        return 2*np.linalg.slogdet(H)[1]/N
    F0=f(0,0)
    def derivative(h):return 4*(f(h,0)-F0)/h**2
    raw=(4*derivative(.001)-derivative(.002))/3
    assert max(abs(F0-f(0,1)),abs(f(.12,.9)-f(.12,0)))<1e-12
    return raw
def diag(k,m,q):
    x,y,u,v=k
    X=cos(y/2);Y=cos(u/2)
    M=cos((y+q[0])/2);N=cos((u+q[1])/2)
    w=(2+cos(v))/27
    H=lambda a,b:m*m+1.5-.5*w*(2+cos(x))*(1+2*a*a)*(1+2*b*b)
    G=1/H(X,Y)
    verts=[(1.,1.,1.,1.),(2.,X,M,(X+M)/2),(2.,Y,N,(Y+N)/2),(4.,X*Y,M*N,(2*X*Y+M*Y+X*N+2*M*N)/6)]
    V=.25*w*sin(x)*sum(r*(a+b)*f for r,a,b,f in verts)
    C=.5*w*sum(r*(cos(x/2)**2*a*a-sin(x/2)**2*f*f) for r,a,b,f in verts)
    return 2*(G*C).mean(),2*(V**2*G/H(M,N)).mean()
if __name__=='__main__':
    for L in (3,4):
        k=2*pi*np.indices((L,)*4)/L
        for m in (.1,.05):
            for j in (0,1):
                q=2*pi*np.array([1,j])/L
                a,b=diag(k,m,q)
                if j==0:
                    c,d=kernel(k,m,q[0])
                    assert max(abs(a-2*c.mean()),abs(b-2*d.mean()))<1e-10
                score=assemble(L,m,q,190)
                print(L,m,j,'contact %.9f exchange %.9f computed %.9f direct %.9f'%(a,b,a-b,score),flush=True)
                assert np.isclose(a-b,score,rtol=1e-5,atol=1e-8)
