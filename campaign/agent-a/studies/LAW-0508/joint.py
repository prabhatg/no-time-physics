"""All tag masks, crossed timing control, independent beta integral."""
from math import prod,sqrt,pi,exp,hypot,erfc
from itertools import product
from scipy.special import beta,betainc
from scipy.integrate import quad
from scipy.stats import norm
# Illustrative 4-bit detector stress test, efficiencies in p,e,g,h order.
masks=list(product([0,1],repeat=4))
def kernel(q):
    return [prod(p if b else 1-p for b,p in zip(m,q)) for m in masks]
def distribution(mark,ap):
    y=[0.]*16
    for mass,settings in [(.06,[0]*4),(.9,[ap*mark,.85,0,0]),
                          (.03,[ap*mark,.85,.73,0]),(.01,[0,0,0,.62])]:
        y=[v+mass*u for v,u in zip(y,kernel(settings))]
    return y
f=1-877.8/888.1
y=distribution(1-f,.97)
z=distribution(1,.97*(1-f))
assert abs(sum(y)-1)<1e-14 and max(abs(i-j) for i,j in zip(y,z))<1e-14
for m,t in zip(masks,y): print(''.join(map(str,m)),'%.10f'%t)
print('per preparation p e g h',*[round(sum(t*m[i] for t,m in zip(y,masks)),10) for i in range(4)])
for name,T,se in [('no electron',888.1,2),('proton only',877.8,.3)]:
    s=hypot(hypot(4,1.7),se)
    z=(877.2-T)/s
    print(name,'z %.7g p12 %.7g rel_logL %.7g SE90 %.7g'%(z,min(1,12*erfc(abs(z)/sqrt(2))),-.5*z*z,10.3/(3.07808807+norm.ppf(.9))))
d=.60*f/800
b=.60*f
for W in (.48,.72):
    for v in (537,1137):
        print('W v',W,v,'edge_time %.9f spatial %.9f constant %.9f'%(d*v/W,b/W,f))
    print('speed contrast %.9f'%(600*d/W))
# Independent direct T integral in MeV, exact recoil primitives with incomplete beta functions
me=.51099895
mp=938.272088
Q=.782330
a=1/137.035999206
scale=2*a/(1/me+1/mp)
corr=(1-1.27641**2)/(1+3*1.27641**2)
def moment(n,x):
    u=(n+1)/2
    return beta(u,4-u)*betainc(u,4-u,x*x/(1+x*x))/2
def primitive(n,k):
    x=k/scale
    return scale**(n+2)*(x**(n+1)*moment(0,x)-moment(n+1,x))/(n+1)
def integrand(T,loss):
    p=sqrt(T*(T+2*me))
    q=Q-T
    E=T+me
    r=E**2*q*q/(1-exp(-2*pi*a*E/p))
    if not loss:return r
    B=corr/(2*q*E)
    A=1-B*(p*p+q*q)
    return r*sum(c*(primitive(n,p+q)-primitive(n,abs(p-q))) for n,c in [(0,A),(2,B)])/(2*p*q)
def I(b):
    return quad(integrand,0,Q,args=(b,),epsabs=1e-14,epsrel=2e-12,points=[Q**2/(2*(Q+me))])[0]
loss=I(True)/I(False)
print('beta check %.10g'%loss)
assert abs(loss-.0053583419215)<1e-12
for T in [9,10,11]:
    x=sqrt(2*mp*T*1e-6)/scale
    print('eV',T,'loss %.9g'%(moment(0,x)/x))
# Direct radial integral of the characteristic function, r in units of Bohr radius
from math import sin
k=200*(1/510998.95+1/(86.90918*931.4941e6))/a
A=quad(lambda r:4*r*exp(-2*r)*sin(k*r)/k,0,60,epsabs=1e-13,epsrel=1e-13)[0]
print('atomic check %.10g'%(1-A*A))
assert abs(1-A*A-.0028715368)<1e-10
