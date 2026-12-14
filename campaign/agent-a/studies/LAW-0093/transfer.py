"""Post-score diagnostics. Two calibration pilots outside the scored sidebands."""
import numpy as np, cmath, itertools
from extra_predict import run,pairs,poles
import json
T={(j,w):np.array(A) for j,w,A in json.load(open('seven.json'))}
def pilot(x,p):
    z=cmath.exp(1j*np.arccos(-x/2))
    energies=[0,.2,-.2,.5,-.5,.8,-.8]
    v=np.sqrt(np.r_[.25,np.repeat(np.array(p,float)/2,2)])
    s=v@np.linalg.solve(x*np.eye(7)-np.diag(energies),v)
    return (1+s/z)/(1+s*z)
for j,p in enumerate(pairs):
    for eps in [(0,0),*itertools.product([-.001,.001],repeat=2)]:
        M=[[1,1,1]]
        b=[1]
        for x,e in zip([.4,.7],eps):
            z=cmath.exp(1j*np.arccos(-x/2))
            r=pilot(x,p)*cmath.exp(1j*e)
            M.append([x/(x*x-float(a)**2) for a in poles])
            b.append(((1-r)/(z*r-1/z)).real-.25/x)
        fit=np.linalg.solve(M,b)
        err=np.array([abs(run(fit,w)-T[j,w]) for w in [0,.1,.3,.6,1]])
        print(j,eps,fit,'worst',err.max(),'third .6',err[3,2,5],'failed rows',(err.max(2)>.01).sum())
