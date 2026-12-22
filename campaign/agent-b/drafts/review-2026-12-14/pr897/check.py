"""Agent B replay of LAW-0422 (#897): cube amplitude and the five-point diameter ratio. Own code."""
import math, itertools as it, numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(422)
print("== 1. Kirchhoff cube: launch on one bond from 000, amplitude reaching 111 after three traversals")
t=2/3   # transmission at a degree-3 junction (reflection -1/3)
print(" shortest routes from bond 000->100 to 111: 2, each with two onward transmissions -> 2*(2/3)^2 = %.6f (A: 8/9 = %.6f)"%(2*t*t,8/9))
print("== 2. Five points in R^3 with every separation >= 1: smallest possible largest separation")
def diam_ratio(x):
    p=x.reshape(5,3); d=[np.linalg.norm(p[i]-p[j]) for i,j in it.combinations(range(5),2)]
    return max(d)/min(d)
best=9
for _ in range(400):
    x0=rng.normal(size=15)
    r=minimize(diam_ratio,x0,method='Nelder-Mead',options=dict(maxiter=20000,xatol=1e-10,fatol=1e-12))
    best=min(best,r.fun)
print(" numerical minimum of (largest/smallest) over 400 starts: %.5f (A: >= 1.3093)"%best)
print(" known shapes: square pyramid %.4f, triangular bipyramid %.4f"%(math.sqrt(2),2*math.sqrt(2/3)))
print("== 3. Seventeen or more perfect rounds out of 24 at p <= 1/2 per round")
from math import comb
print(" P(X >= 17) = %.5f (A: .03196)"%(sum(comb(24,k) for k in range(17,25))/2**24))
