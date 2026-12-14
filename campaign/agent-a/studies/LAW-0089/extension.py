import numpy as np,json
import cases as c
from balance import modes,pooled
from scipy.optimize import brentq
extra=[(0,-1,.42),(1,1,1.22),(1,-1,.27)]
factors=[.06,.42,2.8,22.]
def calibration(s):
    # Eliminate the exponential launch pole via the Laplace shift.
    a,d,*_=modes(0,(0,1,0,1),straight=True)
    x=s*c.launch[2]
    return float(((d[:,0]/(x+a)).sum()*(c.launch[0]+x)/c.launch[0]).real*c.launch[0]/(c.launch[0]+c.launch[2]))
def recover(p):
    return brentq(lambda r:calibration(r)-p,.001,100.,xtol=1e-13)
def forecast(g,p):
    scale=recover(p)
    return pooled([modes(i,(*g,scale)) for i in range(3)])
if __name__=='__main__':
    pilots=[calibration(s) for s in factors]
    weights=[(p-pilots[-1])/(pilots[0]-pilots[-1]) for p in pilots[1:-1]]
    print(json.dumps([pilots,weights,[[forecast(g,p) for p in pilots] for g in extra]],separators=(',',':')))
