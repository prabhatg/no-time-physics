"""One 3x3 vertex grid per trial. Matrix words multiply along the path from left to right."""
import numpy as np
rng=np.random.default_rng(312661)
d=.975;b=.025
I=np.eye(3,dtype=complex)
def dag(M):return M.conj().swapaxes(-1,-2)
def tr(M):return np.trace(M,axis1=-1,axis2=-2)/3
def log(*xs):print(*(format(x,'.10g') if isinstance(x,(float,np.floating)) else x for x in xs))
T=[]
for i,j in [(0,1),(0,2),(1,2)]:
    for z in [1,1j]:
        a=0*I;a[i,j]=z;a[j,i]=np.conj(z);T.append(a)
T=np.array(T+[np.diag([1,-1,0]),np.diag([1,1,-2])/np.sqrt(3)])*np.sqrt(3/16)
assert abs((T@T).sum(0)-I).max()<1e-12
def matrix(v):
    H=(v@T.reshape(8,9)).reshape(*v.shape[:-1],3,3)
    s,q=np.linalg.eigh(H)
    return (q*np.exp(1j*s)[...,None,:])@dag(q)
def path(len1,len2,h,n):
    y=np.exp(-len2/2)
    a=rng.normal(size=(n,3,2,h,8))
    for i in range(1,3):a[:,i]=y*a[:,i-1]+np.sqrt(1-y*y)*a[:,i]
    M=matrix(a*np.sqrt(d*len1/(2*h)))
    while M.shape[-3]>1:M=M[...,::2,:,:]@M[...,1::2,:,:]
    return M[:,:,:,0]
def target(x,y):
    def channel(x,y):
        v=np.exp(-y)
        m=np.exp(-d*x*(1-v))
        return m,m*np.exp(-9*d*x*v/8)
    c,e=channel(x,y);f,g=channel(y,x)
    return np.exp(-b*x*y)*(c*f-8*(c-e)*(f-g)/9)
def row(H,V,i,j,k,l):
    a=H[:,j,i];c=H[:,l,i]
    if k-i==2:a=a@H[:,j,i+1];c=c@H[:,l,i+1]
    p=V[:,k,j];q=V[:,i,j]
    if l-j==2:p=p@V[:,k,j+1];q=q@V[:,i,j+1]
    return a@p@dag(c)@dag(q)
def tests(R,S,h,n):
    H=path(R,S,h,n);V=path(S,R,h,n)
    z=rng.poisson(b*R*S/12,(n,2,2,2))
    Y=np.exp(2j*np.pi/3*(z[:,:,:,0]-z[:,:,:,1]).cumsum(1))
    H[:,1:]*=Y[:,:,:,None,None]
    assert abs(np.linalg.det(H)-1).max()<1e-8 and abs(np.linalg.det(V)-1).max()<1e-8
    Z=row(H,V,0,0,2,2)
    small=[row(H,V,i,j,i+1,j+1) for j in [0,1] for i in [0,1]]
    # First join two neighbors along the horizontal, then stack the two resulting loops.
    def horiz(j):
        g=H[:,j,0]
        return g@small[2*j+1]@dag(g)@small[2*j]
    u=V[:,0,0]
    joined=horiz(0)@u@horiz(1)@dag(u)
    assert abs(joined-Z).max()<1e-8
    G=matrix(rng.normal(size=(n,3,3,8)))
    E=G[:,:,:2]@H@dag(G[:,:,1:])
    G=G.swapaxes(1,2)
    F=G[:,:,:2]@V@dag(G[:,:,1:])
    assert abs(tr(row(E,F,0,0,2,2))-tr(Z)).max()<1e-8
    assert abs(tr(dag(Z))-tr(Z).conj()).max()<1e-8
    assert abs(dag(Z)@Z-I).max()<1e-8
    X=tr(Z);A=tr(small[0]);B=tr(small[-1])
    return np.stack((X.real,X.imag,(9*abs(X)**2-1)/8,((9*X**2-3*X.conj())/6).real,A.real,B.real,A.real*B.real,A.real*X.real),axis=1)
for R,S in [(1,1),(2,.5),(.5,2),(.5,.5)]:
    for h in [8,32]:
        vals=[]
        for batch in range(32):
            v=tests(R,S,h,128);vals.append(v)
            log('batch',R,S,h,batch,*v.sum(0),*(v*v).sum(0))
        a=np.concatenate(vals)
        mean=a.mean(0);se=a.std(0,ddof=1)/np.sqrt(len(a))
        log('summary',R,S,h,target(R,S),*mean,*se)
        assert abs(mean[0]-target(R,S))<6*se[0]+.02/h
