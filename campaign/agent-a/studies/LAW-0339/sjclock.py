"""One Sorkin-Johnston retest under the fixed LAW-0339 commutator."""
from clock import host,kernel,compress,reference,observe,scores,np,norm,solve_triangular,eigh
from scipy.linalg import svd
from scipy.stats import t

def one(j):
    U=host(j)
    idx,D=kernel(U,.5)
    G=solve_triangular(D,np.eye(len(D)),lower=True,unit_diagonal=True)
    T=G-G.T
    left,s,right=svd(T,full_matrices=False,lapack_driver="gesdd")
    del right
    e,Z=eigh(1j*T,driver="evd")
    ok=e>0
    spectral=norm(np.sort(abs(e))[::-1]-s)/norm(s)
    eps=len(D)*np.finfo(float).eps*s[0]
    print('host',j,'residual %.7g'%(norm(G@D-np.eye(len(D)))/np.sqrt(len(D))),
          'smax %.7g smin %.7g tolerance %.7g'%(s[0],s[-1],eps),
          'unresolved',sum(s<eps),'spectral residual %.7g'%spectral,flush=True)
    for mode in (0,1):
        for m in (8,16,32):
            X=compress(U,idx,m,mode)
            C0,M0=reference(m)
            Y=X@G
            M=Y@X.T-X@Y.T
            A=(X@left)*np.sqrt(s/2)
            C=A@A.T
            L=(X@Z[:,ok])*np.sqrt(e[ok])
            W=L@L.conj().T
            errc=norm(C-W.real)/norm(C)
            errm=norm(M-2*W.imag)/norm(M)
            val,Uc=eigh(C,driver='evd')
            assert val[0]>0
            a=np.array(observe(C,M))
            b=np.array(observe(W.real,2*W.imag))
            change=max(abs(a[5:12]-b[5:12]))
            valid=int(errc<1e-6 and errm<1e-6 and change<1e-4 and a[0]>1e-10 and a[1]<2+1e-8)
            yield [j,m,mode,val[-1]/val[0],norm(C-C0)/norm(C0),norm(M-M0)/norm(M0),
                   errc,errm,change,valid,*a]

def report(data):
    for mode in [0,1]:
        for m in [8,16,32]:
            sel=data[(data[:,1]==m)&(data[:,2]==mode)]
            assert np.array_equal(sel[:,0],np.arange(4))
            target=np.array(observe(*reference(m)))[5:12]
            alltests=sel[:,13:22]
            mean=alltests.mean(0)
            width=t.ppf(.975,3)*alltests.std(0,ddof=1)/2
            gaps=abs(mean[2:]-target)
            absolute=max(gaps);relative=max(gaps/abs(target))
            print('mode',mode,'m',m,'failed diagnostics',int(sum(1-sel[:,9])))
            print('max condition %.8g mean relative C %.8g mean relative M %.8g'%(max(sel[:,3]),sel[:,4].mean(),sel[:,5].mean()))
            print('max changes C M gain',*['%.8g'%z for z in sel[:,6:9].max(0)])
            print('whitened min/max %.7g %.7g clipped %d'%(min(sel[:,10]),max(sel[:,11]),sum(sel[:,12])))
            print('analytic seven gains',*np.round(target,7))
            print('SJ consistency, cubic-error and seven gains',*np.round(mean,7))
            print('95% half',*np.round(width,7))
            print('absolute relative pass',round(absolute,7),round(relative,7),bool(absolute<.05 and relative<.05 and sel[:,9].all()))

if __name__=='__main__':
    a=np.array([x for j in range(4) for x in one(j)])
    assert a.shape==(24,29) and np.isfinite(a).all()
    np.savetxt('sjclock.dat',a,fmt='%.12g')
    report(a)
