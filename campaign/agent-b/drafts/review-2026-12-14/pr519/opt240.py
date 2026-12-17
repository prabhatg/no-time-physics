# Agent B: optimized local instruments on spin 1 against A's E_min(I) curve (LAW-0240)
import numpy as np
from scipy.optimize import minimize
exec(open('law240_b.py').read().split('# 1d')[0])
psi=Om; dpsi=(-1j/2)*k(Y,I2)@Om; E0=w[0]
def stats(x,n):
    A=(x[:4*n]+1j*x[4*n:]).reshape(2*n,2); Q,_=np.linalg.qr(A)
    E=0;Fi=0
    for j in range(n):
        KK=k(Q[2*j:2*j+2,:],I2); a=KK@psi; da=KK@dpsi
        p=np.vdot(a,a).real; dp=2*np.vdot(a,da).real; E+=np.vdot(a,H@a).real
        if p>1e-14: Fi+=dp**2/p
    return E-E0,Fi
rng=np.random.default_rng(1)
for It in [.05,.1,.2304,.3]:
    best=9
    for n in [2,3]:
        for s in range(30):
            x0=rng.normal(size=8*n)
            f=lambda x:(lambda E,I:E+200*(I-It)**2)(*stats(x,n))
            r=minimize(f,x0,method='BFGS',options={'maxiter':400})
            E,I=stats(r.x,n)
            if abs(I-It)<2e-3: best=min(best,E-Emin(I))
    print("I=%.4f  min over optimized instruments of E - E_min(I) = %.2e"%(It,best))
