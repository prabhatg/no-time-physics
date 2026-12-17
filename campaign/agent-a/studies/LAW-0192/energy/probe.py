from shared import *
import csv,sys
def study(n):
    p,r=get(4,n,0)
    p=p.copy();p[:,0]-=1
    g=covers(r)/(2*np.pi*np.sqrt(6))
    K=1j*(g-g.T)
    w,U=np.linalg.eigh(K)
    null=U[:,np.abs(w)<1e-10]
    a=np.exp(1j*np.sin(np.arange(n)))
    err=np.max(abs(w-np.linalg.eigvalsh(K*a[None,:]*a.conj()[:,None])))
    assert err<1e-10
    mask=np.abs(p[:,0])+np.linalg.norm(p[:,1:],axis=1)<=.5
    Q=np.linalg.qr(np.column_stack((np.ones(n),p[:,0])))[0]
    d=np.sqrt(volume(4)/n)
    def read(vals,V):
        return np.array([sum(abs(vals)),np.sum(abs(vals)*np.sum(abs(V[mask])**2,axis=0))])
    z=read(w,U)
    def projected(M):
        return Q.T@M@Q*d
    G=projected(K)
    l,vec=np.linalg.eigh(G)
    base=l[1]-l[0]
    for label,i,j in [('E',0,1),('B',1,2)]:
        f=phase(p[:,[i,j]],1.)
        H=K*(1j*f)
        slope=np.linalg.norm(null.conj().T@H@null,ord=2) if null.shape[1]>0 else 0.
        values={0.:z}
        for u in (.025,.05,.1):
            vals,V=np.linalg.eigh(K*np.exp(1j*u*f))
            values[u]=read(vals,V)
        def curv(h):
            return (-2*values[2*h]+32*values[h]-30*z)/(12*h*h)
        # Eigensum absolute value is even under F -> -F because K(-F)=-conj K(F).
        # diagonal of |K| is even as well.
        R=vec.conj().T@projected(H)@vec
        B=vec.conj().T@projected(-K*f**2)@vec
        exact=(B[1,1]-B[0,0]).real+4*abs(R[1,0])**2/base
        def qnorm(h):return sum(abs(np.linalg.eigvalsh(projected(K*np.exp(1j*h*f)))))
        est=(-2*qnorm(.1)+32*qnorm(.05)-30*base)/(12*.05**2)
        assert abs(est-exact)<1e-9
        yield [n,label,mask.sum(),null.shape[1],float(err),float(slope),float(z[0]),*curv(.05),*curv(.025),float(base),float(exact)]
o=csv.writer(sys.stdout,lineterminator='\n')
o.writerow(['N','plane','inner','null','pure','cusp','raw','full05','inner05','full025','inner025','two','two2'])
for n in (128,256,512,1024):
    for row in study(n):
        o.writerow([format(x,'.10g') if isinstance(x,float) else x for x in row]);sys.stdout.flush()
