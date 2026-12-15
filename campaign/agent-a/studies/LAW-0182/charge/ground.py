"""One charged transfer on a periodic two-link strip grounded to both sides."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.fft import rfftn,irfftn,next_fast_len
m=.1
a=8*np.arcsinh(m/2)
r=np.exp(-a)
def form(M):
    # C(X,U,V) from four independent spatial powers with one linear relation.
    z=np.arange(-2*M-1,2*M+2)
    x,u,v=np.meshgrid(z,z,z,indexing='ij',sparse=True)
    L=4*M+2
    H=np.zeros((len(z),)*3)
    for t in range(-L,L+1):
        h=r**(abs(t)+abs(t-x)+abs(t-u)+abs(t-x-v))
        H+=h*(1/(1-r**4) if abs(t)==L else 1)
    assert np.max(abs(H-H[::-1].transpose(0,2,1)))<1e-12
    # use circular convolution, pad enough to prevent images
    def kernel(h):
        L=next_fast_len(len(z))
        return rfftn(np.roll(np.pad(h,(0,L-len(z))),-2*M-1,(0,1,2)))
    C=kernel(H)
    # A<-B, support shifts of +1 in u or -1 in v
    J=kernel(np.roll(H,1,axis=1)+np.roll(H,-1,axis=2))
    return C,J
def build(M,q,cost,kernels):
    # q=1 means mobile probe at vertex 0
    z=np.arange(-M,M+1)
    x,u,v=np.meshgrid(z[:len(z)-q],z,z,indexing='ij')
    y=-q-x
    f=q+x-u+v
    h=y+u-v
    assert np.all(f+h==0)
    A=abs(x)+abs(y)+abs(f)+abs(h)+abs(u)+abs(v)
    B=x*x+y*y+f*f+h*h
    root=np.exp(-.5*(a*A+cost*B))
    C,J=kernels
    L=C.shape[0]
    def op(g):
        def apply(w):
            b=root*w.reshape(root.shape)
            t=C*rfftn(b,s=(L,)*3)
            if g:t+=g*J*rfftn(b[::-1].transpose(0,2,1),s=(L,)*3)
            return (root*irfftn(t,s=(L,)*3)[:len(x),:len(z),:len(z)]).ravel()
        return LinearOperator((root.size,)*2,matvec=apply,dtype=float)
    def leading(g):
        T=op(g)
        # avoid exact projection out of possible top states by a deterministic random start
        w=np.random.default_rng(182).standard_normal(root.size)
        assert abs(w@(T@root.ravel())-root.ravel()@(T@w))<1e-9
        l,O=eigsh(T,k=2,which='LA',v0=w,ncv=12,tol=1e-12)
        p=O[:,-1]
        assert np.linalg.norm(T@p-l[-1]*p)<1e-9
        return l[-1],p.reshape(root.shape),T
    return leading
def run(M,cost,kernels):
    vac=build(M,0,cost,kernels)
    charge=build(M,1,cost,kernels)
    l,b,T0=vac(0)
    assert abs(abs(np.sum(b*b[::-1].transpose(0,2,1)))-1)<1.e-10
    # left Wilson insertion at 0 maps e_0 -> e_0-1
    phi=b[1:]
    p0=np.sum(phi*phi)
    phi=phi.ravel()/np.sqrt(p0)
    W=[];E=[];G=[]
    for s in (1,-1,0):
        z,u,T=charge(s/4)
        w=abs(phi@u.ravel())**2
        lag=phi.copy()
        moments=[]
        for t in range(1,7):
            lag=(T@lag)/l
            moments.append(phi@lag)
        W.append(w);E.append(np.log(l/z));G.append(moments)
    G=np.array(G)
    splitting=E[1]-E[0]
    # paths 0->1, either u-1 or v+1 given the pinned ground u
    visibility=np.sum(u[:,1:,1:]*u[:,:-1,:-1])
    print(M,cost,'omitted %.2e'%(0 if abs(1-p0)<1e-12 else 1-p0),'thresholds',*('%.9f'%e for e in E),
          'residues',*('%.8f'%w for w in W),'paths %.8f'%visibility)
    print(' lag1-3',' '.join('%.8f'%v for v in G[:,:3].ravel()))
    print(' timescale %.8f lower P %.8f'%(np.pi/splitting,max(W[0]+W[1]-1,0)**2))
    assert splitting>0 and 0<visibility<1
    if M==10:
        for kind,rho in [("sharp",0),("pinned",visibility),("corrected",1)]:
            print(" arms",kind,*("%.8f"%((1+s*rho)/4) for s in (1,-1,-1,1)))
        for t in [0,1,2,3,6]:
            A,B=G[:2,t-1] if t else (1.,1.)
            print(' t',t,'spectral table',*('%.8f'%(x/4) for x in (A,B,B,A)),
                  'unread %.8f'%((A+B)/2))
for M in [2,4,6,8,10]:
    kernels=form(M)
    for cost in [0,.25]:run(M,cost,kernels)
