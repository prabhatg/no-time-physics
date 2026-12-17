"""SI unless otherwise stated. Exact rational bounds on prescribed background."""
from fractions import Fraction as q
from math import isqrt
import z3 as z
def report(label,lo,hi=None,d=8):
    if hi is None:hi=lo
    assert 0<lo<=hi
    e=len(str(lo.numerator))-len(str(lo.denominator))
    if lo<q(10)**e:e-=1
    u=q(10)**(e-d+1)
    print(label,lo//u,-((-hi)//u),'x 10^',e-d+1)
def rt(u):
    s=10**220
    r=isqrt(u*s*s//1)
    assert 0<r and q(r,s)**2<=u<q(r+1,s)**2
    return q(r,s),q(r+1,s)
def atan(x):
    b=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(42))
    return b,b+x**85/85
a,b=atan(q(1,5));k,l=atan(q(1,239))
P=16*a-4*l;Q=16*b-4*k
c=q(299792458);m=q('1.66054e-27');R=q('1e-7');h=q('6.62607015e-34')
G=q('6.67430e-11');eV=q('1.602176634e-19');kb=q('1.380649e-23')
H=q('2.2e-18');L=q('.69991');M=q('.3');B=q('.05');F=q('.00009');Y=q(7*10**11)
y0=10**8;d=1100
E=lambda y:F*y**4+M*y**3+L
nmin=3*H**2*B/(8*Q*G*m);nmax=3*H**2*B/(8*P*G*m)
ell2=4*h*G/c**3
# nu in m^-3 s^-1
nu=c/ell2**2
zmin=3*(h/(2*Q*m*c))**2/4;zmax=3*(h/(2*P*m*c))**2/4
emin=zmin*m*c**2/R**2;emax=zmax*m*c**2/R**2
report('zeta m2',zmin,zmax)
report('epsilon eV',emin/eV,emax/eV)
report('number density now',nmin,nmax)
report('baryons per rC cube at onset',nmin*(R*Y)**3,nmax*(R*Y)**3)
report('event intensity',nu)
# I3 H; integrand y^2 / E(y)^.5
i3lo=(Y-y0)/rt(E(y0)/y0**4)[1]
i3hi=(Y-1)/rt(F)[0]
i6lo=(Y**4-y0**4)/(4*rt(E(y0)/y0**4)[1])
i6hi=(Y**4-1)/(4*rt(F)[0])
report('I3 H',i3lo,i3hi)
report('required xi for |Delta|=L',H*L/(B*i3hi),H*L/(B*i3lo))
rlo=c*d/(H*rt(E(d))[1]);rhi=c*d/(H*rt(E(d))[0])
report('comoving horizon m',rlo,rhi)
report('xi max at 90% XENONnT',q('0.003')*zmin,q('0.003')*zmax)
report('xi max at 95% XENONnT',q('0.0037')*zmin,q('0.0037')*zmax)
for tag,u in [('historical',q('4.3e-31')),('low',q('4.3e-35')),('95%',None)]:
    print(tag)
    if u is None:
        rates=(q('.0037')*R**2,)*2
        v,w=q('.0037')*zmin,q('.0037')*zmax
    else:
        v=w=u
        rates=u*R**2/zmax,u*R**2/zmin
    lr,hr=rates
    report('lambda',lr,hr)
    report('rate / XENONnT 95%',lr/R**2/q('.0037'),hr/R**2/q('.0037'))
    report('abs Delta D',v*B*i3lo/H,w*B*i3hi/H)
    report('abs Delta D / L',v*B*i3lo/(H*L),w*B*i3hi/(H*L))
    report('peak single-particle phase',rt(lr/(nu*R**3*Q*rt(Q)[1]))[0],rt(hr/(nu*R**3*P*rt(P)[0]))[1])
    report('effective thinning at onset',lr*nmin*Y**3/nu,hr*nmax*Y**3/nu)
    report('heat per kg W/kg',v*c*c,w*c*c)
    report('temperature per second for free particle K/s',2*v*c*c*m/(3*kb),2*w*c*c*m/(3*kb))
    report('present photon fractional heat upper, all injected',w*B*2/(5*H*rt(M)[0]*q('.00005')))
    report('decoupling photon fractional heat upper',w*B/(2*H*rt(F)[0]*d**2*q('.00005')))
    report('late Delta D upper bound z=2.33',w*B*2*(rt(q('3.33')**3)[1]-1)/(3*H*rt(M)[0]))
    report('fraction of induced magnitude generated at 1/a below 1100 upper',d/(rt(F)[0]*i3lo))
    # independent cold recoil packets in a fixed comoving cube, through today
    s0=rt(q(5,3)*i6lo*H/(hr*nmax*rhi**3*i3hi**2))[0]
    s1=rt(q(5,3)*i6hi*H/(lr*nmin*rlo**3*i3lo**2))[1]
    report('sigma / magnitude cold marks',s0,s1)
    report('two-cube density contrast upper at decoupling, shot-only unit transfer',rt(q(2))[1]*s1*w*B*i3hi/(H*E(d)))
    # CMB-era heat injection fully coupled, perfect blackbody proxy
    heatfactor=q(1,2)/(H*rt(F)[0]*d**2*q('.00005'))
    heatshot=rt(q(5,3)/(lr*nmin*rlo**3*4*H*rt(F)[0]*d**4))[1]/q('.00005')
    report('SW superhorizon ceiling per unit coherent modulation',w*B*(heatfactor/4+i3hi/(3*M*d**3*H)))
    report('SW superhorizon one-cube rms ceiling cold shot',w*B*(heatshot/4+i3hi*s1/(3*M*d**3*H)))
    report('large-scale potential now upper per unit coherent modulation',w*B*i3hi/(6*M*H))
    report('large-scale potential now one-cube rms upper cold shot',s1*w*B*i3hi/(6*M*H))
    assert w*B/(2*H*rt(F)[0]*d**2*q('.00005'))<q('1e-12')
    assert (hr<R**2*q('.0037'))==(tag=='low')
def proof(name,*conds):
    s=z.Solver()
    s.add(*conds);v=s.check()
    print(name,v)
    assert v==z.unsat
x,y,j,g,H0,dD,dR,db,T,eps,V,A=z.Reals('x y j g H dD dR db T eps V A')
proof('JPS sign',g>0,x>0,j==-g*x,dD==j,dD>=0)
proof('no pure time current for modulated source',g>0,x!=y,g*x==g*y)
proof('rectangle compatibility',db>0,x!=y,db*x+H0==db*y+H0)
proof('trace-free coefficient',4*dD==x+y,x==4*j-y,dD!=j)
proof('radiation continuity',dD==-j,dR+4*H0*x==j,dR+dD+4*H0*x!=0)
proof('entropy production',T>0,j>=0,eps*T==j,eps<0)
proof('recoil 2nd moment',V>0,A==3*V,3*(3*3*V**2+6*V**2)!=5*A**2)
proof('mark variance rate scaling',g>0,x>0,g*x*x!=4*g*(x/2)**2)
proof('two-cell antiphase',x+y==0,x!=0,x==y)
proof('potential damping cancellation',2*y==x-2*(1+g)*j,2*(y+j)+2*g*j!=x)
