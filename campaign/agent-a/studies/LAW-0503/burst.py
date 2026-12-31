"""Individual burst comparison. All angles in radians internally. Python stdlib."""
import math as m
from statistics import NormalDist

M,H = 1.22e19,1.51e-42                 # Toma et al., GeV
a,b = 70.,300.                         # keV
span = b*b-a*a
X=1/(6*m.sqrt(3))                      # |xi| at maximum direction
limit=.35                              # quoted lower contour, not a likelihood
def F(z,n=2048):
    def f(t): return (1+t)/m.sqrt(.27*(1+t)**3+.73)
    return z/(3*n)*m.fsum((1 if i in (0,n) else 4 if i%2 else 2)*f(i*z/n) for i in range(n+1))
def conversion(z):return span*1e-12*F(z)/(M*H)
def integral(k,u,v):return (v**(1+k)-u**(1+k))/(1+k) if k!=-1 else m.log(v/u)
def envelope(k): return span*a**(k-1)/(2*integral(k,a,b))
def bins(k,n):
    w=integral(k,a,b)
    v=[m.sqrt(a*a+span*i/n) for i in range(n+1)]
    return [integral(k,x,y)/w for x,y in zip(v,v[1:])]
def pol(q,ws):
    # Integrate the density exactly in each bin. Midpoint phase error <= |q|/n.
    t=2*q/len(ws)
    w=complex(m.cos(t),m.sin(t))
    s=0j
    for f in reversed(ws): s=w*s+f
    return abs(s)
def crossing(k,cut,low,high,n):
    ws=bins(k,n)
    assert pol(low,ws)>cut and pol(high,ws)<cut
    for _ in range(34):
        q=(low+high)/2
        if pol(q,ws)>cut:low=q
        else:high=q
    return q
if __name__=='__main__':
    print('maximum |xi| %.10g |n1 n2 n3| %.10g'%(X,2*X))
    print('z F(z) phase span rad at strong direction; visibility bound for photon index -.98')
    for z in [.001,.382,.45,3.12]:
        assert abs(F(z)-F(z,4096))<1e-11
        q=X*conversion(z)
        print('%.3f %.9g %.9g %.9g'%(z,F(z),q,envelope(-.98)/q))
    C=conversion(.45);Q=X*C
    print('phase span per xi %.9g; node visibility %.8f'%(C,pol(0.,bins(-.98,1024))))
    print('index qEnvelope strongDirVisibility conservativeAbsXiFor35percent')
    for k in [-1.98,-.98,-.94,-.90,.02]:
        A=envelope(k)
        print('%+.2f %.8g %.8g %.8g'%(k,A,A/Q,A/(limit*C)))
    U=envelope(-.98)/Q
    print('polarized TV needed for .35 at fixed weights >= %.8g'%(2*(limit/U-1)))
    print('angle q at cited rounded xi 2e-15 %.8g V=%.8g'%(C*2e-15,pol(C*2e-15,bins(-.98,65536))))
    # Exploratory refine the crossing and rule out higher aliases on the constant-source model.
    A=envelope(-.98)
    for n in [8192,65536]:
        q=crossing(-.98,limit,5,5.3,n)
        print('nearby crossing n=%d q=%.8f |xi|=%.8g'%(n,q,q/C))
    n=8192
    ws=bins(-.98,n)
    delta=.01
    q0=m.ceil(q/delta)*delta+0.08
    count=m.ceil((A/limit-q0)/delta)
    grid=[q0+j*delta for j in range(count+1)]
    values=[pol(t,ws)+t/n+delta/2 for t in grid]
    print('grid [%.3f, %.3f] step %.3f bound %.7f xiStart %.7g'%(q0,grid[-1],delta,max(values),q0/C))
    assert max(values)<limit and grid[-1]>=A/limit
    # Conditional prospect only, known polarization angle and signed normalized Stokes parameter.
    normal=NormalDist()
    print('SE at 90 percent power for .35 vs null %.8g'%(limit/(normal.inv_cdf(1-.025/2)+normal.inv_cdf(.90))))
    # Arbitrary polarized fraction under a fixed angle cone.
    print('worst-case arbitrary fraction with fixed angle <= %.9g'%(1/m.pi+m.pi*U))
    d=max(0, (m.pi*(limit-m.pi*U)-1)/2)
    print('minimum intrinsic angle radius to permit .35 with arbitrary fraction [deg] %.8g'%m.degrees(d))
