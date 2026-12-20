"""Exploratory. Infer branching using two displaced spectra only. Attack with a derivative operator."""
from decay import dual,solve,rates,v,p0,M
import numpy as np
from scipy.linalg import eigvalsh
D=.000331173701485
print("k dl du ratio slopeBR treeBR derivativeRivalBR")
for k in [0.,.25,1.,-.5,dual]:
    K=np.array([[1.,-k],[-k,1+k*k]])
    def read(eps):
        return eigvalsh([[1+v*(1+eps*D/p0),-1.],[-1.,1.]],K)
    def infer(h):
        a,b=(read(h)-read(-h))/(2*h)
        l,u=read(0)
        # Only displaced eigenvalues, unperturbed masses and parent energy
        pl=np.sqrt(M*M/4-l)
        pm=np.sqrt((M*M-l-u)**2-4*l*u)/(2*M)
        return a,b,b/a,2*pm*b/(2*pm*b+pl*a)
    a,b,r,B=infer(.05)
    assert max(abs(np.array(infer(.025))-infer(.05)))<2e-7
    t=rates(*solve(k)[:2])
    F=(t[1]+t[2])/sum(t)
    # -d Box X * (L*H+H*L) in V, d chosen to double mixed amplitude on shell
    rival=(4*t[1]+4*t[2])/(t[0]+4*t[1]+4*t[2])
    assert abs(B-F)<2e-7 and abs(rival-F)>.05
    print(*('%.9g'%x for x in (k,a,b,r,B,F,rival)))
