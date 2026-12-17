import test as f
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
K=1/(2*np.pi**2)
def I(m):
    x=m*m
    _,rates,_=f.pair(x)
    a,b,c,d=rates(0)
    return a,-(a+c),-x*b/2
def R4(m,n):
    # Disjoint decomposition by the first two active axes.
    z,w=f.roots_legendre(n)
    z=(z+1)*.5
    w=w*1.5*z**2
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    q=2*np.sin(.5*np.pi*z**3)**2/3
    a=q[:,None,None];b=q[None,:,None];c=q[None,None,:]
    T=0.;X=0.
    for d,wt in zip(q,w):
        H=m*m+1.5*(a+(1-a)*(b+(1-b)*(c+(1-c)*d)))
        R=1.5*(a*(b+(1-b)*(c+(1-c)*d))+(1-a)*(b*(c+(1-c)*d)+(1-b)*c*d))
        T+=wt*np.sum(W*R/H**3)
        X+=wt*np.sum(W*m*m/H**3)
    return T,X
def probe(n,details):
    f.setup(n)
    out=[]
    for m in [.1,.05,.025,.0125,.00625,.003125]:
        a,t,ix=I(m)
        g=1/(a+K)
        if details: print('m %.6f g %.9f mass %.9f face %.9f sum %.9f ratioDot %.9f'%(m,g,ix,t-ix,t,t*g))
        for name,p,diag in [('zero',0.,False),('axis',f.rest(m*m),False),('diag',f.rest(m*m),True)]:
            B,rates,edge=f.pair(m*m,1,p,diag)
            y=brentq(lambda y:B(y)-a-K,0,.9999999*edge,xtol=1.e-15)
            v,b,c,d=rates(y)
            # Fixed bare and common subtraction
            F=-(v+c)/(y*d)
            U=F-t/(y*d)
            out.extend((t,ix,y,F,U))
            if details:
                def Ys(eps):
                    l=1+eps
                    G=f.pair(m*m,l,0)[0](0)
                    b,_,edge=f.pair(m*m,l,p,diag)
                    return np.array([brentq(lambda w:l*b(w)-z,0,.99999*edge,xtol=1e-15) for z in (a+K,l*G+K)])
                h=1.e-5
                ctl=(Ys(h)-Ys(-h))/(2*y*h)
                assert np.max(abs(ctl-[F,U]))<1.e-6
                print('%5s energy %.8f slope %.8f fixed %.8f subtracted %.8f'%(name,y,y*d,F,U))
    return np.array(out)
if __name__=='__main__':
    a=probe(40,False)
    b=probe(60,True)
    print('max drift %.3g'%max(abs(a-b)))
    c=probe(76,False)
    print('refined drift %.3g'%max(abs(b-c)))
    assert max(abs(b-c))<1.e-5
    _,t,ix=I(.1)
    for n in [32,48]:
        U,V=R4(.1,n)
        c,_=R4(0,n)
        print('R4',n,'mass %.9f R %.9f R0 %.9f'%(V,U,c))
    assert max(abs(V-ix),abs(U+V-t))<1.e-6
    def phi(r):return quad(lambda s:-np.log1p(-r*r*s*(1-s)),0,1)[0]/np.pi**2
    for r in [1.5,brentq(lambda r:phi(r)-K,0,1.99)]:
        D=quad(lambda s:2*r*r*s*(1-s)/(1-r*r*s*(1-s)),0,1)[0]/np.pi**2
        print('IR ratio %.10f D %.10f fixed %.10f'%(r,D,1+(K+c)/D))
