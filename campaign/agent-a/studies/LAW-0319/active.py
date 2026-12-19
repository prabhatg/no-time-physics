import host,sys
from model import *
from scipy.optimize import root
host.rng=np.random.default_rng(319683)
rng=np.random.default_rng(319684)
def decode(k,p,q):
    B=2*np.arcsin(np.sqrt(k))
    A=np.arcsin(2*p-1)+np.arcsin(2*q-1)
    assert min(A)>0 and min(B)>0
    def fun(y):
        a,b=coeff(np.exp(y))
        return np.log(a/b)-np.log(A/B)
    sol=root(fun,np.zeros(len(k)));assert max(abs(fun(sol.x)))<1e-8
    a=np.exp(sol.x);r=A/a
    return a,r/r.mean()
def obs(A,B,t,ratio=1):
    return np.sin(B*t*ratio/2)**2,(1+np.sin(.75*A*t))/2,(1+np.sin(.25*A*t))/2
def score(a,N):
    A,B=coeff(a,N)
    u=ground(matrix(A,B,.13),2)[0]
    return np.array([u[0]-ground(matrix(A,B,0))[0][0],u[1]-u[0]])
def err(x,y):return max(abs(x/y-1))
rows=[]
for b in [1,4,16]:
    for j in range(6):
        st,w,x,*_=host.sample(8,b)
        if w is None:continue
        a=w[0];rate=np.exp(host.rng.uniform(-.25,.25,8));t=rng.uniform(.65,.95)
        A,B=coeff(a,rate)
        N=rate/rate.mean()
        alias=int(max(.75*A*t)>=np.pi/2 or max(B*t)>=np.pi)
        probs=obs(A,B,t)
        k,p,q=[rng.binomial(16666,v) for v in probs]
        ah,nh=decode(k/16666,p/16666,q/16666)
        s=score(a,N);z=score(ah,nh)
        aa,nn=decode(*obs(A,B,t,1.2))
        if not alias and max(1.2*B*t)<np.pi:
            assert err(aa,a/np.sqrt(1.2))<1e-8 and err(nn,N)<1e-8
        a2,n2=decode(*obs(A,B,2*t))
        rows.append([b,j,st[0],t,alias,err(ah,a),err(nh,N),*abs(z-s),err(aa,a),err(nn,N),err(a2,a),err(n2,N),*a,*rate,*k,*p,*q,*s,*z])
U=np.array(rows)
print('N',len(U),min(U[:,2]),max(U[:,2]),'aliases',sum(U[:,4]))
for label,x in [('pooled',U),*[(str(b),U[U[:,0]==b]) for b in (1,4,16)]]:
    y=x[:,5:13];print(label,'median',np.median(y,axis=0),'mean',y.mean(0),'SE',y.std(0,ddof=1)/len(x)**.5,'max',y.max(0))
if '--write' in sys.argv:np.savetxt('active.dat',rows,fmt='%.11g')
assert np.allclose(rows,np.loadtxt('active.dat'),atol=1e-8,rtol=1e-7)
