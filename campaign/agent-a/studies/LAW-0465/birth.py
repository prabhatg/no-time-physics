"""Profile cost at equal charge, continued on the dense spherical branch of 0456."""
from radial import *
from functools import lru_cache
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
@lru_cache(None)
def profile(t,tight=False):
    return lump(t,1e-8 if tight else 1e-6,801 if tight else 401)
def invert(c,i,tight=False):
    t=brentq(lambda t:profile(t,tight)[i]-c,.07,.65,xtol=2e-10)
    return profile(t,tight)
def compare(x,tight=False):
    W,B,D,n,h=state(x)
    k,g=band(x)
    Q=cell(x)
    A=invert(Q,1,tight)
    H=invert(h,3,tight)
    y=(Q/H[1])**(1/3)
    assert A[3]<sqrt(1.5) and A[3]>h
    return np.array([x,k,g,Q,h,A[3],A[4],(A[3]-h)*Q,H[1],H[1]/Q,y,growth(x,k*y)/g])
out('x k rate cell h E/Q Rhalf energy_short Q_required ratio k_threshold/k_peak growth_ratio')
for x in (xc,1/3,.54):
    a=compare(x)
    b=compare(x,True)
    assert np.allclose(a,b,rtol=3.e-6)
    out(*b)
    Q=cell(x)
    for factor in (2,3):
        c=invert(Q*factor,1)
        out('cluster size, cost, budget minus cost, relative growth',factor,c[3],state(x)[4]-c[3],growth(x,band(x)[0]*factor**(-1/3))/band(x)[1])
for t in (.15,.3,.5):
    out('0456 replay',t,*profile(t,True)[:5])
# Scan an interior interval. Interpolate log charge as function of E/Q.
for count in [41,81]:
    tab=np.array([profile(float(t)) for t in np.linspace(.07,.65,count)])
    assert np.all(np.diff(tab[:,1])<0) and np.all(np.diff(tab[:,3])>0)
    model=CubicSpline(tab[:,3],np.log(tab[:,1]),extrapolate=False)
    def ratio(x):return np.exp(model(state(x)[4]))/cell(x)
    xgrid=np.linspace(.10,.666,1001)
    peaks=ratio(xgrid)
    assert np.isfinite(peaks).all()
    intervals=xgrid[:-1][np.diff(np.sign(peaks-1))!=0]
    assert len(intervals)==2
    bounds=[brentq(lambda x:ratio(x)-1,l,l+.00057) for l in intervals]
    peak=minimize_scalar(lambda x:-ratio(x),bounds=tuple(bounds),method='bounded')
    out('scan',count,'window, peak x, peak ratio',*bounds,peak.x,-peak.fun)
    if count==41:old=np.r_[bounds,peak.x,-peak.fun]
    else:assert max(abs(old-np.r_[bounds,peak.x,-peak.fun]))<3.e-5
for x in bounds:
    H=invert(state(x)[4],3)
    out('direct root ratio',x,H[1]/cell(x))
    assert abs(H[1]/cell(x)-1)<1e-5
from history import sweep
for x in [xc,1/3]:
    k,g,Q=sweep(x,2/3)
    R=invert(Q,1)
    out('integrated x Q cost spare',x,Q,R[3],state(x)[4]-R[3])
    assert R[3]<state(x)[4]
A=invert(cell(xc),1,True)
s=1+quad(lambda z:2*(1-z)*(sqrt(1+4*(4*(3*z-2)*(3-3*z))**4)-1),2/3,1)[0]
out('fixed Q dE/deta at zero, tension ratio at eta=4',A[-1],s)
assert A[-1]>0 and s>1
