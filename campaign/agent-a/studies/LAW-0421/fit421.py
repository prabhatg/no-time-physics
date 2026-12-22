from inputs421 import *
from scipy.special import ndtr,ndtri
from scipy.integrate import quad
from scipy.optimize import brentq
from math import sqrt, exp, copysign
z=ndtri(.95)
def endpoint(i,m):
    y,s=data[i]; c=slope(m,i)
    if not c:return np.inf
    if drift(i):return ((abs(y)+ndtri(.975)*s)/abs(c))**2
    t=z*s+copysign(1,c)*y
    return t/(2-t) if i=='Cassini' else t/abs(c)
def stats(i,m):
    y,s=data[i]; c=slope(m,i); a=1e-5
    if c is None:return
    if c==0:return [0,np.inf,0,.05,np.inf,1,1]
    roll=drift(i)
    def g(t):return (c/s)*(sqrt(t) if roll else t/(1+t) if i=='Cassini' else t)
    def ll(t,sign=1):
        u=g(t)*sign
        return u*(y/s-u/2)
    k=ndtri(.975) if roll else z
    def power(u):return ndtr(u-k)+(ndtr(-u-k) if roll else 0)
    p90=brentq(lambda v:power(v)-.90,0,10)*s/abs(c)
    if roll:p90**=2
    if i=='Cassini':p90/=1-p90
    # Integrate in units of signal SD. Truncate beyond 36 SD.
    def BF(j):
        top=.001; unit=(s/abs(c))**(2 if roll else 1)
        def f(b):
            t=unit*b**j
            return (exp(ll(t))+exp(ll(t,-1)))/2 if roll else exp(ll(t))
        xmax=(top/unit)**(1/j)
        v=quad(f,0,min(xmax,(37**(2 if roll else 1))**(1/j)),epsabs=1e-13,epsrel=1e-11)[0]
        return xmax/v
    return [c,endpoint(i,m),ll(a),power(abs(g(a))),p90,BF(1),BF(2)]
if __name__=='__main__':
    print('material Qhat Qdelta Qme Qem T G E')
    for k,r in Q.items():print(k,fmt(*r,*[q(m,k) for m in 'TGE']))
    print('H_per_yr',fmt(H))
    print('summary y sigma z null_p2')
    for i,(y,s) in data.items():print(i,fmt(y,s,y/s,2*ndtr(-abs(y)/s)))
    print('model summary coefficient upper_a logLR_at_stress_positive_d power_at_stress a90 BF0_a BF0_absd')
    for m in 'TGE':
        for i in data:
            l=stats(i,m)
            if l:print(m,i,fmt(*l))
        for k in ('Satellite','Torsion','Atoms'):
            if m!='T':
                print(m,k,'alternate_sign_upper',fmt((z*data[k][1]-copysign(1,slope(m,k))*data[k][0])/abs(slope(m,k))))
        if m!='T':
            print(m,'pure_TiPt_upper',fmt(endpoint('Satellite',m)*abs(slope(m,'Satellite')/(q(m,'Earth')*(q(m,'Ti')-q(m,'Pt'))))))
            for k in ('Fe','Si'):print(m,'Earth_all',k,fmt(endpoint('Satellite',m)*q(m,'Earth')/q(m,k)))
    for t in (.03,.07):
        print('proton_quark_fraction',fmt(t,endpoint('DriftMu','G')*(.95/(1-t))**2))
