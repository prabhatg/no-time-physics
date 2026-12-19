from field import *
from scipy.stats import sem
rng=np.random.default_rng(320678)
M=20736;rho=48;shots=20000
def echo(g,C,C0,p):
    # First model advances at every arrival, including unreported ones.
    x=g/(rho*C);y=g/(rho*C0)
    a=np.exp(-M*np.log1p(4*(1-p)*np.sin(x/2)**2/p**2))
    b=np.exp(-M*np.log1p((y/p)**2))
    def counts():
        if p==1:return np.zeros(shots)
        return rng.negative_binomial(M,p,shots)
    law=np.cos(x*(counts()-counts()))
    def times():return rng.gamma(M,1/p,shots)
    metric=np.cos(y*(times()-times()))
    # Exponential waiting at each unobserved tick conditional on geometric losses
    def randomtick():return rng.gamma(M+counts(),1,size=shots)
    rival=np.cos(y*(randomtick()-randomtick()))
    vals=[a,b]
    for t,target in [(law,a),(metric,b),(rival,b)]:
        vals.extend([t.mean(),sem(t),abs(t.mean()-target)/max(sem(t),1e-12)])
    return vals
def pinned(a):
    # Frozen charges. Phase actions in calibrated units for opposite insertions.
    X=-.25*(-1.)**np.arange(len(a))
    base=.5*a@X**2
    def read(F):return .5*a@(X+F)**2-base
    return np.array([read(f)+read(-f) for f in np.eye(len(a))])
rows=[]
for b,j,num,ac,exact in labs():
    if not b:continue
    a=ac[:-1];C=sum(ac);C0=sum(exact)
    H,X,d=make(split(a,8),.02)
    g=np.diff(np.linalg.eigvalsh(H)[:2])[0]
    old=np.diff(np.linalg.eigvalsh(make(a,.02)[0])[:2])[0]
    l=pinned(a)
    assert np.allclose(l,a)
    for p in [1.,.5]:
        s=echo(g,C,C0,p)
        rows.append([b,j,num,p,g,C,C0,*s,np.linalg.norm(l-exact[:-1])/np.sqrt(5),max(abs(l-a)),old,*ac,*exact])
save('echo.dat',rows)
A=np.array(rows)
for p in (1,.5):
    z=A[A[:,3]==p]
    print('p trials M samples max direct z',p,len(z),M,shots,'%.6f'%z[:,[11,14,17]].max())
    for title,i in zip('gap circumference event metric drawn_event drawn_metric random_tick length_error previous_gap'.split(),[4,5,7,8,9,12,15,18,20]):
        print(title,'%.9f %.9f'%(z[:,i].mean(),sem(z[:,i])))
    a=z[z[:,0]==1,7:9]
    zmax=0
    for h in (4,16):
        y=z[z[:,0]==h,7:9]
        zmax=max(zmax,max(abs(y.mean(0)-a.mean(0))/np.maximum(np.hypot(sem(y),sem(a)),1e-10)))
    print('boost z max %.6f'%zmax)
    assert zmax<6 and z[:,[11,14,17]].max()<6
for d in (0,.25):
    u=1+d*(-1.)**np.arange(6)
    a=u[:-1]
    v=(u+np.roll(u,1))/2
    print('alternating, raw first, smooth first %.3f %.3f %.3f'%(d,pinned(a)[0],pinned(((v+np.roll(v,-1))/2)[:-1])[0]))
