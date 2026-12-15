import numpy as np
def full(L):
    # Independent direct corner incidence.
    V=L**3
    k=np.indices((L,L,L)).reshape(3,-1).T*2*np.pi/L
    ph=np.exp(1j*k)
    R=np.zeros((V,12,3),complex)
    for a in range(3):
        b=(a+1)%3
        R[:,4*a,a]=1
        R[:,4*a+1,b]=ph[:,a]
        R[:,4*a+2,a]=-ph[:,b]
        R[:,4*a+3,b]=-1
    B=np.kron(np.eye(3),np.roll(np.eye(4),-1,axis=0)-np.eye(4))
    d,U=np.linalg.eigh(B.T@B)
    A=(U*np.sqrt(np.maximum(2*d*(d>.1),0)))@U.T
    T=B@A
    M=.5*T.T@(np.eye(12)-R@R.conj().transpose(0,2,1)/4)@T
    lam,O=np.linalg.eigh(M)
    q=T.T@R[:,:,0].T/4
    q[:,0]=0
    comp=np.einsum('vji,jv->vi',O.conj(),q)
    p=abs(comp)**2/(2*V)
    w=np.sqrt(np.maximum(lam,0))
    mask=lam>1e-10
    return np.array([p.sum(),p[~mask].sum(),(p[mask]/w[mask]).sum(),(p[mask]*w[mask]).sum()])

def reduced(L):
    # Midpoint phases and current basis. Ordering x-y,y-z,z-x.
    q=np.indices((L//2+1,)*3).reshape(3,-1).T[1:]
    k=q*np.pi/L
    f=np.prod(1+((q>0)&(q<L//2)),axis=1)/L**3
    mask=np.sin(k)
    c=np.cos(k)
    Q=np.zeros((len(q),9,3))
    d=np.tile([2,2,4],3)
    for i in range(3):
        j=(i+1)%3
        Q[:,3*i,i]=c[:,j]
        Q[:,3*i+1,j]=c[:,i]
        Q[:,3*i+2,i]=np.sqrt(2)*mask[:,j]
        Q[:,3*i+2,j]=np.sqrt(2)*mask[:,i]
    M=np.diag(d*d)-2*Q@Q.transpose(0,2,1)
    lam,O=np.linalg.eigh(M)
    assert np.max(abs(lam[:,0]))<1e-9 and lam[:,1].min()>1e-6
    # Orthogonal projection of x hop to complement of transverse current span.
    # At (pi,pi,pi), checker block is invertible. Other k may be rank deficient.
    n=mask/np.linalg.norm(mask,axis=1)[:,None]
    QT=Q@(np.eye(3)-n[:,:,None]*n[:,None,:])
    proj=QT@np.linalg.pinv(QT,rcond=1e-10)
    G=O[:,:,0]
    assert np.max(abs(G[:,None,:]@QT))<1e-9
    X=Q[:,:,0]
    Z=(G*X).sum(axis=1)[:,None]*G
    P=(proj@X[:,:,None])[:,:,0]
    h=X-P-Z
    assert max(abs((P*h).sum(axis=1)))<1e-9
    assert np.max(abs((Z*h).sum(axis=1)))<1e-9
    # Reassign h to a dark eigenvector orthogonal to the current image.
    D=np.zeros_like(h)
    for i in range(3):
        a=3*i
        b=3*((i+2)%3)+1
        idx=(np.linalg.norm(D,axis=1)==0)&(Q[:,a,i]**2+Q[:,b,i]**2>1e-10)
        D[idx,a]=Q[idx,b,i]
        D[idx,b]=-Q[idx,a,i]
    D[np.linalg.norm(D,axis=1)==0,0]=1
    D/=np.linalg.norm(D,axis=1)[:,None]
    assert np.max(abs(D[:,None,:]@Q))<1e-9
    assert np.max(abs((M@D[:,:,None])[:,:,0]-4*D))<1e-9
    alt=P+Z+np.linalg.norm(h,axis=1)[:,None]*D
    assert np.max(abs((alt**2-X**2).sum(axis=1)))<1e-9
    assert np.max(abs((G*(alt-X)).sum(axis=1)))<1e-9
    assert np.max(abs((alt-X)[:,None,:]@QT))<1e-9
    w=np.sqrt(lam[:,1:])
    x=4*mask**2
    s=x.sum(axis=1)-3*(x*np.roll(x,1,axis=1)).sum(axis=1)/16
    assert np.max(abs(.5*(Z*Z).sum(axis=1)-x[:,0]/s))<1e-9
    if L==16:
        j2=abs(1+np.exp(2j*k[:,0]))**2*abs(1-np.exp(16j*k[:,2]))**2
        for v in [X,alt]:
            assert abs(.5*np.dot(f*j2,(v*v).sum(axis=1))-6)<1e-10
    for tag,Y in [('Wilson',X),('dark',alt)]:
        p=(np.einsum('vji,vj->vi',O,Y)**2)*f[:,None]/2
        m=np.array([p.sum(),p[:,0].sum(),(p[:,1:]/w).sum(),(p[:,1:]*w).sum()])
        print('L',L,tag,'raw floor oscillator_mean variance exponent amplitude',
             *(f'{v:.10f}' for v in [m[0],m[1],m[0]-m[1],m[3],m[2],np.exp(-m[2]/2)]))
        yield tag,m,w.ravel(),(p[:,1:]/w).ravel()

if __name__=='__main__':
    for L in [8,16,32,64]:
        (tag,m,w,mu),(_,r,_,_)=list(reduced(L))
        if L<=16:
            assert np.max(abs(full(L)-m))<1e-8
            print('corner comparison <1e-8',L)
        if L==32: previous=m
        if L==64:
            assert abs(np.exp(-m[2]/2)-np.exp(-previous[2]/2))<.01
            assert max(abs(np.exp(-m[2]/2)-np.exp(-r[2]/2)),abs(m[3]-r[3]))>1e-5
        for e in [0,.25,1,-1,2]:
            print('e',e,'amplitude %.9f residue %.9f speed %.9f'%(np.exp(-m[2]*e**2/2),np.exp(-m[2]*e**2),np.exp(-m[2]*e**2/2)/2))
