"""On-shell 1<->2 diagnostic for isotropic continuum number measures."""
import numpy as np
from pathlib import Path
from math import sqrt,pi
m=9059.320649
G=1555848.307
M=2.435e18
rho=.5*(G/m)**4
Hi=sqrt(rho/3)*m/M
Gamma=m*m/(32*pi*M*.938272)
P=2*pi**2
def data(tag):
    rows=np.loadtxt(Path('inputs')/(tag+'.dat'))
    p,a,r,_=rows.T
    n=(a+r).sum()
    r[0]+=a[0]
    E=np.hypot(1,p)
    return p,E,r*rho/n/E,p[1:],a[1:]*rho/n/p[1:]
def band(x,A,b):
    l=x*(1-b)
    h=x*(1+b)
    edges=np.r_[l,h]
    j=np.argsort(edges)
    e=edges[j]
    w=A/(2*b*x)
    height=np.cumsum(np.r_[w,-w][j])
    cut=np.r_[0,np.cumsum(height[:-1]*(np.diff(e)/e[:-1]/e[1:]))]
    height[-1]=0
    def C(q):
        ii=np.maximum(np.searchsorted(e,q,side='right')-1,0)
        return cut[ii]+height[ii]*(np.maximum(0,q-e[ii])/e[ii]/q)
    def dens(q):
        return np.where(q>=e[0],height[np.maximum(0,np.searchsorted(e,q,side='right')-1)],0)
    grid=np.unique(np.r_[e,.25/e])
    grid=grid[(grid>=e[0])&(grid<=e[-1])]
    den=dens(.5)
    def pair(order):
        z,w=np.polynomial.legendre.leggauss(order)
        a=grid[:-1]
        d=np.diff(grid)
        # All corners in both number densities are split before quadrature.
        f=d*dens(a+d/2)
        i=t=0
        for g,k in zip(z,w):
            q=a+(g+1)*d/2
            u=.5*k*f*(cut[-1]-C(.25/q))/q**2
            i+=u.sum()
            t+=2*q@u
        return i,t
    return C,den,pair
def run(tag,b):
    p,E,R,x,A=data(tag)
    d=R/E
    w=R.sum()
    uv=R@E+A@x
    assert abs(uv/rho-1)<1e-12
    if b>0:
        C,D,pair=band(x,A,b)
        i,t=pair(8)
        ii,tt=pair(4)
        err=max(abs(i-ii)/i,abs(t-tt)/t)
        assert err<.001
    else:
        assert np.min(abs(x-.5))>1e-6
        cs=np.r_[0,(A/x**2).cumsum()]
        def C(q):return cs[np.searchsorted(x,q,side='right')]
        y=A/x**2*(cs[-1]-C(.25/x))
        i=y.sum()
        t=2*x@y
        D=err=0.
    a=.5/(E+p)
    c=.5*(E+p)
    stim=np.r_[4*D,(C(c[1:])-C(a[1:]))/p[1:]]
    boost=2*P*stim
    direct=d*(1+boost)
    inv=P*i
    Ed=R@(1+boost)
    Ei=P*t
    return np.array([w/rho,Gamma/Hi*d.sum()/w,Gamma*direct.sum()/w,Gamma*inv/w,
                     Gamma*(direct.sum()-inv)/w,Gamma/Hi*(direct.sum()-inv)/w,
                     Gamma*(Ed-Ei)/rho,err])
def show(row):return ' '.join('%.8g'%v for v in row)
if __name__=='__main__':
    print('Gamma0/m Gamma0/Hi rho/m^4',show([Gamma,Gamma/Hi,rho]))
    print('tag b J empty/Hi direct/m inverse/m loss/m loss/Hi energy_fraction_rate/m quad')
    for tag in ['base640','fine640','base1600','fine1600','fine4800']:
        for b in [0,.01,.05,.1,.25]:
            print(tag,b,show(run(tag,b)))
