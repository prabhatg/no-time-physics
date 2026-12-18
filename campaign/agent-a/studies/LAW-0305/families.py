from labs import *
from scipy.linalg import hadamard
from flint import arb,ctx
ctx.prec=160
def line(*args):print(*['%.10g'%x if isinstance(x,(float,np.floating)) else x for x in args])
# Two isolated laboratory chains plus m common future tips.
for m in range(33):
    R=np.zeros((4+m,4+m),int)
    R[2,0]=R[3,1]=1;R[4:,:2]=1
    L=getL(R);ids=[0,2,1,3]
    V=state(L,'sj')[np.ix_(ids,ids)]/gain
    J=(L-L.T)[np.ix_(ids,ids)]/gain
    a=sqrt(1+2*m)
    H=hadamard(2)/sqrt(2)
    S=np.kron(H,np.eye(2))
    assert np.allclose(S@V@S.T,np.diag([a,1/a,1,1])/2,rtol=1e-10,atol=1e-10)
    MI,N=info(V,J)
    assert abs(N-log(1+2*m)/4)<1e-9
    assert np.allclose(state(L,'past')[:4,:4],state(L[:4,:4],'past'))
    line('tips',m,V[0,0],V[1,1],MI,N)
# Shared two-mode squeezed source. Independent vacuum at unused input ports.
for k in [1,2,4,8,16]:
    H=hadamard(k)/sqrt(k)
    T=np.kron(block_diag(H,H),np.eye(2))
    X=np.eye(4*k)/2
    Z=np.diag([1.,-1.])
    C=np.eye(2)*17/16
    X[np.ix_([0,1,2*k,2*k+1],[0,1,2*k,2*k+1])]=np.block([[C,15/16*Z],[15/16*Z,C]])
    All=T@X@T.T
    J=np.kron(np.eye(2*k),[[0,1],[-1,0]])
    assert np.linalg.eigvalsh(All+1j*J/2).min()>-1e-9
    I=np.ix_([0,1,2*k,2*k+1],[0,1,2*k,2*k+1])
    V=All[I]
    m,n=info(V,J[I])
    e=np.array([[1,0,-1,0],[0,1,0,1]])
    D=np.trace(e@V@e.T)
    assert abs(D-2*(1-.75/k))<1e-10 and abs(n+log(D/2))<1e-10
    line('ports',k,D,2*(1-1/k),m,n,(1-arb(3)/(4*k)).log().__neg__().str(12))
# Star and cyclic incidence with k/2 neighbors
for n in [8,16,32,64,128,256]:
    L=np.zeros((n+1,n+1));L[n,:n]=gain
    capped=L/sqrt(n)
    v=state(L,'past')[-1,-1];b=state(capped,'past')[-1,-1]
    assert abs(v/d-(1+n))<1e-9 and abs(b/d-2)<1e-9
    line('star',n,v/d,b/d,capped[-1,0]/gain)
    theta=2*pi*np.arange(n)/n
    B=(np.cos(theta[:,None]-theta[None,:]-pi/n)>0).astype(float)
    assert np.all(B.sum(1)==n/2)
    sv=np.linalg.svd(B,compute_uv=False)
    nu=n/2+sum(1/np.sin(pi*j/n) for j in range(1,n,2))
    assert abs(sv.sum()-nu)<1e-8
    line('ring',n,nu,nu/n,(nu/n)**2)
for fname in ['diamond','occupancy']:
    rows=[x.split() for x in open(fname+'.log')]
    for M in ['256','768']:
        part=[z for z in rows if z[1]==M]
        raw=np.array([list(map(float,z[7:])) for z in part if z[0]=='raw'])
        assert len(raw)==24 and raw[:,2].max()<1e-9
        line(fname,M,'raw medians',*np.median(raw,axis=0),'min SJ change',raw[:,0].min())
        for h in ['2','4']:
            s=[z for z in part if z[0]!='raw' and z[3]==h]
            empty,sing=[sum(x[0]==w for x in s) for w in ['empty','singular']]
            line(fname,M,h,'empty singular',empty,sing)
            for name in ['sj','past']:
                dta=np.array([list(map(float,z[4:])) for z in s if z[0]==name])
                assert len(dta)+empty+sing==24
                if not len(dta):continue
                line(name,len(dta),'medians I N I_p N_p',*np.median(dta,0),'max N',max(dta[:,1]),'max dI',max(abs(dta[:,0]-dta[:,2])))
