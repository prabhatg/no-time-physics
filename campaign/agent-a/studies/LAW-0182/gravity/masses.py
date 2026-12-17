"""Fixed carrier with decoupled face scalars. Exact inequalities use Arb."""
from flint import arb as R,ctx
import numpy as np
from scipy.special import exp1
import math
ctx.prec=150
def fmt(x):
    assert x.rad()<R('1e-33')
    return '%.9f'%float(x)
def proper(u):
    x=u*u/(4*math.pi)
    return math.exp(-x)-x*exp1(x)
def modes(L):
    k=2*math.pi*np.arange(L)/L
    d=4*np.sin(k/2)**2
    s=np.sin(k)**2
    p=d[:,None]+d[None,:]
    y=s[:,None]+s[None,:]
    value=0.
    for h,t in zip(d,s):
        B=1.1+(h+p)/2
        E=np.arccosh((1+B**2+y+t)/(2*B))
        value+=np.mean(2*np.arcsinh(np.sqrt(h+p)/2)-2*E-2*np.log(B))/L
    return value
u,v=modes(64),modes(128)
print('free kinetic 64 %.9f 128 %.9f'%(u,v))
assert abs(u-v)<1.e-6
m=R('.1')
P=R.pi()
M=(2*proper(math.log1p(.1))-4)/(24*math.pi)
print('carrier and vector %.9f'%M)
for idx,ms in enumerate(['.1','.10652','.33','.4']):
    x=R(ms)
    A=8*(x/2).asinh()
    c=(2*A.sinh()).log()
    h=(2*(A.cosh()-1)).log()
    b=1/(A.cosh()-1)
    inv=4*P*(b+R('.04229090343'))
    ratio=inv/R('137.036')
    assert (abs(ratio-1)<R('.01'))==(idx==1)
    # Full 4D bulk comparison using inherited LAW-0181 bounds at fixed Wilson mass
    flo=3*(c+h)-2*((4+m)**2+4).log()
    fhi=6*c+(3*A).tanh().log()/2-4*(R(2).log()+2*(m/8).sqrt().asinh())
    # d log det(K)/d(m^2) is exact at specified flux
    a=4/(x*(4+x*x).sqrt())
    mn=12*a*(A/2).tanh()
    mx=12*a/(A/2).tanh()
    rival=M+12*proper(float(x))/(24*math.pi)
    print('square',ms,'beta',fmt(b),'quadratic',fmt(inv),'rival M^2 %.9f'%rival)
    print('curvature magnitude',fmt(mn),fmt(mx),'log-beta lapse slope',fmt(-mx/12))
    saddle=6*h+R(3)/2*(2*P*b).log()
    print('bulk face',fmt(6*h),'saddle %.9f'%(float(saddle)+v),'compact',fmt(flo),fmt(fhi))
    if idx==0:
        first=A
    else:
        lower=((A.cosh()+1)/(first.cosh()+1)).log()
        upper=((A.cosh()-1)/(first.cosh()-1)).log()
        assert 0<lower<upper
        print('delta per face',fmt(lower),fmt(upper))
    for W in (2,3):
        J=6*W-3
        lo=3*W*c+3*(W*A/2).tanh().log()+3*(W-1)*h-2*(W-1)*((4+m)**2+4).log()
        radius=3+(P/W).cos()
        g=(4+m).log()+(1-(radius/(4+m))**2).log()/radius**2
        hi=J*c-4*(W-1)*g
        assert lo<hi
        assert hi<0 if idx<=1 else lo>0
        print('slab',W,'compact',fmt(lo),fmt(hi))
