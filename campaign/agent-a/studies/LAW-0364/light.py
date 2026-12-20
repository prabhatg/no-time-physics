"""Interval Taylor integration for flat LCDM. The final data comparison is exploratory."""
from flint import arb as A,arb_series as S,ctx
import numpy as np
ctx.prec=160
ctx.cap=10
def deriv(x,y):
    a=S([1+x,1])
    f=(a**3*A('0.315')+A('.685')).sqrt().inv()
    X=f.integral()+y
    b=f/a**4
    return f,X*b,X*X*b
def eta(z,n=128):
    z=A(z)
    h=z/n
    v=[A(0)]*3
    for j in range(n):
        x=h*j
        f=deriv(x,v[0])
        # chi' <= 1 so the chi increment lies in [0,h].
        g=deriv(x.union(x+h),v[0].union(v[0]+h))
        for i in range(3):
            v[i]+=sum((f[i][k] if k<8 else g[i][8])*h**(k+1)/(k+1) for k in range(9))
    L,B,D=v
    return (6*(L*B-D)/L**3).sqrt()*(1+z)
def interval(x):
    assert x.rad()<A('1e-10')
    return '[%.9f,%.9f]'%(int((x*10**9).lower().floor().unique_fmpz())/1e9,int((x*10**9).upper().ceil().unique_fmpz())/1e9)
ys=[]
print('z flux H^2 eta 5log10eta')
for z in ('.5','1','2','.510','.706','.934'):
    y=eta(z)
    assert y.overlaps(eta(z,192))
    ys.append(float(y))
    print(z,interval(1/y**2),interval(y),interval(5*y.log()/A(10).log()))
y=np.array([.980,1.015,.985])
sd=np.array([.017,.016,.017])
print('Table VII profile amplitude chisq chisq+2')
for c in (-.25,0,.25,.5):
    W=np.linalg.inv(np.outer(sd,sd)*((1-c)*np.eye(3)+c))
    for name,x in [('phase',np.ones(3)),('loss',np.array(ys[-3:]))]:
        a=x@W@y/(x@W@x)
        d=y-a*x
        print(c,name,'%.7f %.7f %.7f'%(a,d@W@d,d@W@d+2))
print('log shape endpoint power index %.8f'%(np.log(ys[-1]/ys[-3])/np.log(1.934/1.510)))
