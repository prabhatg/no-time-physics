"""Independent three-ray integral. Condition on two polar cosines, integrate azimuth exactly."""
import numpy as np
from scipy.stats import qmc
def moment(z):
    a,b,c,x,y=z.T
    # r=sqrt(a)/2, etc. PSD condition 1-2(r+s)+2rs(1-cos theta)>=0.
    def cap(a,b):
        u,v=np.sqrt(a),np.sqrt(b)
        return np.clip(1+2*(1-u-v)/(u*v),-1,1)
    p,q,h=cap(a,b),cap(a,c),cap(b,c)
    u,v=(p+1)*x-1,(q+1)*y-1
    k=np.sqrt((1-u*u)*(1-v*v))
    phi=1-np.arccos(np.clip((h-u*v)/np.maximum(k,1e-100),-1,1))/np.pi
    return np.mean((1+p)*(1+q)*phi/4)*6**1.5
for n in [14,17]:
    y=np.array([moment(qmc.Sobol(5,scramble=True,seed=348510+j).random_base2(n)) for j in range(16)])
    print(n,"triangle coefficient %.7f replicate_SE %.7f"%(y.mean(),y.std(ddof=1)/4))
