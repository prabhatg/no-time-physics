"""Sharp last-scattering screen. Arb moment identity, then independent quadrature."""
from math import comb, factorial, pi, asin
from flint import arb as R, ctx
import numpy as np
from scipy.special import roots_legendre, eval_legendre
from scipy.integrate import quad

ctx.prec = 192
def show(name,*values):
    print(name,*(v.str(11) if isinstance(v,R) else v for v in values))
def moment(k,f):
    # f is weight of t^2 in a(t)/a_star.
    b = R(0)
    for j in range(5):
        b += comb(4,j)*f**j*(1-f)**(4-j)*factorial(4+j)*factorial(k)/factorial(k+5+j)
    return b
def frac(f):
    return 1/(3*(1+f)**2*(4*R.pi()*moment(3,f)/3).sqrt())
def proj(ell,r,f):
    s=R(0)
    for m in range(ell+1):
        k=2*m+2
        leg=(-1)**m*comb(ell,m)*comb(ell+m,m)
        weight=1/R(k)-R(3)/(2*k+2)+1/R(2*k+6)
        s+=leg*weight*moment(2*m+5,f)/r**(2*m)
    # C_l / 2pi, normalized fractional monopoint variance 1
    return 4*s/r**2/moment(3,f)
def kernel(s,f,order=72):
    if s>=1:return 0.
    v,w=roots_legendre(order)
    t=(v+1)/2
    denom=np.dot(w,(t*(1-f+f*t))**4*(1-t)**3)
    t=t*(1-s)
    u=1-t
    return (1-s)*np.dot(w,(t*(1-f+f*t))**4*(u-s)**2*(u+s/2))/denom
def numerical(ell,r,f,order=72):
    v,w=roots_legendre(order)
    s=(v+1)/2
    return 2/r**2*np.dot(w,s*eval_legendre(ell,1-2*(s/r)**2)*np.array([kernel(y,f,order) for y in s]))

zstar=1090
zeq=3400
om=.315
orr=om/(1+zeq)
def conf(a):return 1/np.sqrt(orr+om*a+(1-om-orr)*a**4)
ast=1/(1+zstar)
ratio=quad(conf,ast,1.,epsabs=1e-13,epsrel=1e-13)[0]/quad(conf,0,ast,epsabs=1e-13,epsrel=1e-13)[0]
r=R(50)
u=R(1+zeq)/(1+zstar)
f=((1+u).sqrt()-1)/((1+u).sqrt()+1)
print('reference chi_star/eta_star %.9f, adopted 50, support deg %.8f'%(ratio,360/pi*asin(.02)))
assert abs(ratio-50)<2
show('quadratic fraction, J3',f,moment(3,f))
for name,t in [('radiation',R(0)),('mixed',f),('matter',R(1))]:
    show(name+' rms F/beta C2 C30 [C normalized by F variance]',frac(t),
         2*R.pi()*proj(2,r,t),2*R.pi()*proj(30,r,t))
    assert abs(float(frac(t))-1/(3*(1+float(t))**2*np.sqrt(4*pi/3*quad(lambda y:(y*(1-float(t)+float(t)*y))**4*(1-y)**3,0,1)[0])))<1e-10
for degree in [0,.1,.5,1,2,3,90]:
    print('theta, corr',degree,'%.11g'%kernel(50*np.sin(degree*pi/360),float(f)))
assert abs(kernel(0,float(f))-1)<1.e-12 and kernel(1,float(f))==0
def d(ell,dist=r):
    return ell*(ell+1)*proj(ell,dist,f)*(frac(f)*2725500)**2
for ell in [2,10,20,30]:
    c=proj(ell,r,f)
    for order in [48,72]:
        assert abs(numerical(ell,50,float(f),order)/float(c)-1)<1.e-7
    show('ell normalized C, D microK² for gain*beta=0.1 and 0',ell,c*2*R.pi(),d(ell)/100,d(ell)*0)
for lo,hi,mu,sd in [(2,15,'6.717','.09247'),(16,29,'6.734','.06038')]:
    power=[d(l) for l in range(lo,hi+1)]
    assert all(x<y for x,y in zip(power,power[1:]))
    top=(R(mu)+3*R(sd)).exp()
    def bound(dist):
        assert all(d(i,dist)>=d(lo,dist) for i in range(lo+1,hi+1))
        return (top/d(lo,dist)).sqrt()
    show('bin, exp(mu+3sigma), min, mean at 0.1, |beta*gain| caps at r=45,50,55',
         lo,hi,top,power[0]/100,sum(power)/len(power)/100,*(bound(R(i)) for i in [45,50,55]))
e=R(7)/8*((R(4)/11).log()*R(4)/3).exp()
for tag,g,t in [('pre-ee',R(7)/43,R(0)),('post-ee',e/(1+R('3.046')*e),R(0)),('recombination',e/(1+R('3.046')*e)/(1+u),f)]:
    limit=g/2
    show(tag+' |F| budget, RMS beta cap, unit-beta one-site probability',
         limit,limit/frac(t),(limit/frac(t)/R(2).sqrt()).erf())
