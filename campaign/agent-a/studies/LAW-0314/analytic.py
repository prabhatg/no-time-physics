"""Angular integration vs Kummer/Bessel positive spectral integration and conditional loop means."""
from pathlib import Path
from flint import arb as A,ctx
from scipy.special import hyp1f1,j0,gamma
from scipy.optimize import brentq
from scipy.integrate import quad
import numpy as np
from functools import lru_cache
ctx.prec=220
def log(*a):print(*(x.str(12) if isinstance(x,A) else format(x,'.11g') if isinstance(x,float) else x for x in a))
@lru_cache(None)
def coeff(h,k,tag):
    a=A.pi()*2*h/(3*k)
    re=2*a.cos()+(2*a).cos()
    im=2*a.sin()-(2*a).sin()
    return (9+{'3':re/3,'8':(re*re+im*im-1)/8,'6':(re*re-im*im-re)/6}[tag])/10
@lru_cache(None)
def loop(n,tag,k,R,T,D=6):
    # host u-span D, mean columns with v<R
    lam=A(n)*D*R/2
    def hit(h):return 1-(1-coeff(h,k,tag))*T/D
    g=hit(k);w=A(1)
    total=A(0);part=A(0);u=A(1)
    for i in range(k-1):
        total+=u*w;part+=u*g**i
        w*=hit(i+1)
        u*=lam/(i+1)
    return (-lam).exp()*(total+w*((lam*g).exp()-part)/g**(k-1))
for n in [2,8,32]:
    sigma=A(3)*n/20
    shape=1/(2*sigma)
    log('n sigma shape relativeSDmassSq naiveRb',n,sigma,shape,1/shape.sqrt(),2/sigma)
    for t in [.5,1,2,3]:
        z=sigma*t*t/2
        # Alternating series with decreasing terms beyond index 160
        u=A(1);s=u
        for j in range(1,161):
            u*=-z*(shape+j-1)/(j*j)
            s+=u
        assert abs(u)<A('1e-52')
        s+=A(0,abs(u).upper())
        # change variable y = (mass²/scale)^shape removes zero singularity.
        a=float(shape)
        fun=lambda y:np.exp(-y**(1/a))*j0(t*np.sqrt(2*float(sigma)*y**(1/a)))/gamma(a+1)
        q=quad(fun,0,1,epsabs=1e-12,epsrel=1e-12,limit=300)[0]+quad(fun,1,np.inf,epsabs=1e-12,epsrel=1e-12,limit=300)[0]
        assert abs(float(s)-q)<1e-10 and abs(q-hyp1f1(a,1,-float(z)))<1e-10
        log('Kummer vs spectral',n,t,s,q)
    for D in [6,12,24,48]:
        log('host n D K16 T2 R.5',n,D,*[loop(n,h,16,.5,2,D) for h in ['3','8','6']])
    for tag in ['3','8','6']:
        for R in [.5,1,2,4,5]:
            for T in [2,4]:
                c=loop(n,tag,1,R,T)
                assert (c-(A(1) if tag=='8' else (-sigma*R*T/2).exp())).contains(0)
            z=loop(n,tag,16,R,2);y=loop(n,tag,16,R,4)
            log('K16 n rep R W2 W4 slope',n,tag,R,z,y,(z/y).log()/2)
data=Path('color.log').read_text().splitlines()
zz=[];yy=[]
for line in data:
    if not line.startswith('mean '):continue
    _,N,B,tag,K,r,t,v,se,z,ref,fail,wrong=line.split()
    assert fail==wrong=='0'
    n,b,k=map(int,[N,B,K]);R,T,p,e=map(float,[r,t,v,se])
    if b!=1:zz.append(abs(float(z)))
    if tag in ['3','8','6']:
        y=float(loop(n,tag,k,R,T))
        assert abs(y-p)<6*e+1e-8
        if k==16:yy.append(abs(y-p)/max(e,1e-12))
    if tag=='open' and k<=1 and R==1:
        sigma=.15*n
        def f(m):return j0(m) if not k else hyp1f1(m*m/(2*sigma),1,-sigma/2)
        m=brentq(lambda m:f(m)-p,.05,2.3)
        err=e/abs((f(m+1e-5)-f(m-1e-5))/2e-5)
        log('fit n b K m SE inverseCountMass',n,b,k,m,err,m/np.sqrt(n))
log('boost checks max, K16 checks max',len(zz),max(zz),len(yy),max(yy))
# 3+1 continuum cone: radial integral of normalized link kernel in y=t²−r².
for rho in [1,16,256]:
    z=quad(lambda u:np.exp(-np.pi*u*u/24)/(2*np.pi*np.sqrt(6)),0,np.inf)[0]
    assert abs(z-1/(2*np.pi))<1e-12
    log('3+1 density integrated cone half-width param',rho,z,np.sqrt(24/(np.pi*rho)))
