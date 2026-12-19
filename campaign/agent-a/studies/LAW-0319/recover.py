from model import *
from scipy.optimize import root
import host,sys
host.rng=np.random.default_rng(319675)
noise=np.random.default_rng(319677)
def infer(prob):
    u=np.sqrt(prob);n=8
    T,L,M,D,i,j,e=ops(n,0,3)
    X=np.zeros((len(u),2*n))
    X[:,:n]=u[:,None]*D**2
    np.add.at(X,(i,n+e),-u[j])
    X-=np.outer(u,u@X)
    s,V=np.linalg.svd(X,full_matrices=False)[1:]
    p=V[-1]*np.sign(sum(V[-1]))
    if min(p)<=0:return None
    h,b=np.split(p,2)
    def eq(y):
        return np.log(coeff(np.exp(y))[0]/coeff(np.exp(y))[1])-np.log(h/b)
    a=root(eq,np.zeros(n))
    assert max(abs(eq(a.x)))<1e-8
    a=np.exp(a.x)
    N=h/a
    return a,N/N.mean(),sum(s<1e-9*s[0]),s[-2]/s[0],s[-1]/s[0]
def levels(A,B):
    z=ground(matrix(A,B,0),2)[0]
    return np.array([z[1]-z[0],ground(matrix(A,B,.25))[0][0]-z[0]])
raw=[]
for b in (1,4,16):
    out=[]
    for k in range(12):
        stat,w,x,*_=host.sample(8,b)
        if w is None:continue
        a=w[0];N=np.exp(host.rng.uniform(-.25,.25,8))
        A,B=coeff(a,N)
        z,u=ground(matrix(A,B,0))
        assert min(u[:,0]*np.sign(u[:,0].sum()))>-1e-10
        prob=u[:,0]**2
        aa,R,dim,s,r=infer(prob)
        obs=levels(*coeff(aa,R));true=levels(A,B)/N.mean()
        noisy=noise.multinomial(100000,prob)/100000
        rec=infer(noisy)
        ticks=noise.poisson(256*N);clock=ticks/ticks.mean()
        err=lambda p,q:np.max(abs(p/q-1))
        L=np.diff(np.r_[x,x[0]+8])
        vals=[dim,s,r,err(aa,a),err(R,N/N.mean()),*abs(obs-true),np.mean((aa-L)**2)**.5,np.mean((R-clock)**2)**.5,int(rec is None)]
        if rec is None:vals.extend([-1,-1])
        else:vals.extend([err(rec[0],a),err(rec[1],N/N.mean())])
        out.append(vals)
        raw.append([b,k,stat[0],*a,*N,*ticks,*obs,*true,*vals])
    A=np.array(out)
    print('boost',b,'valid',len(A),'noise failed',int(sum(A[:,9])))
    print('mean',A.mean(0));print('se',A.std(0,ddof=1)/np.sqrt(len(A)));print('max',A.max(0))
    if any(A[:,9]==0):print('conditional noisy median',np.median(A[A[:,9]==0,-2:],axis=0))
if '--write' in sys.argv:np.savetxt('recover.dat',raw,fmt='%.12g')
assert np.allclose(raw,np.loadtxt('recover.dat'),atol=2e-9,rtol=2e-8)
