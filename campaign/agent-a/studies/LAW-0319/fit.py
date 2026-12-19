from model import *
import host,sys
from scipy.optimize import least_squares,root
from scipy.sparse.linalg import splu
from scipy.sparse import bmat,eye,csc_matrix
host.rng=np.random.default_rng(319678)
rng=np.random.default_rng(319680)
def state(z):
    A,B=np.split(np.exp(np.r_[z,0.]),2)
    H=matrix(A,B,0)
    e,U=ground(H)
    u=U[:,0]*np.sign(U[:,0].sum())
    T,L,M,D,i,j,k=ops(8,0,3)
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
def fit(prob):
    @lru_cache(None)
    def val(z):return state(np.array(z))
    r=least_squares(lambda z:val(tuple(z))[0]-np.sqrt(prob),np.zeros(15),
       jac=lambda z:val(tuple(z))[1],bounds=(-4,4),ftol=1e-11,gtol=1e-10,max_nfev=100)
    return invert(r.x),int(r.success),max(abs(r.x))
rows=[];counts=[]
for b in [1,4,16]:
    for h in range(6):
        stat,w,x,*_=host.sample(8,b);counts.append(stat[0])
        if w is None:continue
        a=w[0];N=np.exp(host.rng.uniform(-.25,.25,8));N/=N.mean()
        A,B=coeff(a,N)
        z=np.log(np.r_[A,B][:-1]/B[-1])
        u,J=state(z);prob=u**2
        if not rows:
            Fisher=4*J.T@J
            print('Fisher extremes',np.linalg.eigvalsh(Fisher)[[0,-1]],'100k log SD range',np.sqrt(np.diag(np.linalg.inv(Fisher))/100000)[[np.argmin(np.diag(np.linalg.inv(Fisher))),np.argmax(np.diag(np.linalg.inv(Fisher)))]])
            delta=np.arange(15)*1e-6
            assert np.max(abs(state(z+delta)[0]-u-J@delta))<1e-9
        for shots in (10000,100000):
            (a1,n1),ok,wall=fit(rng.multinomial(shots,prob)/shots)
            ev=lambda a,N:ground(matrix(*coeff(a,N),.25))[0][0]-ground(matrix(*coeff(a,N),0))[0][0]
            rows.append([b,h,shots,ok,wall,max(abs(a1/a-1)),max(abs(n1/N-1)),abs(ev(a1,n1)-ev(a,N)),*a,*N,*a1,*n1])
print('N range',min(counts),max(counts))
for shots in (10000,100000):
    x=np.array([v[3:8] for v in rows if v[2]==shots])
    print(shots,'success',sum(x[:,0]),'bound',max(x[:,1]),'median',np.median(x[:,2:],axis=0),'mean',x[:,2:].mean(0),'SE',x[:,2:].std(0,ddof=1)/np.sqrt(len(x)),'max',x[:,2:].max(0))
if '--write' in sys.argv:np.savetxt('fit.dat',rows,fmt='%.10g')
assert np.allclose(rows,np.loadtxt('fit.dat'),atol=1e-7,rtol=1e-6)
