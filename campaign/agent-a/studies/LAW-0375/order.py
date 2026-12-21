"""Independent 0375 order and modulation instrument. Run python -B order.py."""
from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.stats import beta
from flint import arb as A, acb as C, ctx

ctx.prec = 160
N = 4096
RNG = np.random.default_rng(375271)
DIV = np.array([16., 4., 1.])
CASES = ((1.,1.), (1.04,1.), (1.,1.05), (1.04,1.05))


def draw(lo, hi):
    return RNG.uniform(lo, hi, N)


def electronics():
    # Unknown launch/receiver delays plus separate electronics per band.
    amp = RNG.uniform(.8,1.1,(N,4,2))
    angle = RNG.uniform(-np.pi,np.pi,(N,4,2))
    delay = RNG.uniform(0,30,(N,1,2))
    return amp*np.exp(1j*angle), delay


def block(d, r, kap, v, w, span, src, rec):
    om = np.column_stack((np.zeros(N),w))
    def transform(e):
        return e[0]*np.exp(1j*om[:,:,None]*e[1])
    z = .45*transform(src)[:,:,:,None]*transform(rec)[:,:,None,:]
    x = r[:,None,None]+d[:,None,None]*(1-np.eye(2))
    k = np.sqrt((om/v[:,None])**2-kap[:,None]**2+0j)
    z *= np.exp(1j*k[:,:,None,None]*x[:,None,:,:])/x[:,None,:,:]
    assert np.max(abs(z)) < 1
    ticks = 2*np.pi/w
    unit = np.ones(N)
    times = np.column_stack((unit, (ticks/DIV)**4))
    places = np.column_stack((unit,span**4,(span**2-d**2)**2))
    return times, places, z, ticks


def quadrature(z, budget):
    means = budget*np.stack((1+z.real,1-z.real,1+z.imag,1-z.imag), axis=0)
    return RNG.poisson(means)


def closure(q):
    z = (q[0]-q[1])+1j*(q[2]-q[3])
    return z[:,:,0,0]*z[:,:,1,1]/(z[:,:,0,1]*z[:,:,1,0])


def duration(t):
    return (t[:,1:]/t[:,0:1])**.25*DIV


def length(s):
    return np.sqrt((np.sqrt(s[:,1])-np.sqrt(s[:,2]))/np.sqrt(s[:,0]))


def fit(ticks, d, train):
    """Only DC and L response events. E and H time marks are available."""
    r0, rl = closure(train).T
    h = np.log(abs(r0/rl))/2
    k = (-np.angle(rl)/2)%np.pi
    u = np.hypot(h,k)
    te, tl, th = ticks.T
    speed = (2*np.pi/tl)*d/u
    pars = np.column_stack((h/d,speed,(2*np.pi/tl)*h/u))
    pars[h<=0] = np.nan
    e = np.sqrt(h**2-(u*tl/te)**2)
    phase = -2*np.sqrt((u*tl/th)**2-h**2)
    delay = -2*k*tl/th
    return pars, e, phase, delay, rl


def rel(read, truth, tol):
    return np.abs(read/truth-1)<=tol


def score(times, places, z, ticks, d, truth, budget):
    p = duration(RNG.poisson(times*budget))
    x = length(RNG.poisson(places*budget))
    fitpars, e, phase, delay, rl = fit(p,x,quadrature(z[:,[0,2]],budget))
    # Withheld response draws are generated only after fitting.
    re, rh = closure(quadrature(z[:,[1,3]],budget)).T
    def high(pred):
        return np.isfinite(rh) & (abs(rh)>0) & (abs(np.angle(rh*np.exp(-1j*pred)))<=.05)
    checks = np.column_stack((rel(p,ticks,.005).all(axis=1),rel(x,d,.005),
                              rel(fitpars,truth,.02).all(axis=1),
                              abs(np.log(abs(re/rl))/2-e)<=.02,high(phase)))
    return np.column_stack((checks,checks.all(axis=1),high(delay))), p[:,1], x


def ci(ok):
    m = int(ok.sum())
    alpha = .05/(2*96)
    lo = beta.ppf(alpha,m,N-m+1) if m else 0
    hi = beta.isf(alpha,m+1,N-m) if m<N else 1
    return f"{m}[{lo:.6f},{hi:.6f}]"


def bounds():
    # Outward endpoint tests, no sampled-value inference.
    hmin,hmax=A(".67")*A(".72"),A(".84")*A(".84")*A("1.05")
    assert A(".4") < A(".67")*A(".8")
    assert A("1.28")/A("1.04") > A(".84")*A(".96")
    assert A("1.55")/A(".8")*A(".84")*A("1.05") < A.pi()
    assert A(".72")*((A("4.8")/A("1.04")/A(".96"))**2-A(".84")**2).sqrt() > A.pi()
    # Phase separation D = 2 d kappa^2 (f^2-1)/(kH+f kL).
    fmin,fmax=A("4.8")/A("1.55"),A("5.5")/A("1.28")
    kHmin=((A("4.8")/A("1.04")/A(".96"))**2-A(".84")**2).sqrt()
    kLmin=((A("1.28")/A("1.04")/A(".96"))**2-A(".84")**2).sqrt()
    small=A(".72")*A(".67")**2*(fmin**2-1)/(A("5.5")/A(".8"))
    large=2*A(".84")*A("1.05")*A(".84")**2*(fmax**2-1)/(kHmin+fmin*kLmin)
    assert small>A(".39") and large<2*A.pi()-A(".39")
    print("Arb: h min/max",hmin.str(7),hmax.str(7))
    print("Arb: noiseless H phase gap lower/upper",small.str(8),large.str(8))


def twin():
    # A constructive conditional witness, without imposing a prior on nuisance gains.
    t = np.full(N,1.)
    w = np.tile([.36,1.4,5.1],(N,1))
    src, rec = electronics(), electronics()
    src = (src[0]/abs(src[0]),src[1])
    rec = (rec[0]/abs(rec[0]),rec[1])
    q = block(.8*t,.85*t,.75*t,.88*t,w,1.1*t,src,rec)
    for a,b in CASES[1:]:
        p = block(.8*b*t,.85*b*t,.75*t/b,.88*t*b/a,w/a,1.1*b*t,
                  (src[0]*b,a*src[1]),(rec[0],a*rec[1]))
        p[0][:,1:] /= a**4
        p[1][:,1:] /= b**4
        assert max(np.max(abs(p[i]-q[i])) for i in range(3)) < 2e-13
        print("twin",a,b,"all rate discrepancies < 2e-13")



def fir_rival():
    """Added after scoring. Real causal seven-tap interpolation in complex balls."""
    freqs = list(map(A, ["0",".36","1.4","5.1","-.36","-1.4","-5.1"]))
    I = C(0,1)
    def node(f):
        return (I*f).exp()
    def field(f,r):
        k = C((f/A(".88"))**2-A(".75")**2).sqrt()
        out = (I*k*r).exp()/r
        return out.conjugate() if f<0 else out
    def taps(r):
        coeff = [C(0)]*7
        for f in freqs:
            poly = [field(f,r)/node(f*r)]
            for g in freqs:
                if f is g:
                    continue
                poly = [(x-node(g)*y)/(node(f)-node(g))
                        for x,y in zip([C(0)]+poly,poly+[C(0)])]
            coeff = [x+y for x,y in zip(coeff,poly)]
        assert all(c.imag.contains(0) and c.rad()<A("1e-30") for c in coeff)
        return [c.real for c in coeff]
    def fitted(f,r,h):
        return sum(a*node(f*(r+i)) for i,a in enumerate(h))
    near,far = A(".85"), A("1.65")
    short,long = taps(near),taps(far)
    for r,h in [(near,short),(far,long)]:
        for f in freqs:
            assert abs(fitted(f,r,h)-field(f,r))<A("1e-26")
        print("causal transfer at r",float(r),"taps",*(f"{float(c):.7g}" for c in h))
    q = A(1)
    difference = abs((fitted(q,near,short)/fitted(q,far,long))**2
                     -(field(q,near)/field(q,far))**2)
    print("extra omega 1 closure difference",difference.str(10))


def additional_baseline(unit):
    # Primary classification compared unperturbed against itself in the first cell.
    # Additional independent null comparison, descriptive only.
    times,places = unit[:2]
    for B in (10**4,10**6,10**9):
        def independent():
            return (duration(RNG.poisson(times*B))[:,1],length(RNG.poisson(places*B)))
        p,x = independent()
        rp,rx = independent()
        good = ((p/rp>0)&(p/rp<=1.02)&(x/rx>0)&(x/rx<=1.025))
        print("additional independent null classifications", B, int(good.sum()))


def main():
    print("plan",sha256(Path("orderplan.md").read_bytes()).hexdigest())
    bounds()
    d,r,kap,v = draw(.72,.84),draw(.7,1),draw(.67,.84),draw(.8,.96)
    w = np.column_stack((draw(.31,.4),draw(1.28,1.55),draw(4.8,5.5)))
    span = draw(1,1.2)
    src,rec = electronics(),electronics()
    truth = np.column_stack((kap,v,kap*v))
    print("B a b | T D parameters E H joint delayH classify | count[lo,hi]")
    for B in (10**4,10**6,10**9):
        for a,b in CASES:
            latent = block(b*d,b*r,kap,v,w/a,b*span,src,rec)
            checks,p,x = score(*latent,b*d,truth,B)
            if a==b==1:
                rp,rx = p,x
            pa,xb = p/rp,x/rx
            cls = (np.isfinite(pa)&np.isfinite(xb)&(pa>0)&(xb>0)
                   &((pa>1.02)==(a>1))&((xb>1.025)==(b>1)))
            print(B,a,b,*(ci(q) for q in np.column_stack((checks,cls)).T))
    twin()
    fir_rival()
    additional_baseline(block(d,r,kap,v,w,span,src,rec))


if __name__ == "__main__":
    with np.errstate(invalid="ignore",divide="ignore"):
        main()
