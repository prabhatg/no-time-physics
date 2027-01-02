"""Independent LAW-0517 background geometry only. Integrate in scale factor.

Run with Python 3 + NumPy + SciPy. Inputs are read *after* acoustic
calibration. The first positional argument may point to the input directory.
"""
from math import sqrt, pi, log, exp
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import chi2, norm

root = Path(__file__).resolve().parent
folder = Path(sys.argv[1]) if len(sys.argv)>1 else root
if len(sys.argv)==1 and not (root/'desi_mean.txt').is_file():
    folder = root.parent/'campaign/agent-a/studies/LAW-0517'
wm, wb, wr, wg = .1430, .02236, .0000418, .00002472
wc = wm - wb
astar, adrag = 1/1090.9, 1/1060.9
B = 9*wb/(4*wg)
goal = 301.471

def summary(label, *vals):
    print(label, *('%.10g'%x for x in vals))

def integrate(f, left, right):
    val, err = quad(f, left, right, epsabs=1.e-13, epsrel=5.e-13,limit=300)
    assert err < 1.e-10 * val
    return val

def scale(v,kind):
    # P = a^4 H^2 / (100 km/s/Mpc)^2, avoiding all negative powers.
    def inv(a):
        u = v * a**3 / wc
        f = 2*sqrt(u)/(1+u) if kind=='record' else 1.
        Q = a**3.7 if kind=="rolling" else a**4*f
        return 1/sqrt(wr + wm*a + v*Q)
    def S(a):
        return integrate(lambda s: inv(s)/sqrt(3+B*s), 0., a)
    def D(a):
        return integrate(inv,a,1.)
    return inv, S, D

def calibrate(kind):
    def angular(logv):
        _, S, D = scale(exp(logv),kind)
        return pi * D(astar) / S(astar)
    assert angular(-12)>goal>angular(8)
    v = exp(brentq(lambda t: angular(t)-goal,-12,8,xtol=1.e-13))
    inv,S,D = scale(v,kind)
    R=sqrt(wm)*D(astar)
    assert abs(pi*D(astar)/S(astar)-goal)<1.e-8
    summary(kind+'_v_h_R_rdMpc',v,1/inv(1.),R,S(adrag)*2997.92458)
    if kind=='record':
        x = wc/v
        # w_X = -1 + d ln f/d ln rho_c. Local CPL tangent only.
        summary('x0_zcross_w0_waTangent',x,x**(-1/3)-1,-1+(1-x)/(2*(1+x)),-3*x/(1+x)**2)
    return inv,S,D

def predictions(model, z, labels):
    inv,S,D=model
    rd=S(adrag)
    res=[]
    for redshift,label in zip(z,labels):
        a=1/(1+redshift)
        dm=D(a)/rd
        dh=a*a*inv(a)/rd
        vals={'DM':dm,'DH':dh,'DV':(redshift*dh*dm*dm)**(1/3)}
        res.append(vals[label.split('_')[0]])
    return np.array(res)

def main():
    summary('high_v_angular_bound',4*pi*sqrt((1+(wm+wr/astar)/(.2*wc))*(3+B*astar)))
    fits = {k:calibrate(k) for k in ('constant','record','rolling')}
    z,y=np.loadtxt(folder/'desi_mean.txt',usecols=(0,1),unpack=True)
    labels=np.loadtxt(folder/'desi_mean.txt',dtype=str,usecols=2,skiprows=1)
    cov=np.loadtxt(folder/'desi_cov.txt')
    assert len(labels)==len(y)==len(z)==13 and cov.shape==(13,13)
    assert np.allclose(cov,cov.T,atol=1.e-12) and np.min(np.linalg.eigvalsh(cov))>0
    def square(r):
        return r @ np.linalg.solve(cov,r)
    pred={k:predictions(f,z,labels) for k,f in fits.items()}
    scores=[]
    for k,p in pred.items():
        s=square(p-y)
        scores.append(s)
        summary(k+'_chi2_p13',s,chi2.sf(s,13))
        # Positive common BAO calibration rescaling, unconstrained optimum.
        b=p@np.linalg.solve(cov,y)/square(p)
        assert b>0
        summary(k+'_rescale_profilechi2_p12',b,square(b*p-y),chi2.sf(square(b*p-y),12))
    for j,other in [(0,'constant'),(2,'rolling')]:
        diff=square(pred['record']-pred[other])
        delta=scores[1]-scores[j]
        zLR=(diff-delta)/(2*sqrt(diff))
        summary('record_minus_'+other+'_chi2_d2_simplepower01_zLR_pLR',
                delta,diff,norm.cdf(sqrt(diff)-norm.ppf(.99)),zLR,norm.sf(zLR))
    print('index kind redshift observed constant record rolling')
    for j,(t,zz,yy,cc,rr,ww) in enumerate(zip(labels,z,y,pred['constant'],pred['record'],pred['rolling'])):
        summary(str(j)+' '+t,zz,yy,cc,rr,ww)

if __name__=='__main__':
    main()
