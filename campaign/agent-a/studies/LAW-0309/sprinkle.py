"""Seeded Poisson samples. Null coordinates are independently uniform."""
import numpy as np, ctypes as ct, sys
from scipy.special import exp1
rng=np.random.default_rng(3092026)
run=ct.CDLL(sys.argv[1]).evaluate
run.argtypes=[ct.c_int,ct.c_double]+[ct.c_void_p]*4
run.restype=None
def line(*a):print(*['%.10g'%x if isinstance(x,(float,np.floating)) else x for x in a])
for m in [16,64,256,1024,4096]:
    sample=[];ns=[]
    for j in range(256):
        n=rng.poisson(m)
        u,v=rng.random((2,n));v.sort()
        ranks=u.argsort().argsort().astype(np.int64)
        a=np.zeros(5);run(n,m,*[x.ctypes.data for x in [u,v,ranks,a]])
        if j<3 and m<=64:
            C=(u[:,None]>u)&(v[:,None]>v)
            H=C & ((C.astype(int)@C)==0)
            assert H.sum()==a[-1]
            assert abs((H*(u[:,None]-u)).sum()*2/m-a[1])<1e-11
        sample.append(a);ns.append(n)
        line('draw',m,j,n,*a[:4],int(a[4]))
    Y,Z,Q,E,L=np.array(sample).T
    b=1-(1-np.exp(-m))/m
    h=1-2*(np.euler_gamma+np.log(m)+exp1(m)-b)/m
    rb=(Q*m+2*L/m)/(np.array(ns)+1)
    line("conditioned",m,rb.mean(),rb.var(ddof=1))
    line('summary',m,'Y predicted sample variance',b,Y.mean(),Y.var(ddof=1),'Z',h,Z.mean(),Z.var(ddof=1),'rank',Q.mean(),Q.var(ddof=1),'finite exponential',E.mean(),E.var(ddof=1))
    assert abs(Z.mean()-h)<6*Z.std()/16 and abs(Y.mean()-b)<6*Y.std()/16
def hop(u,v):
    # no scale factor here except m, unit square
    D=u[:,None]-u;E=v[:,None]-v
    A=((D>0)&(E>0)).astype(int)
    L=(A==1)&(A@A==0)
    return [m*L*D,m*L*E]
for m in [8,32,128]:
    for j in range(16):
        n=rng.poisson(m);u,v=rng.random((2,n))
        T=hop(u,v);P=hop(v,u)
        assert all(np.array_equal(x,y) for x,y in zip(T,P[::-1]))
        for i,R in enumerate(T):
            C=R+R.T
            a,U=np.linalg.eigh(C)
            tol=1e-10*max(1,max(abs(a),default=0))
            plus=(U*np.maximum(a,0))@U.T
            defect=C-plus
            assert np.min(np.linalg.eigvalsh(plus),initial=0)>=-tol
            assert np.max(np.linalg.eigvalsh(defect),initial=0)<=tol
            # positive-frequency candidate after changing C to plus
            root=(U*np.sqrt(np.maximum(a,0)))@U.T
            b,V=np.linalg.eigh(1j*(R-R.T))
            W=root@((V*np.where(b>tol,1.,np.where(b< -tol,0.,.5)))@V.conj().T)@root
            assert np.max(abs(W+W.conj()-plus),initial=0)<tol
            assert np.min(np.linalg.eigvalsh(W),initial=0)>=-tol
            assert np.min(np.linalg.eigvalsh(plus-W),initial=0)>=-tol
            if (C!=0).any():assert min(a)<-tol
            line('CAR',m,j,n,i,int((a< -tol).sum()),float(np.min(a,initial=0)),float(np.max(a,initial=0)))
