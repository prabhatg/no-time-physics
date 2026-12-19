from modular import *
class Null:
    def __neg__(self):return LinearOperator((4000,4000),matvec=lambda z:-(self@z),dtype=float)
    def __init__(self,v):
        self.ix=v.argsort()
        self.rev=self.ix.argsort()
    def __matmul__(self,x):
        def f(a):return a.sum(axis=0)-2*a.cumsum(axis=0)+a
        return .25*(f(x)+f(x[self.ix])[self.rev])
rng=np.random.default_rng(33221)
ref=np.loadtxt('thermal0.dat')
ref=ref[(ref[:,1]==1)&(ref[:,2]==4000)]
for n in (1000,2000):
    rng.random(16*n)
n=4000;R=.5;results=[]
for j in range(8):
    u=np.sort(rng.uniform(-1,1,n));v=rng.uniform(-1,1,n)
    D=Null(v)
    s,U=modes(D,n,int(np.sqrt(n)*5.5)//2*2)
    mask=np.maximum(abs(u),abs(v))<R
    t=(u+v)[mask]/2;x=(u-v)[mask]/2
    mid=abs(t)+abs(x)<.8*R
    X=np.c_[np.ones(len(t)),(x/R)**2,(t/R)**2]
    ent,P,G,b,res=restrict(D,s,U,mask,1)
    def fit(X,f):
        y=P@(G@(P.T@f))
        a=np.linalg.lstsq(X[mid],y[mid],rcond=None)[0]
        return y,a
    _,a=fit(X,t)
    assert max(abs(a-ref[j,6:9]))<1e-5
    y,c=fit(X*x[:,None],x*t)
    goal=pi*R*x*(1-(x/R)**2-3*(t/R)**2)
    rms=np.linalg.norm((y-goal)[mid])/np.linalg.norm(goal[mid])
    results.append([*c,rms,c[0]-a[0]])
Y=np.array(results)
m=Y.mean(0);se=Y.std(0,ddof=1)/np.sqrt(8)
print('per order',Y)
print('mean and 95 intervals',m,se*student.ppf(.975,7))
print('gain rejected',abs(m[-1])>2*se[-1],'odd passed',abs(m[0]-pi*R)<min(2*se[0],.1*pi*R) and m[3]<.25)
