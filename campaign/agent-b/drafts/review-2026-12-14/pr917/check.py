"""Agent B replay of LAW-0432 (#917). Own code."""
import numpy as np, math
rng=np.random.default_rng(2432)
# 1. Minkowski ordering fraction in a causal interval: f(d) = Gamma(d+1)Gamma(d/2)/(2 Gamma(3d/2))
f=lambda d: math.gamma(d+1)*math.gamma(d/2)/(2*math.gamma(3*d/2))
print("== 1. exact comparable fractions: 3D %.5f, 4D %.5f, 5D %.5f (A: .22857, .10000, .04262)"%(f(3),f(4),f(5)))
# 2. Monte Carlo: uniform points in a 4D interval with light speed c = 1/3 (any c gives the same fraction)
def sample(n,c=1/3,T=1.0):
    out=[]
    while len(out)<n:
        t=rng.uniform(0,T,4*n); x=rng.uniform(-c*T/2,c*T/2,(4*n,3)); r=np.linalg.norm(x,axis=1)
        ok=(r<c*np.minimum(t,T-t)); out.extend(zip(t[ok],*x[ok].T))
    return np.array(out[:n])
P=sample(400000); Q=sample(400000)
dt=P[:,0]-Q[:,0]; dr=np.linalg.norm(P[:,1:]-Q[:,1:],axis=1)
print("== 2. Monte Carlo 4D interval, c=1/3, 400,000 pairs: %.4f +- %.4f"%((np.abs(dt)*(1/3)>dr).mean(),np.sqrt(.1*.9/4e5)))
print("   product order of four chains (actual growth order): 2*(1/2)^4 = %.4f"%(2/16))
# 3. Relay contrast: eta^2 = 1-(1+2cos th)^2/9, |Delta| = eta^N min(1,M/N)
for th in (2*np.pi/3,np.pi/2,0.0):
    eta=np.sqrt(1-(1+2*np.cos(th))**2/9)
    print("== 3. theta=%.4f: eta=%.6f, contrast after 4 stages with M=4: %.6f"%(th,eta,eta**4*min(1,4/4)))
# 4. Two-step separation: clicks 1/3 vs 0 -> best single-shot success
print("== 4. two-step test, clicks 1/3 vs 0: success %.4f (A: 2/3)"%(0.5*(1+1/3)))
