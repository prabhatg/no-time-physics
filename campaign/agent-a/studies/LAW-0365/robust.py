"""Exploratory extension to a flat CPL background and supernova evolution."""
from sky import terms,np,D
from scipy.optimize import minimize
z=np.expm1(np.linspace(0,1.25,129))
def score(t,alpha,drift=False):
    om,w,wa=t[:3]
    sn,b,r=terms(om,128,w,wa)
    if alpha is None:alpha=t[3]
    x=np.array([1,alpha])
    return x@sn@x+b
for a in [0,1,None]:
    bounds=[(.10,.60),(-2.,-.35),(-4,2)]+([(-3,3)] if a is None else [])
    def obj(t):return score(t,a)
    out=[]
    for start in [[.31,-1,0],[.33,-.72,-1.1],[.29,-1.3,1.2]]:
        init=start+([0.] if a is None else [])
        res=minimize(obj,init,method='Nelder-Mead',bounds=bounds,
              options=dict(maxiter=1200,xatol=1e-7,fatol=1e-7))
        assert res.success
        out.append((res.fun,res.x))
    f,x=min(out,key=lambda row:row[0])
    print('CPL',a,'min',*( '%.5f'%v for v in [f,*x]),'starts',*('%.5f'%v[0] for v in out))
# add an independent z/(1+z) standardization drift, fixed geometry
from sky import curves
d,_,L=curves(z,.315)
X=np.stack([np.r_[1,5*np.log10(d)],np.r_[0,L],np.r_[0,z/(1+z)]])
W=X@np.array(D['128'])@X.T
best=-np.linalg.solve(W[1:,1:],W[1:,0])
print('fixed Ω and free drift: alpha, drift, sigma_alpha',*('%.7f'%v for v in [*best,np.sqrt(np.linalg.inv(W[1:,1:])[0,0])]))
for alpha in [0,1]:
    drift=-(W[2,0]+alpha*W[2,1])/W[2,2]
    q=np.r_[1,alpha,drift]
    print('alpha drift SN_chisq',alpha,'%.7f %.6f'%(drift,q@W@q))
