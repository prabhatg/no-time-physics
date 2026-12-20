"""Run with python -B gauge.py > gauge.log, in this directory."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import numpy as np
from scipy.special import roots_legendre, j0

I=np.eye(2,dtype=complex)
X=I[::-1]
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
path=['straight','uv','vu']
sign=[0,1,-1]

def W(group,u,a,b):
    # End point u, displacements a,b. Output [edge,path,2,2].
    if group=='U1':
        phase=np.array([u-a/2,u,u-a]).T*(4j*b[:,None])
        return np.exp(phase)[...,None,None]*I
    h=np.hypot(a,b)
    sa,sb,ca,cb=[f(x)[:,None,None] for f in (np.sin,np.cos) for x in (a,b)]
    straight=np.cos(h)[:,None,None]*I+1j*np.sinc(h/np.pi)[:,None,None]*(
        a[:,None,None]*X+b[:,None,None]*Y)
    avg=ca*cb*I+1j*sa*cb*X+1j*ca*sb*Y
    return np.stack([straight,avg+1j*sa*sb*Z,avg-1j*sa*sb*Z],axis=1)

def shift(group,p):
    return 1j*sign[p]*(2*I if group=='U1' else Z)

def candidate(group,m,p,x,y):
    # First column, ordinary series for analytic characteristic data.
    n=26
    if group=='U1':
        h=np.zeros(n+1,complex)
        h[0]=1
        for k in range(n):
            h[k+1]=-((m+shift(group,p)[0,0])*h[k]+4*h[k-1])/(k+1)**2
        v=np.exp(2j*x*y)*np.polynomial.polynomial.polyval(x*y,h)
        return v[:,None]*I[0]
    c=np.zeros((n+1,n+1,2),complex)
    c[0,0]=I[0]
    for i in range(n+1):
        for j in range(n+1):
            if i: c[i,j]+=1j*(X@c[i-1,j])/i
            if j: c[i,j]+=1j*(Y@c[i,j-1])/j
            if i*j: c[i,j]-=(m*I+shift(group,p))@c[i-1,j-1]/(i*j)
    ex=np.arange(n+1)[:,None]
    xx,yy=x**ex,y**ex
    return np.stack([np.sum((c[:,:,d]@yy)*xx,axis=0) for d in range(2)],axis=-1)

def endpoint(group,m,p):
    return candidate(group,m,p,np.ones(1),np.ones(1))[0]

def gauss(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2

def check_analytic(group,m,p):
    # Integral equation with known boundary transports, checked by independent quadrature.
    x,w=gauss(30)
    one,zero=np.ones_like(x),np.zeros_like(x)
    A,B=(0*I,0*I) if group=='U1' else (X,Y)
    gx=(np.cos(x)[:,None]*I[0]+1j*np.sin(x)[:,None]*X[:,0]) if group=='SU2' else one[:,None]*I[0]
    gy=(np.cos(x)[:,None]*I[0]+1j*np.sin(x)[:,None]*Y[:,0]) if group=='SU2' else one[:,None]*I[0]
    assert np.max(abs(candidate(group,m,p,x,zero)-gx))<1e-12
    assert np.max(abs(candidate(group,m,p,zero,x)-gy))<1e-12
    f=endpoint(group,m,p)
    u,v=np.meshgrid(x,x)
    g=candidate(group,m,p,u.ravel(),v.ravel())
    integ=(np.outer(w,w).ravel()@g)
    # U(1) integral of i4u g_u gives i4 times edge minus area.
    ans=(2*np.cos(1)*I+1j*np.sin(1)*(X+Y)-I)[:,0] if group=='SU2' else I[0].copy()
    if group=='SU2':
        ans+=1j*A@(w@(candidate(group,m,p,x,one)-gx))
        ans+=1j*B@(w@(candidate(group,m,p,one,x)-gy))
    else:
        ans+=4j*(w@candidate(group,m,p,one,x)-integ)+2j*integ
    ans-=(m*I+shift(group,p))@integ
    if not m:
        if group=='U1':
            expected=[np.exp(2j)*j0(2),1,np.exp(4j)][p]*I[0]
            assert np.linalg.norm(f-expected)<1e-12
        elif p:
            ex,ey=(np.cos(1)*I+1j*np.sin(1)*a for a in (X,Y))
            expected=(ex@ey if p==1 else ey@ex)[:,0]
            assert np.linalg.norm(f-expected)<1e-12
    print(group,m,path[p],np.round(f,7),'integrated residual %.3g'%np.linalg.norm(f-ans))
    assert np.linalg.norm(f-ans)<1e-11

def rule(r,n):
    x,w=gauss(n)
    edges=sorted(set([0,1,min(1,64/r)]+[2**k/r for k in range(int(np.log2(r))+1)]))
    aa=[]; bb=[]; ww=[]
    for l,h in zip(edges,edges[1:]):
        a=l+(h-l)*x
        bmax=np.minimum(1,64/(r*a))
        aa.append(np.repeat(a,n))
        bb.append(np.outer(bmax,x).ravel())
        ww.append((h-l)*np.outer(w*bmax,w).ravel())
    a,b,w=map(np.concatenate,(aa,bb,ww))
    t=r*a*b
    return a,b,w*np.exp(-t)*(1-2*t+t**2/2)

def mean_action(group,m,r,n):
    a,b,w=rule(r,n)
    U=W(group,np.ones_like(a),a,b)
    def act(g,f):
        return (r+m)*f-2*r**2*np.einsum('i,ipjk,ik->pj',w,U,g,optimize=True)
    J=[]
    for p in range(3):
        f=endpoint(group,m,p)
        v=act(candidate(group,m,p,1-a,1-b),f)
        J.append(v[p])
        if p==0: wrong=[v[q]-v[0]-shift(group,q)@f for q in (1,2)]
    const=act(np.broadcast_to(I[0],(len(a),2)),I[0])
    return np.array(J+wrong+[const[p]-((m-(2j if group=='U1' else 0))*I+shift(group,p))[:,0] for p in range(3)])

def continuum():
    print('Group m2 path endpoint and integrated PDE check')
    for group in ('U1','SU2'):
        for m in (0,1):
            for p in range(3): check_analytic(group,m,p)
    print('Norms at group m2 r: three residuals, two wrong-path shift errors, three constant-section errors')
    for group in ('U1','SU2'):
        for m in (0,1):
            for r in [16,256,4096,65536]:
                J=mean_action(group,m,r,32)
                norms=np.linalg.norm(J,axis=-1)
                if r==16: initial=norms.copy()
                print(group,m,r,' '.join('%.6g'%x for x in norms))
            delta=np.max(np.linalg.norm(mean_action(group,m,r,64)-J,axis=1))
            print('largest quadrature change %.4g'%delta,'below .05',np.all(norms<.05),
                  'residuals decreased',np.all(norms[:3]<initial[:3]))
            assert delta<1e-5

def regression(group,u,v,rows,cols,weight,check):
    N=len(u)
    n=N-2
    r=n**.25
    shifts=np.array([0.,1.])/r
    b=(r/n)*(1+shifts)
    U=W(group,u[rows],u[rows]-u[cols],v[rows]-v[cols])
    if check:
        rng=np.random.default_rng(340920+n)
        s,t=rng.random((2,N))*5
        if group=='SU2':
            rot=lambda x,A: np.cos(x)[:,None,None]*I+1j*np.sin(x)[:,None,None]*A
            Q=rot(s,X)@rot(t,Y)
        else:
            Q=np.exp(1j*s)[:,None,None]*I
        Qi=Q.conj().transpose(0,2,1)
    ptr=np.cumsum(np.bincount(rows,minlength=N))
    def solve(U,start=0,init=I[0]):
        V=np.zeros((N,U.shape[1],2,2),complex)
        V[start]=init
        for i in range(start+1,N):
            k=slice(ptr[i-1],ptr[i])
            V[i]=np.einsum('j,jpab,jpmb->pma',weight[k],U[k],V[cols[k]])/(1+shifts[:,None])
        return V/b[:,None]
    out=solve(U)
    if check:
        def error(V0,V1):
            return np.max(abs(V1-np.einsum('iab,ipmb->ipma',Q,V0)))
        transform=Q[rows,None]@U@Qi[cols,None]
        cov=error(out,solve(transform,0,Q[0,:,0]))
        del transform
        trivial=np.broadcast_to(I,(len(rows),1,2,2))
        pure=error(solve(trivial),solve((Q[rows]@Qi[cols])[:,None],0,Q[0,:,0]))
        ix=N//2
        silence=np.max(abs(solve(U,ix)[(u<u[ix])|(v<v[ix])]))
        print(group,n,'covariance pure silence','%.5g %.5g %.5g'%(cov,pure,silence))
        assert max(cov,pure)<1e-9 and silence==0
    return out[-1]

def finite():
    rng=np.random.default_rng(34091)
    sizes=[64,128,256,512,1024]
    groups=['U1','SU2']
    err=np.zeros((len(sizes),12,2,3,2))
    target=np.array([[[endpoint(g,m,p) for m in (0,1)] for p in range(3)] for g in groups])
    with open('gauge.dat','w') as raw:
        print('# n trial group path m2 Re1 Im1 Re2 Im2 error',file=raw)
        for h,n in enumerate(sizes):
            eps=n**(-.75)
            q=1-eps
            for d in range(12):
                z=rng.random((n,2))
                u,v=np.vstack([[0.,0.],z[np.argsort(z[:,0])],[1.,1.]]).T
                L=np.tril(v[:,None]>v[None,:],-1).astype(float)
                rows,cols=np.nonzero(L)
                k=np.rint((L@L)[rows,cols])
                w=2*eps*q**k*(1-2*k*eps/q+.5*k*(k-1)*(eps/q)**2)
                for a,g in enumerate(groups):
                    out=regression(g,u,v,rows,cols,w,d==0)
                    err[h,d,a]=np.linalg.norm(out-target[a],axis=-1)
                    for p in range(3):
                        for m in range(2):
                            print(n,d,g,path[p],m,*('%.10g'%x for x in
                                (*out[p,m].view(float),err[h,d,a,p,m])),file=raw)
    print('Mean absolute error (SE) by group path m2 and n =',sizes,' | decreased? misses .05?')
    avg=err.mean(axis=1)
    se=err.std(axis=1,ddof=1)/np.sqrt(12)
    for a,g in enumerate(groups):
        for p in range(3):
            for m in range(2):
                x=avg[:,a,p,m]
                print(g,path[p],m,*('%.5f(%.5f)'%v for v in zip(x,se[:,a,p,m])),x[-1]<x[0],x[-1]>.05)
    print('n=1024 paired error difference broken minus straight (SE)')
    for a,g in enumerate(groups):
        for p in [1,2]:
            for m in range(2):
                dif=err[-1,:,a,p,m]-err[-1,:,a,0,m]
                print(g,path[p],m,'%.6f(%.6f)'%(dif.mean(),dif.std(ddof=1)/np.sqrt(12)))

if __name__=='__main__':
    continuum()
    finite()
