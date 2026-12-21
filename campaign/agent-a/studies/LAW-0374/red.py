"""Run python -B red.py from this directory. No network or external data."""
from math import comb, factorial as fac
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.stats import beta
from flint import arb as R, ctx

ctx.prec = 180
T, H, a, b = R(1)/40, R(1)/5, R(1)/125, R(1)/500
rng = np.random.default_rng(374790)
n = 4096


def cert(x):
    assert x.rad() < R("1e-28") * max(1, abs(x))
    return float(x)


def intervals(bg):
    yield R(0), R(0), R(0)
    yield R(1), R(1), R(0)
    yield R(0), R(1), -H if bg == "dS" else R(0)
    yield R(0), R(0), R(3)/5
    for e in (-1, 1):
        for s in (-1, 1):
            for c in (s, -s):
                yield e*T/2, (s+c)*3*T/20, R(3)*(s-c)/(10*e)


def volume(bg, t, x, v):
    """Volume divided by pi T^4/24."""
    g = 1-v**2
    if bg == 'flat':
        return g**2
    if bg == 'dS':
        u = (H*T)**2*g/(4*(1-H*t)**2-(H*T)**2)
        return 32*((1+u).log()-u/(1+u))/(H*T)**4
    h = [R(1)]
    for _ in range(4):
        p = [R(0)]*(len(h)+2)
        for i, w in enumerate(h):
            for j, k in enumerate((1+a*x+b*x*x, a+2*b*x, b)):
                p[i+j] += w*k
        h = p
    avg = R(0)
    for m in range(0, 9, 2):
        for j in range(0, m+1, 2):
            factor = R(12)*comb(m,j)*fac(j)*fac(3+m-j)/(fac(4+m)*(m-j+1)*(m-j+3))
            avg += h[m]*(T/2)**m*v**j*factor
    return g**2*avg


def targets(bg, tags):
    def elapsed(t, x, v):
        base = (1-v**2).sqrt()
        if bg == 'flat':
            return base
        if bg == 'dS':
            return base*((1-H*(t-T/2))/(1-H*(t+T/2))).log()/(H*T)
        return base*(1+a*x+b*(x*x+v*v*T*T/12))
    lengths = R(3)/5*(1+(b*(3*T/10)**2/3 if bg == 'static' else 0))
    d = [elapsed(*tag) for tag in tags[:4]]
    return [k/d[0] for k in d[1:]+[lengths]]


def decode(counts):
    y = np.sqrt(counts)
    with np.errstate(divide='ignore', invalid='ignore'):
        dx2 = (y[:,4::2]-y[:,5::2]).mean(axis=1)
        return np.sqrt(np.column_stack((y[:,1:4],dx2))/y[:,0:1])


def interval(k):
    q = .05/(2*75)
    lo = beta.ppf(q,k,n-k+1) if k else 0
    hi = beta.isf(q,k+1,n-k) if k<n else 1
    return f"{k} [{lo:.7f},{hi:.7f}]"


print("plan", sha256(Path('redplan.md').read_bytes()).hexdigest())
print("Order: pulse, fixed radius, moving, spacelike, joint")
for bg in ("flat","static","dS"):
    tags = list(intervals(bg))
    tar = targets(bg,tags)
    truth = np.array(list(map(cert,tar)))
    for model in (["flat"] if bg=="flat" else [bg,"flat"]):
        v = [volume(model,*tag) for tag in tags]
        means = np.array(list(map(cert,v)))
        r = [z.sqrt() for z in v]
        limit = [(z/r[0]).sqrt() for z in r[1:4]]
        limit.append((sum(r[i]-r[i+1] for i in range(4,12,2))/(4*r[0])).sqrt())
        print(bg, "homogeneous" if bg==model else "inverse density")
        print("targets", *(f"{z:.12g}" for z in truth))
        print("limit relative errors", *(f"{cert(p/t-1):.8g}" for p,t in zip(limit,tar)))
        print("expected retained / budget", f"{sum(means):.10g}")
        for budget in (100,10**6,10**9):
            sample = rng.poisson(means*budget, (n,len(tags)))
            out = decode(sample)
            ok = (abs(out/truth-1)<=.001) & np.isfinite(out)
            k = np.column_stack((ok,ok.all(axis=1))).sum(axis=0)
            print(budget, *(interval(m) for m in k))
print("Illustrative equal-end counts per leg for one ratio SD")
for label,err in [("Pound-Rebka",R(".51e-15")/2), ("GPA",R("4e-10")*R("70e-6")),
                  ("Galileo D",R("2.5e-11")*R("2.48e-5")),
                  ("Galileo H",R("2.5e-11")*R("3.1e-5"))]:
    print(label, f"{cert(1/(8*err**2)):.6g}")
