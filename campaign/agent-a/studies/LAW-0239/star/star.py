"""Static Einstein-frame checks. r in km; m denotes G M in km, no solar mass conversion."""
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from math import pi,sqrt,log1p,expm1,isfinite
import numpy as np
mn=939.56542194
n0=.16
hc=197.32698046
Mp=2.435e21
G=1/(8*pi*Mp**2)
# multiplying MeV fm^-3 by W gives G rho in km^-2
W=G*hc**3*(1e18/hc)**2
inf=float("inf")
def eff(r,p,s,K):
    q=1+(r-3*p)/(4*K)
    dq=(1-3*s)/(4*K)
    z=(r-3*p)**2/(32*K)
    v=(q*s+(r+p)*dq/4)/(q+3*(r+p)*dq/4)
    return q*r-z,q*p+z,q,v
def tov(g,nc,K,fine):
    # h=ln[(rho+P)/(n m_n)]
    pw=1/(g-1)
    pc=2.5*nc**g
    h0=log1p(g*pc/((g-1)*mn*n0*nc))
    def thermo(h):
        Z=max(expm1(h),0.)
        n=n0*nc*(Z/expm1(h0))**pw
        j=mn*n
        p=j*Z*(g-1)/g
        r=j+p/(g-1)
        s=(g-1)*Z/(1+Z)
        e,pr,q,c=eff(r,p,s,K)
        if h>0:
            # t=j+(1/(g−1)-3)P. prime w.r.t. h
            t1=j*pw*(1+Z)/Z+(pw-3)*(r+p)
            t2=j*pw*(1+Z)*(pw*(1+Z)-1)/Z**2+(pw-3)*(r+p)*(1/s+1)
            f1=t1/(16*K*q)
            f2=t2/(16*K*q)-4*f1*f1
        else:
            assert pw>1
            f1=f2=0. # endpoint flux only; f2 excluded from surface diagnostic
        assert 0<=c<1 and q>0 and f1>=0
        return W*e,W*pr,q,f1,f2,c
    ec,pp,qc,df,_,cc=thermo(h0)
    dh=h0*(1.e-10 if fine else 1.e-8)
    x=dh*(1+df)/(2*pi*(ec/3+pp))
    y=4*pi*x*ec/3
    def eq(h,b):
        x,y=b
        e,p,_,f1,_,_=thermo(h)
        dx=-2*x*(1-2*y)*(1+f1)/(4*pi*x*p+y)
        return dx,dx*(4*pi*x*e-y)/(2*x)
    tol=2e-12 if fine else 2e-10
    out=solve_ivp(eq,(h0-dh,0),[x,y],method='DOP853',rtol=tol,atol=tol*1e-5,
                  max_step=h0/(200 if fine else 50),dense_output=True)
    assert out.success and np.max(out.y[1])<.5
    x,y=out.y[:,-1]
    R=sqrt(x)
    M=y*R
    zc=np.exp(h0+np.log(qc)/4)/sqrt(1-2*y)-1
    vals=[]
    for h in [1e-5,1e-7,1e-9]:
        x,y=out.sol(h)
        r=sqrt(x)
        A=1-2*y
        e,p,_,f1,f2,_=thermo(h)
        y1=4*pi*r*e-y/r
        nu=(y+4*pi*x*p)/(r*A)
        n2=(y1+8*pi*r*p-4*pi*x*(e+p)*nu)/(r*A)-nu*(1/r-2*y1/A)
        df=-nu*f1/(1+f1)
        ddf=-n2*f1/(1+f1)+nu*nu*f2/(1+f1)**3
        Rg=8*pi*(e-3*p)
        q=thermo(h)[2]
        Rt=(Rg-6*(A*(ddf+df*df)+(2*A/r+A*nu-y1)*df))/sqrt(q)
        vals.append(Rt)
    return np.array([R,M,M/R,zc,cc,*vals])
print('G density factor',format(W,'.11g'))
print('Gamma nc/n0 K R[km] GM[km] compactness z_center c_eff^2_center Rgamma(h=1e-5,1e-7,1e-9) [km^-2] max relative difference [R,M,M/R,zc]')
for g in (4/3,5/3):
    for nc in (1,3):
        for K in (inf,1e4,1e3,1e2):
            a,b=[tov(g,nc,K,ref) for ref in [False,True]]
            err=max(abs(a[:4]/b[:4]-1))
            print(*[format(x,'.9g') for x in [g,nc,K,*b]],format(err,'.2g'))
            assert err<1e-5
            if isfinite(K):
                ratio=abs(b[-1]/b[-2])
                if g>1.5:assert 9<ratio<11
                else:assert ratio<.03
def qmc(x,data):
    a,h,b,k=data
    n=n0*x
    U=a*x**h
    V=b*x**k
    r=n*(mn+U+V)
    p=n*(h*U+k*V)
    s=n*(h*(1+h)*U+k*(1+k)*V)/(r+p)
    return r,p,s
print('QMC x=n_g/n0, Ebase Pbase c_s^2, K, xphys, (E-Ebase)/n_g, deltaP/P, first-order deltaP/P, q, c_eff^2')
for d in [(12.7,.49,1.78,2.26),(13.4,.514,5.62,2.436)]:
    for x in [1,2]:
        r,p,s=qmc(x,d)
        t=r-3*p
        shift=(2*t*(r+p)*(1-3*s)-t*t)/(32*p)
        def info(K):
            def root(y):
                if y==0:return -x
                q=eff(*qmc(y,d),K)[2]
                return y*q**.75-x
            y=brentq(root,0,x,xtol=1e-14,rtol=1e-15)
            e,pr,q,c=eff(*qmc(y,d),K)
            return y,(e-r)/(x*n0),pr/p-1,shift/K,q,c
        for K in [1e4,1e3,1e2,1e7]:
            values=info(K)
            print(*[format(v,'.9g') for v in [x,r,p,s,K,*values]])
        assert abs(values[2]/values[3]-1)<.001
        loggrid=np.linspace(2,7,101)
        F=lambda z: abs(info(10**z)[2])-.01
        intervals=[(a,b) for a,b in zip(loggrid,loggrid[1:]) if F(a)*F(b)<=0]
        for a,b in intervals:
            K=10**brentq(F,a,b)
            print('1% crossing, K [MeV/fm^3], K^1/4 [MeV]',format(K,'.9g'),format((K*hc**3)**.25,'.9g'))
