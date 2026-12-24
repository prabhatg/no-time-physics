import numpy as np
def F(x,r): return 0.5*sum((1+s*r*x)**2*max(1+s/x,0)**2.5 for s in (1,-1))
xs=np.logspace(-3,3,20001); v=np.array([F(x,-1)/6 for x in xs])
print("r=-1 scalar/GR (STF): x=.01 %.4g  .1 %.4g  .5 %.4g  .9 %.4g  1 %.4g 1.1 %.4g 2 %.4g 10 %.4g"%tuple(F(x,-1)/6 for x in [.01,.1,.5,.9,1,1.1,2,10]))
# ratio within pulsar 90% window around 0.999963 (+-0.000204)?
ok=xs[np.abs(v-1)<0.000204]; print("x values where r=-1 gives ratio within J0737 window:", ok.min() if ok.size else None, ok.max() if ok.size else None)
print("r=+1 at x=.01:",F(.01,1)/6)
from scipy.optimize import brentq
g=lambda x:F(x,-1)/6-1
a=brentq(g,0.1,0.5); b=brentq(g,2,10); print("circular roots x=%.5f and %.5f, ratio %.3f; J0737/B1913 orbital freq ratio %.3f"%(a,b,b/a,7.751938/2.454))
