from loop import *
def step(k,e,kind,v):
    x,y,z=k.T
    B=shift(y,Y)@shift(z,Z)
    if kind==0:x=x-v
    X0=shift(x,X) if kind==0 else shift(x,np.cos(v)*X+np.sin(v)*Y)
    W=X0@B
    return rot(x,e)@rot(y,e)@rot(z,e)@block(C*W,-1j*M*I,-1j*M*I,C*dag(W))
def coeffs(k,e,kind,d):
    L,R,B,U0,lam,V=d
    x=k[:,0]
    X0=shift(x,X)
    A1=1j*X@X0 if kind==0 else -1j*ext(np.sin(x))*Y
    A2=-X0 if kind==0 else 1j*ext(np.sin(x))*X
    def D(A):return block(C*A@B,0*I,0*I,C*dag(B)@dag(A))
    L1=rot(x,e,1) if kind==0 else 0*L
    L2=rot(x,e,2) if kind==0 else 0*L
    V1=L1@R@U0+L@R@D(A1)
    V2=L2@R@U0+2*L1@R@D(A1)+L@R@D(A2)
    F=dag(V)@V1@V
    contact=-np.sum((dag(V)@V2@V).diagonal(axis1=1,axis2=2)[:,:2]/lam[:,:2]).imag
    a=lam[:,:2,None];b=lam[:,None,2:]
    wt=abs(F[:,:2,2:])**2
    delta=np.angle(b/a)/2
    c=1/np.tan(delta)
    K0=contact+np.sum(wt*c)
    kin=-np.sum(wt*c*(1+c**2))/4
    return np.array([K0,kin,contact,np.sum(wt)]),delta,wt
def check(k,e,kind,d):
    vals,delta,wt=coeffs(k,e,kind,d)
    period=5;omega=2*np.pi/period
    lam,V=d[-2:]
    def shiftSea(h,mode):
        A=np.eye(4)
        for r in range(period):
            A=step(k,e,kind,h*np.cos(2*np.pi*mode*r/period))@A
        l,u=np.linalg.eig(A)
        occ=np.sum(abs(dag(V[:,:,:2])@u)**2,axis=1)
        assert np.min(abs(occ-.5))>.45
        ratio=np.prod(np.where(occ>.5,l,1),axis=1)/np.prod(lam[:,:2],axis=1)**period
        return -np.angle(ratio).mean()/period
    out=[]
    for mode in [0,1]:
        freq=mode*omega
        pred=(vals[2]+np.sum(wt*(1/np.tan(delta+freq/2)+1/np.tan(delta-freq/2))/2))/len(k)
        def fd(h):
            return (shiftSea(h,mode)+shiftSea(-h,mode)-2*shiftSea(0,mode))*(1+mode)/h**2
        v=(4*fd(.0001)-fd(.0002))/3
        out.append((pred,v))
        assert abs(pred-v)<1.e-5
    print('five-step residual <1e-5, static and periodic',e,kind,*['%.7g'%x if abs(x)>1.e-10 else '0' for x,y in out])
if __name__=='__main__':
    print('N eps source K0 kinetic contact mixing')
    for N in [4,12,24,48]:
        w=2*np.pi*np.arange(N)/N
        for e in [0,.04,-.04,.08,-.08]:
            vals=np.zeros((2,4))
            for x in np.array_split(w,max(1,N//4)):
                k=np.stack(np.meshgrid(x,w,w,indexing='ij'),-1).reshape(-1,3)
                d=data(k,e)
                for i in range(2):
                    if N==4 and e in [0,.04]:check(k,e,i,d)
                    vals[i]+=coeffs(k,e,i,d)[0]
            for i,row in enumerate(vals/N**3):
                print(N,e,i,*['%.8g'%a if abs(a)>1e-11 else '0' for a in row],flush=True)
