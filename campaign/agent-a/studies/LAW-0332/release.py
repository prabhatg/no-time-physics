from cells import *
from scipy.optimize import brentq
def release(key,g,mode='link',uniform=False):
    H,A,B,G,C,V=pair(key,g,mode)
    if uniform:A=C
    E,Q,P=diag(H,len(cell(key)[0]))
    p=gibbs(E)
    a=Q.T@A@Q;q=Q.T@G@Q
    k=p@np.diag(Q.T@B@Q)+4*support(key)
    # One term per pair, excluding ties at the indicated numerical floor.
    m,n=np.where((E[:,None]-E[None,:])>1.e-12)
    om=E[m]-E[n]
    fac=-2*p[n]*np.expm1(-.25*om)/om
    w=fac*a[m,n]**2
    v=fac*a[m,n]*q[m,n]
    def denom(z):return z+k-w@(om**2/(z+om**2))
    def root():
        if denom(0)>=0:return 0.
        return np.sqrt(brentq(denom,0,100,xtol=1e-28))
    z=root()
    R=om**2/(om**2+z*z)
    print(key,g,mode,'uniform',uniform,'K0 rate',denom(0),z,'G/x and rival',-v@R,-(v+.2*w)@R)
    return z
if __name__=='__main__':
    for key in models:
        for g in (0,.1,.01,.001):release(key,g)
    release('U4',.01,'commute')
    release('joint',.1,uniform=True)
    for j in (.1,.01):
        a=np.sqrt(2)*j;k=.4
        for dark in (0,1):
            chi=2*np.sinh(a)/(a*(1+dark+2*np.cosh(a)))
            # roots of (z+k)(z+a²)−chi*a². Rationalize small positive root.
            b=k+a*a
            z=2*(chi-k)*a*a/(b+np.sqrt(b*b+4*(chi-k)*a*a))
            r=np.sqrt(z);nu=np.sqrt(b+z)
            c=(nu**2-k)/(z+nu**2)
            t=7/r
            u=c*np.cosh(7);v=(1-c)*np.cos(nu*t)
            print('forecast J dark rate t x/x0 imbalance/x0',j,dark,r,t,u+v,-(z+k)*u+(nu**2-k)*v)
