"""Independent sky rotation test. Limits are summaries, not independent raw samples."""
import csv,math,statistics,itertools
import numpy as np
from math import sqrt,pi
EP=1.22089e19 # GeV
norm=1/(2*EP*sqrt(105))
Z=statistics.NormalDist()
def load(group):
    with open('optical.csv') as f:
        return np.asarray([[float(r[k] or 0) for k in ('ra_deg','dec_deg','z','limit_GeV_inv','p_percent','s_percent')]
                           for r in csv.DictReader(f) if r['group']==group])
def unit(a,d):
    a,d=np.radians(a),np.radians(d)
    return np.column_stack([np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)])
def modes(u):
    x,y,z=u.T
    lo=np.column_stack([np.ones(len(u)),sqrt(3)*u,sqrt(15)*x*y,sqrt(15)*y*z,sqrt(15)*x*z,
                        sqrt(15)/2*(x*x-y*y),sqrt(5)/2*(3*z*z-1)])
    hi=np.column_stack([sqrt(7)/2*z*(5*z*z-3),sqrt(21/8)*x*(5*z*z-1),sqrt(21/8)*y*(5*z*z-1),
                        sqrt(105)/2*z*(x*x-y*y),sqrt(105)*x*y*z,sqrt(35/8)*x*(x*x-3*y*y),sqrt(35/8)*y*(3*x*x-y*y)])
    g=u@u.T
    assert np.max(abs(hi@hi.T-7*(5*g**3-3*g)/2))<1e-12
    assert np.max(abs(lo@lo.T-(1+3*g+5*(3*g*g-1)/2)))<1e-12
    return lo,hi
def bound(u,w,project=False,details=False):
    lo,hi=modes(u)
    X=w[:,None]*hi
    if project:
        Q,R=np.linalg.qr(w[:,None]*lo)
        assert np.linalg.matrix_rank(R)==9
        X=X-Q@(Q.T@X)
    s=np.linalg.svd(X,compute_uv=False)
    if details:print('singular values',' '.join('%.7g'%a for a in s))
    return s[-1]/sqrt(len(w))
def length(z,flat=False):
    # Eq. 7 of 1701.00437 (printed radiation density), and flat sensitivity choice.
    H,r,m,v=(1.43e-42,0.015,.317,.686) if not flat else (1.438e-42,0.,.315,.685)
    def f(t):
        b=1+t
        return b/sqrt(r*b**4+m*b**3+(1-r-m-v)*b*b+v)
    def simp(n):
        return z/(3*n*H)*sum((1 if j in [0,n] else 2 if j%2==0 else 4)*f(z*j/n) for j in range(n+1))
    assert abs(simp(128)/simp(256)-1)<1e-8
    return simp(256)
def drop(u,w,pr,count):
    return min(bound(np.delete(u,ii,0),np.delete(w,ii),pr) for ii in itertools.combinations(range(len(u)),count))
if __name__=='__main__':
    print('F rms GeV^-1 %.9g peak %.9g'%(norm,1/(2*EP*sqrt(27))))
    # Table IV. Factor two for m > 0 from negative m.
    limits=np.array([21,14,10,8.3,14,9.7,5.8])*1.e-27
    rms=sqrt((limits[0]**2+2*sum(limits[1:]**2))/(4*pi))
    crit=Z.inv_cdf(1-.025/(2*7))
    print('Table IV box rms %.8g ratio %.8g enlarged %.8g normal design ratio %.8g'%(rms,norm/rms,crit/1.96,norm/rms*1.96/crit))
    for group in ['I','II']:
        a,d,z,b,p,s=load(group).T
        u=unit(a,d)
        n=len(z)
        print('group',group,n)
        w=norm/b
        for pr in (False,True):
            B=bound(u,w,pr,True)
            loo=drop(u,w,pr,1)
            print('lower modes',pr,'min peak/limit %.7g gain cap %.7g LOO %.7g'%(B,1/B,loo))
            print('normal design max statistic lower %.7g crit %.5f amplitude for 90pct %.7g'%(
                 1.96*B,Z.inv_cdf(1-.025/(2*n)),(Z.inv_cdf(1-.025/(2*n))+Z.inv_cdf(.9))/(1.96*B)))
            if group=='I':
                # Sensitivity to Table I row 15 and outlier from the text. No replacements.
                ix=[14,25]
                print('excise rows 15,26 %.7g'%bound(np.delete(u,ix,0),np.delete(w,ix),pr))
            else:
                print('worst two removals %.7g'%drop(u,w,pr,2))
        if group=='II':
            # Polarization magnitude divided by total detected intensity.
            # One-sided simultaneous lower fractions. Variation per eV^2.
            crit=Z.inv_cdf(1-.025/n)
            lower=(p-crit*s)/100
            assert min(lower)>0
            print('critical %.7g min P %.7g'%(crit,min(lower)))
            for flat in (False,True):
                L=np.array([length(t,flat) for t in z])
                wt=2*norm*L*1e-18*lower
                for pr in (False,True):
                    print('TV min flat',flat,'lower modes',pr,'%.7g LOO %.7g'%(bound(u,wt,pr),drop(u,wt,pr,1)))
            print('P lower fractions',' '.join('%.5g'%t for t in lower))
    # Friedman et al. Table IV. Marginal percentile envelope, not a simultaneous confidence set.
    v=[2.7,2.8,2.7,2.5,2,1.8,1.6]
    b=sqrt((v[0]**2+2*sum(x*x for x in v[1:]))/(4*pi))*1e-25
    print('2020 marginal box rms %.8g ratio %.8g'%(b,norm/b))
