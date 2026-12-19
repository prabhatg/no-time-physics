from model import *
import host,sys
from scipy.optimize import least_squares,root
from scipy.sparse.linalg import splu
from scipy.sparse import bmat,eye,csc_matrix
host.rng=np.random.default_rng(319681)
rng=np.random.default_rng(319682)
def state(z,q):
    A,B=np.split(np.exp(np.r_[z,0.]),2)
    H=matrix(A,B,q)
    e,U=ground(H)
    u=U[:,0]*np.sign(U[:,0].sum())
    T,L,M,D,i,j,k=ops(8,q,3)
    W=np.zeros((len(u),16));W[:,:8]=u[:,None]*D**2*A/2
    np.add.at(W,(i,k+8),-u[j]*B[k]/2)
    col=csc_matrix(u[:,None])
    S=bmat([[H-e[0]*eye(len(u)),col],[col.T,None]],format='csc')
    J=splu(S).solve(-np.vstack([W[:,:15],np.zeros(15)]))[:-1]
    return u,J
def invert(z):
    A,B=np.split(np.exp(np.r_[z,0.]),2)
    def f(y):
        p,q=coeff(np.exp(y))
        return np.log(p/q)-np.log(A/B)
    sol=root(f,np.zeros(8));assert np.max(abs(f(sol.x)))<1e-8
    a=np.exp(sol.x);N=A/a
    return a,N/N.mean()
def fit(probs):
    @lru_cache(None)
    def val(z):
        u,J=zip(*(state(z,q) for q in probs))
        return np.concatenate(u),np.vstack(J)
    target=np.sqrt(np.concatenate(list(probs.values())))
    r=least_squares(lambda z:val(tuple(z))[0]-target,np.zeros(15),
       jac=lambda z:val(tuple(z))[1],bounds=(-4,4),ftol=1e-11,gtol=1e-10,max_nfev=100)
    return invert(r.x),int(r.success)
def smooth(a,N):
    A,B=coeff(a,N,'smooth')
    def eq(z):
        v=np.exp(z);u=np.roll(v,-1)
        return np.r_[np.log((v+u)*np.sqrt(u*v)*.5*B/A),v@((-1.)**np.arange(len(a)))]
    v=np.exp(least_squares(eq,np.zeros(len(a)),gtol=1e-13,ftol=1e-13,xtol=1e-13).x)
    p=N/N.mean();r=2*A/(v+np.roll(v,-1))
    return np.max(abs(2*v/(a+np.roll(a,1))-1)),np.max(abs(r/r.mean()/p-1))
rows=[];counts=[]
for b in [1,4,16]:
    for h in range(6):
        stat,w,x,*_=host.sample(8,b);counts.append(stat[0])
        if w is None:continue
        a=w[0];N=np.exp(host.rng.uniform(-.25,.25,8));N/=N.mean()
        A,B=coeff(a,N)
        z=np.log(np.r_[A,B][:-1]/B[-1])
        obs={q:state(z,q) for q in (0,.25)}
        for qs in [(0,),(0,.25)]:
            n=100000//len(qs)
            probs={q:rng.multinomial(n,obs[q][0]**2)/n for q in qs}
            (a1,n1),ok=fit(probs)
            F=sum(4*n*obs[q][1].T@obs[q][1] for q in qs)
            ev=lambda a,N:ground(matrix(*coeff(a,N),.5))[0][0]-ground(matrix(*coeff(a,N),0))[0][0]
            rows.append([b,h,len(qs),ok,max(abs(a1/a-1)),max(abs(n1/N-1)),abs(ev(a1,n1)-ev(a,N)),min(np.linalg.eigvalsh(F)),*smooth(a,N),*a,*N,*a1,*n1])
print('range',min(counts),max(counts))
X=np.array(rows)
for i in [1,2]:
    w=X[X[:,2]==i,3:10]
    print(i,'success',sum(w[:,0]),'median',np.median(w[:,1:5],axis=0),'mean',w[:,1:5].mean(0),'SE',w[:,1:5].std(0,ddof=1)/np.sqrt(len(w)),'max',w[:,1:].max(0))
print('paired wins',(X[1::2,4:7]<X[::2,4:7]).sum(0))
for k in range(6):
    st,w,*_=host.sample(12,1)
    if w is None:continue
    a=w[0]*8/12;d=.1*8/12*(-1.)**np.arange(12)
    assert np.allclose(coeff(a-d,mode='smooth'),coeff(a+d,mode='smooth'),atol=1e-13,rtol=0)
    print('alternating',k,st[0],np.max(abs(a-d-(a+d))))
if '--write' in sys.argv:np.savetxt('contrast.dat',rows,fmt='%.10g')
assert np.allclose(rows,np.loadtxt('contrast.dat'),atol=1e-7,rtol=1e-6)
