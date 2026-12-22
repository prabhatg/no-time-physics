"""Independent check on the empirical measure in locked.npz, keys c,s,d.
The free model integrates the experimental residual first, using lognormal cdf/pdf.
"""
import numpy as np
from scipy.special import ndtr, log_ndtr, ndtri_exp, roots_legendre
from scipy.optimize import brentq

frozen = np.load('locked.npz')
common, split, alpha = (frozen[key][:,j] for key,j in [('c',0),('s',0),('d',2)])
assert len(common)==len(split)==len(alpha)==8192
assert abs(np.median(common)-177.890983)<1e-6
assert abs(np.median(split)-177.792633)<1e-6
root = np.sqrt(2*np.pi)

def evaluate(x,sl,sr,r,c=common,s=split,n=72):
    # R=mass-observation is the mass-parameter error. Its two widths differ.
    a = (1.-r*r)**.5
    def normal_score(z):
        # Use the nearer tail to avoid subtracting small probabilities from one.
        width = np.where(z<0,sl,sr)
        return np.where(z<0,1.,-1.)*ndtri_exp(np.log(2*width/(sl+sr))+log_ndtr(-abs(z)/width))
    def likelihood(m,y=x):
        d=m-y
        g=normal_score(d)
        h=(g-r*alpha)/a
        density=2/(root*(sl+sr)*a)*np.exp(.5*(g*g-h*h-(d/np.where(d<0,sl,sr))**2))
        return density.mean(),ndtr(-h).mean()
    def free(k):
        pts,weights=roots_legendre(k)
        # Integrate L_m(m-x) p(m) by drawing R on each side of its mode.
        ans=np.zeros(3)
        for scale in (-sl,sr):
            for t,w in zip((pts+1)*7,weights*7):
                residual=t*scale
                g=normal_score(residual)
                h=(g-r*alpha)/a
                q=2*abs(scale)*w/(root*(sl+sr)*a)*np.exp(.5*(g*g-h*h-t*t))
                mass=x+residual
                u=np.log(mass/c)/.10
                ans+=[np.mean(q*np.exp(-.5*u*u)/(.10*root*mass)),np.mean(q*ndtr(u)),q.mean()]
        assert abs(ans[2]-1)<1e-10
        return ans[:2]
    free_est=free(n)
    assert np.max(np.abs(free_est-free(n+16)))<1e-11
    all_scores=np.array([likelihood(c),likelihood(s),free_est])
    z,p=all_scores.T
    lo,hi=[brentq(lambda t: likelihood(c,t)[1]-cut,120,240) for cut in (.025,.975)]
    def power(alt):
        mass=c*np.exp(alt)
        return likelihood(mass,lo)[1]+1-likelihood(mass,hi)[1]
    assert abs(power(0)-.05)<1e-10
    return [*z,*2*np.minimum(p,1-p),z[0]/z[1],z[0]/z[2],lo,hi,power(.070),power(-.070)]

print('tag r Zc Zs Zfree pc ps pfree Zc/Zs Zc/Zfree lo hi power+.07 power-.07')
for label,x,sl,sr in [('table4',172.79,1.70,1.52),('abstract',172.8,1.7,1.5),
                       ('CT14',173.,2.04,1.84)]:
    for r in ((0.,-.5,.5) if label!='CT14' else (0.,)):
        print(label,r,*['%.8f'%val for val in evaluate(x,sl,sr,r)])
