import numpy as np
from scipy.optimize import minimize_scalar,brentq,minimize,nnls
from torque import model,fit,d,s,gap,gs
from functools import lru_cache
def say(*a):print(*(f'{x:.8g}' if isinstance(x,(np.float64,float)) else x for x in a))
m=model(.00002,.5)
L=36.3296113
N=m(0)
@lru_cache(None)
def Y(l):return m(1/l)
g=fit(N)[0]
def deriv(t):return (m(0,t)-m(0,-t))/(2*t)
def second(t):return (m(0,t)-2*N+m(0,-t))/t**2
D=g[:,None]*deriv(.01)
C=second(.1)
assert np.linalg.norm(deriv(.02)-deriv(.01))<1e-6*np.linalg.norm(deriv(.02))
assert np.linalg.norm(C-second(.2))<2e-6*np.linalg.norm(C)
norm=np.array([np.interp(72,gap[np.argsort(gap)],row[np.argsort(gap)]) for row in C])
B=.0054*C/norm[:,None]
say('normalized Newton curvature 72, gain',*norm,*g)
def cols(x):return x.T[:,:,None]*np.eye(3)
def solver(mode,precision=1,weights=1,observed=d):
    # y_j shape (3,). Exact elimination of independent run offsets with Gaussian penalties.
    use=mode!='fixed'
    w=np.broadcast_to(np.asarray(weights,dtype=float),(len(gap),))
    Z=precision*np.sqrt(w[:,None])/s.T
    v=Z*D.T*gs[:,None]*use
    eta=np.sqrt(1+(v*v).sum(axis=1))
    W=(np.eye(3)-v[:,:,None]*v[:,None,:]/(eta*(1+eta))[:,None,None])*Z[:,None,:]
    def white(X):return (W@X).reshape(3*len(gap),-1)
    A=white(D.T[:,:,None]*.7*use)
    if mode in ('soft','free'):A=np.c_[A,white(cols(B))]
    na=A.shape[1]
    pri=np.eye(na)
    if mode=='free':pri[1:,1:]=0
    Q=np.linalg.qr(np.vstack((A,pri)),mode='reduced')[0]
    def transform(X):
        R=np.vstack((white(X),np.zeros((na,X.shape[2]))))
        return R-Q@(Q.T@R)
    t=transform(observed.T[:,:,None]).ravel()
    n=transform(cols(N))
    def profile(l):
        y=transform(cols(Y(l)))
        def score(a):
            X=n+a*y
            gh=np.linalg.lstsq(X,t,rcond=None)[0]
            if min(gh)<0:gh=nnls(X,t)[0]
            r=t-X@gh
            return r@r
        def info(a):
            X=n+a*y
            u=y@g
            r=u-X@np.linalg.lstsq(X,u,rcond=None)[0]
            return r@r
        return score,info
    return profile
def threshold(mode,l,weights=1):
    def goal(p):return solver(mode,p,weights)(l)[1](1/3)-225
    return brentq(goal,1,1e4)
for mode in ['fixed','gap','soft','free']:
    prof=solver(mode)
    null=prof(L)[0](0)
    say(mode,'Newton',null)
    for l in (14,16,35.63,L,36.8,38.6):
        obj,inf=prof(l)
        sd=1/np.sqrt(inf(0))
        op=minimize_scalar(obj,bounds=(-8*sd,8*sd),method='bounded')
        assert abs(op.x)<7.9*sd
        say(mode,'lambda alphaBest sigmaLin minChi dChiThird dChiUnitFromBest',l,op.x,sd,op.fun,obj(1/3)-null,obj(1)-op.fun)
        if mode=='fixed' and l==L:assert abs(obj(1/3)-null+2.4465)<.01
    def edge(l):
        obj,inf=prof(l)
        sd=1/np.sqrt(inf(0))
        return obj(1)-minimize_scalar(obj,bounds=(-8*sd,8*sd),method='bounded').fun-6.2
    critical=brentq(edge,32,55,xtol=.0003)
    say(mode,'critical delta6.2',critical)
    for a in (0,1/3):
        obj,_=solver(mode,observed=g[:,None]*(N+a*Y(L)))(L)
        assert obj(a)<1e-17 and obj(1/3-a)>0.01
    say(mode,'factor for 35.63 central 36.8 centralCut52',*(threshold(mode,l) for l in (35.63,L,36.8)),threshold(mode,L,gap>=52))
# Verify elimination by explicit design at fixed precision and free background.
def direct(alpha):
    V=np.c_[cols(N+alpha*Y(L)).reshape(-1,3),cols(B).reshape(-1,3),.7*D.T.ravel(),np.repeat(np.eye(95),3,axis=0)*(D*gs).T.reshape(-1,1)]
    X=np.vstack((V/s.T.reshape(-1,1),np.eye(V.shape[1])[6:]))
    t=np.r_[(d/s).T.ravel(),np.zeros(96)]
    r=t-X@np.linalg.lstsq(X,t,rcond=None)[0]
    assert abs(r@r-solver('free')(L)[0](alpha))<1.e-8
direct(0)
direct(1/3)
# Positive exposure, allocate fractional run equivalents by gap band.
q=np.digitize(gap,[80,170,400])
freq=np.bincount(q)/95
say('original fractions',*freq)
def weights(f):return (f/freq)[q]
for mode in ['soft','free']:
    p=threshold(mode,L)
    for j in range(3):
        def cost(f):return -solver(mode,p,weights(f))(L)[1](1/3)/225
        opt=minimize(cost,freq,method='SLSQP',bounds=[(.025,1)]*4,constraints={'type':'eq','fun':lambda f:sum(f)-1},options={'ftol':1e-10})
        assert opt.success
        f=opt.x
        p=threshold(mode,L,weights(f))
    say(mode,'fractions then factor 35.63 central 36.8',*f,*(threshold(mode,l,weights(f)) for l in (35.63,L,36.8)))
# Exploratory improvement and Jacobian checks, preserving the primary results.
base_gs=gs.copy()
D0=D.copy()
B0=B.copy()
# scale the independent and common error together through their derivative
for q in (2,5,10,20,50,100):
    D=D0/q
    B=B0.copy()
    say('gap improvement, factors gap soft free',q,*(threshold(mode,L) for mode in ('gap','soft','free')))
    B=B0/q
    say('all calibration improvement, factors soft',q,threshold('soft',L))
    if q==10:
        say('all calibration x10, soft at 35.63 central 36.8',*(threshold('soft',l) for l in (35.63,L,36.8)))
        say('gap x10, free at 35.63 central 36.8',*(threshold('free',l) for l in (35.63,L,36.8)))
B=B0
D=D0+g[:,None]*(m(1/L,.01)-m(1/L,-.01))/.06
say('use alternative slope gap soft free',*(threshold(mode,L) for mode in ('gap','soft','free')))
D=D0
# Direct noiseless rival. Full force evaluated at its inferred offsets by
# integrating the inherited transfer kernel separately at every recorded gap.
from torque import radial
dk=2.e-5
k=np.arange(dk/2,.5,dk)
K=[]
for n in (120,18,54):
    ri,ro,ta,tp=(13004,22998,98.58,54.33) if n==120 else (23505,25999,98.62,54.13)
    I=(radial(n,ro*k)-radial(n,ri*k))/k**2
    K.append(8*n*6.67430e-11*2e4**2*1e-15*I**2*dk/(9 if n==54 else 1)*np.expm1(-ta*k)*np.expm1(-tp*k)/k**2)
def full(delta):return np.array(K)@np.exp(-k[:,None]*(gap+delta))
assert np.max(abs(full(0)-N))<1e-12
for mode in ('gap','soft','free'):
    p=threshold(mode,L)
    V=np.c_[cols(N).reshape(-1,3),cols(B).reshape(-1,3)*(mode!='gap'),.7*D.T.ravel(),np.repeat(np.eye(95),3,axis=0)*(D*gs).T.reshape(-1,1)]
    pri=np.eye(V.shape[1])[6 if mode=='free' else 3:]
    X=np.vstack((p*V/s.T.reshape(-1,1),pri))
    t=g[:,None]*(N+Y(L)/3)
    a=np.r_[(p*t/s).T.ravel(),np.zeros(len(pri))]
    u=np.linalg.lstsq(X,a,rcond=None)[0]
    delta=.7*u[6]+gs*u[7:]
    pred=u[:3,None]*full(delta)+B*u[3:6,None]*(mode!='gap')
    stat=np.linalg.norm(p*(t-pred)/s)
    penalty=np.linalg.norm(pri@u)
    say(mode,'null mimic maxAbsDeltaUm commonUm maxB72 linear nonlinearTorque penalty nonlinearTotal',max(abs(delta)),.7*u[6],.0054*max(abs(u[3:6])),np.linalg.norm(X@u-a),stat,penalty,np.hypot(stat,penalty))
