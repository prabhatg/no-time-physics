from score import *
u,v,t=map(Path,sys.argv[1:])
z=np.indices((4,4,4))
d=(4*np.sin(np.pi*z/4)**2).sum(0)
d[0,0,0]=np.inf
G=np.fft.ifftn(1/d).real
D=G[1,0,0]-np.array([G[2,0,0],G[1,1,0],G[1,1,1]])
print('kernel drops',fmt(D))
def potential(x):
    V=np.log(x[0]/x[1:4])/4
    return np.r_[x[:4],V,np.where(V>0,4*np.pi*D/V,np.nan)]
def light(x):
    B=x.reshape(-1,3)
    a,b,c=B[:3].T
    C=np.array([[a,b],[b,c]]).transpose(2,0,1)
    ev=np.array([np.linalg.eigvalsh(M) for M in C])
    rho=(a[0]+a[2])/(2*a[1])
    E=np.arccosh(rho) if min(a[:3])>0 else np.nan
    # C(t)=R cosh(E(T/2-t))/sinh(E T/2) for a single pole
    R=a[0]*np.tanh(E*(len(B)-1))
    return np.r_[B.ravel(),ev.ravel(),E,R]
def report(X,w,bs,f):
    a,b=jk(X,w,f,bs)
    print(f.__name__,fmt(a));print('err',fmt(b))
for m in ['.10652','.2','.23','.33']:
    data=[]
    for h in '01':
        tag='e'+h+m
        a=np.loadtxt(v/tag)
        if m!='.23':assert np.array_equal(a[:,:17],np.loadtxt(u/tag))
        a=a[256:]
        print(m,h,'h err defect moves',fmt([a[:,6].mean(),a[:,6].reshape(16,32).mean(1).std(ddof=1)/4,a[:,5].mean(),a[:,2].sum()]))
        data.extend(a)
    X=np.array(data)
    w=np.ones(len(X))
    report(X[:,17:21],w,32,potential)
    report(X[:,17:21],w,64,potential)
    M=X[:,21:].reshape(1024,3,3,3)
    assert abs(M[:,:,:,0]-X[:,8:17].reshape(1024,3,3)).max()<1e-8
    report(M.mean(1).reshape(1024,-1),w,32,light)
def matrix(A):
    T,L=A.shape[:2]
    phi=A[...,0]
    delta=np.stack([np.roll(phi,-1,axis=i)-phi for i in (2,1)])
    F=np.fft.fft2(np.stack([np.sin(delta),np.sin(2*delta)/2]))/L
    from wilson import stars
    out=[]
    for star in stars()[1:]:
        rows=[]
        for y,z in star:
            u=np.exp(2j*np.pi*np.array([y,z])/L)-1
            h=u.conj()@F[:,:,:,z,y]/np.linalg.norm(u)
            Z=[]
            for t0 in range(7):
                B=(h@np.roll(h,t0,1).conj().T).real/T
                Z.extend([B[0,0],(B[0,1]+B[1,0])/2,B[1,1]])
            rows.append(Z)
        out.extend(np.mean(rows,axis=0))
    return out
X=[];Y=[]
for h in '01':
    tag='26'+h+'1'
    X.extend(np.loadtxt(t/(tag+'.fields')))
    U=np.fromfile(t/(tag+'.bin')).reshape(128,12,6,6,4)
    Y.extend(map(matrix,U))
X=np.array(X);Y=np.array(Y)
assert abs(Y[:,::3]-X[:,3:17]).max()<1e-9
np.savetxt(t/'moments',Y,fmt='%.10f')
w=np.exp(X[:,2]-X[:,2].max())
for i in [0,21]:
    print('slab',i)
    report(Y[:,i:i+21],w,16,light)
    print('free R',fmt([2*(1+i//21)/(face*2*np.sinh(2*np.arcsinh(np.sqrt(1+i//21)/2))) for face in [10.86184768,5.104903]]))
