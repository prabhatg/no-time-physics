# Agent B: independent Floquet traces for A's LAW-0253 instability (mpmath taylor ODE, 30 digits)
from mpmath import mp, mpf, sqrt, acosh, odefun, pi, rf, factorial, nsum, inf, findroot
mp.dps=30
e=mpf('0.5'); kap=mpf('0.4'); c=1
# period from A's series P = 2 pi sum (3/4)_(2j) e^j / (4^j (j!)^2)
P=2*pi*nsum(lambda j: rf(mpf(3)/4,2*j)*e**j/(4**j*factorial(j)**2),[0,inf])
print('period P =',P)
y0=mpf(1); p0=sqrt(2)/8
def rhs(z,s):
    y,p,D,Dp,D2,D2p,Up,Upp,Up2,Upp2,Um,Ump,Um2,Ump2=s
    w=kap**2+(7*y**6-3*y**2)/4
    gp=kap**2+kap*c*y**3*p; gm=kap**2-kap*c*y**3*p
    return [p, y**3*(1-y**4)/4, Dp,-w*D, D2p,-w*D2, Upp,-gp*Up, Upp2,-gp*Up2, Ump,-gm*Um, Ump2,-gm*Um2]
s0=[y0,p0,1,0,0,1,1,0,0,1,1,0,0,1]
f=odefun(rhs,0,s0,tol=mpf(10)**-25)
sP=f(P)
print('return y,p:',sP[0],sP[1],' (start 1,',p0,')')
for name,i in [('scalar',2),('gauge +',6),('gauge -',10)]:
    tr=sP[i]+sP[i+3]; det=sP[i]*sP[i+3]-sP[i+1]*sP[i+2]
    mu=acosh(abs(tr)/2)/P if abs(tr)>2 else 0
    print('%-8s trace=%s det=%s exponent per z=%s'%(name,mp.nstr(tr,12),mp.nstr(det,12),mp.nstr(mu,6)))
