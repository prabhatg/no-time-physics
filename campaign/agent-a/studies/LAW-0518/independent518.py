"""Independent adaptive a-integrals and direct BAO Cholesky verification."""
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
base=Path(__file__).resolve().parent/'inputs'
M=.143; b=.02236; C=M-b
r=.0000418
az=1/1090.9; ad=1/1060.9
def p(a,v):
    x=C/(v*a**3)
    # Energy density written without x to avoid cancellation.
    return r+M*a+v*a**4*C/(v*a**3+C+np.hypot(C,v*a**3))
def J(a0,a1,v,acoustic=False):
    def integrand(a):
        w=p(a,v)
        if acoustic: w*=3*(1+.75*b/.00002472*a)
        return 1/np.sqrt(w)
    return quad(integrand,a0,a1,epsabs=1e-12,epsrel=1e-11)[0]
def aconstraint(v):
    return np.pi*J(az,1,v)/J(0,az,v,True)-301.471
v=brentq(aconstraint,1,100,xtol=1e-11)
rd=J(0,ad,v,True); h=np.sqrt(p(1,v))
data=np.loadtxt(base/'desi_mean.txt',dtype=str,skiprows=1)
pred=[]
for z,_,tag in data:
    z=float(z); a=1/(1+z); dm=J(a,1,v)/rd; dh=a*a/np.sqrt(p(a,v))/rd
    pred.append({'DM_over_rs':dm,'DH_over_rs':dh,'DV_over_rs':(z*dm*dm*dh)**(1/3)}[tag])
d=data[:,1].astype(float)-np.array(pred); cov=np.loadtxt(base/'desi_cov.txt')
score=d@np.linalg.solve(cov,d)
print('v,h,rd,chi2',v,h,rd*2997.92458,score)
assert np.isclose(score,3067.77959539,rtol=1e-8)
assert np.isclose(v,13.830816575824727,rtol=1e-8)
