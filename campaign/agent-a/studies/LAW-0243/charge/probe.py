"""Synthetic tests for the LAW-0242 model, using the same units (MeV, fm)."""
import numpy as np
from math import pi, sqrt, log
from scipy.special import roots_legendre
from numpy.polynomial import Polynomial
import mpmath as mp
import sympy as sp
import z3 as z
mp.mp.dps=70
mn,mpn,h,L=map(mp.mpf,('939.56542194','938.27208943','197.32698046','140'))
mu=mn*mpn/(mn+mpn)
s=2*L/mp.sqrt(mp.pi)
t=s/2
aa=-mp.mpf('3.774')/2+mp.sqrt((mp.mpf(2039)/mp.pi-mp.mpf('3.774')**2)/12)
def lab2(E):return 2*mn*mpn**2*mp.mpf(str(E))/(mn+mpn)**2
ga=mp.findroot(lambda g:g*mp.exp((g/s)**2)*mp.erfc(g/s)-h/aa,50)
B=ga**2/(2*mu)
Cinv=mu*h/(2*mp.pi*aa)-mu*L/mp.pi**2
base=(.625,1.005,2.54)
Eall=base+(4,20,50,100)
amp=mp.mpf('.000006103515625')
y=sp.Symbol('y')
lag=sp.Poly(sp.assoc_laguerre(6,sp.Rational(1,2),y),y)
coeff=[mp.mpf(str(lag.nth(i))) for i in range(7)]
roots=[lab2(E)/t**2 for E in base]+[-(ga/t)**2]*2
poly=Polynomial(list(map(float,coeff)))*Polynomial.fromroots([0]+list(map(float,roots)))
for j in range(6):assert sp.simplify(sum(lag.nth(i)*sp.gamma(i+j+sp.Rational(3,2)) for i in range(7)))==0

def daw(x):return mp.exp(-x*x)*mp.erfi(x)*mp.sqrt(mp.pi)/2
def analytic(E,e):
    k=mp.sqrt(lab2(E))
    Y=(k/t)**2
    seal=mp.fprod(Y-r for r in roots)
    A=mp.polyval(coeff[::-1],Y)
    # x^2 L_6(x^2) /(x^2-Y), after cancelling the outer factor by orthogonality
    P=-Y*A*mp.sqrt(mp.pi)*daw(k/t)/(k/t)
    for i,c in enumerate(coeff):
        for j in range(i+1):P+=c*Y**(i-j)*mp.gamma(j+mp.mpf('.5'))/2
    Z=-mp.sqrt(mp.pi)*daw(k/s)/k+e*amp*seal*P/t
    W=mp.exp(-(k/s)**2)+e*amp*Y*seal*A*mp.exp(-Y)
    return (-h/aa-2*k*k*Z/mp.pi)/W
def row(name,*values):print(name,*('%.11g'%float(x) for x in values))
vals={}
for E in Eall:
    for e in (0,-1,1):vals[E,e]=analytic(E,e)
    gap=vals[E,1]-vals[E,-1]
    if E in base:assert abs(gap)<mp.mpf('1e-57')
    row('E kcot(0,-1,+1) diff(+,-)',E,vals[E,0],vals[E,-1],vals[E,1],gap)
assert max(abs(vals[E,0]-vals[E,e]) for E in Eall for e in [-1,1])>mp.mpf('1e-5')
ks={E:float(mp.sqrt(lab2(E))) for E in Eall}
mu,s,t,h,ga,B,Cinv,aa,amp=map(float,(mu,s,t,h,ga,B,Cinv,aa,amp))
def evaluate(n,cut):
    z,w=roots_legendre(n)
    pmax=cut*s
    p=(1+z)*pmax/2
    w=w*pmax/2
    def dot(x,y):return w@(x*y)
    def energy(e):
        def W(P):
            Y=(P/t)**2
            return np.exp(-Y/4)+e*amp*poly(Y)*np.exp(-Y)
        for E,k in ks.items():
            principal=w@((W(p)-W(k))/(p*p-k*k))+W(k)*log((pmax-k)/(pmax+k))/(2*k)
            kc=(-h/aa-2*k*k*principal/pi)/W(k)
            assert abs(kc-float(vals[E,e]))<1e-8
        # Analytic differentiated radial bound state, adapted from LAW-0242/tidal.py
        yy=(p/t)**2
        D=amp*e*np.exp(-.75*yy)
        r=poly(yy)*D
        rp=(poly.deriv()(yy)-.75*poly(yy))*D
        rpp=(poly.deriv(2)(yy)-1.5*poly.deriv()(yy)+.75**2*poly(yy))*D
        F=np.sqrt(W(p))
        dlog=-1/8+.5*rp/(1+r)
        ddlog=.5*(rpp/(1+r)-(rp/(1+r))**2)
        gp=2*p/t**2
        f=F/(p*p+ga*ga)
        fp=dlog*gp-2*p/(p*p+ga*ga)
        fpp=ddlog*gp**2+dlog*2/t**2+2*(p*p-ga*ga)/(p*p+ga*ga)**2
        norm=sqrt(dot(p*f,p*f))
        u=p*f/norm
        Q=-h*h*(2*f*fp+p*f*(fp*fp+fpp))/norm
        def op(x):return (p*p/(2*mu)+B)*x+(p*F)*dot(p*F,x)/(2*pi*pi*Cinv)
        assert np.max(abs(op(u)))<1e-10
        return u,Q,op
    def moments(op,u,Q):
        r=dot(u,Q)
        W=op(Q)
        a=[r,dot(Q,Q)-r*r,dot(Q,W),dot(W,W),dot(W,op(W))]
        return np.array(a+[sqrt(a[3]/a[1])])
    u0,q0,H0=energy(0)
    ref=moments(H0,u0,q0)
    ret={'base':ref}
    for e in (-1,1):
        u,q,H=energy(e)
        v=u-u0
        v/=sqrt(dot(v,v))
        def R(x):return x-2*v*dot(x,v)
        def transformed(x):return R(H0(R(x)))
        assert max(abs(R(u0)-u))<1e-10
        assert max(abs(transformed(u)))<1e-9
        for name,op,y in [('direct',H,q),('joint',transformed,R(q0)),
                     ('bare',transformed,q),('hybrid',H,R(q0))]:
            a=moments(op,u,y)
            ret[name+str(e)]=a
            if name=='joint':assert max(abs(a/ref-1))<1e-9
            if name=='hybrid':
                assert max(abs(a[:2]/ref[:2]-1))<1e-9
                assert abs(a[4]/ref[4]-1)>1e-6
            if name=='bare':assert abs(a[4]/ref[4]-1)>1e-6
        # The forward identity charge stays fixed.
        assert max(abs(R(R(u))-u))<1e-12
    return ret
a=evaluate(1024,12)
b=evaluate(2048,14)
print('H and probe pair; r2 m0 m1 m2 m3 rms')
for i in b:
    assert max(abs(a[i]/b[i]-1))<1e-6
    row(i,*b[i])

def test(name,*args,sat=False):
    sol=z.SolverFor('QF_NRA')
    sol.add(*args)
    out=sol.check()
    assert out==(z.sat if sat else z.unsat)
    print(name,out)
m,n,x,y,r,q,j=z.Reals('m n x y r q j')
test('reflection norm',x*x+y*y==1,(m-2*x*(x*m+y*n))**2+(n-2*y*(x*m+y*n))**2!=m*m+n*n)
test('reflection dot',x*x+y*y==1,(m-2*x*(x*m+y*n))*(r-2*x*(x*r+y*q))+(n-2*y*(x*m+y*n))*(q-2*y*(x*r+y*q))!=m*r+n*q)
test('stress continuity',x==q*q*r,y==m*q*r,-m*x+q*y!=0)
test('forward fixed, dynamic changes',r>0,q==0,m>0,x==q*q*r,x==0,3*m*m*r>0,sat=True)
test('longitudinal correction',x!=0,x*y==m*n,m*n!=0,y==0)
test('transverse undetermined',x!=0,x*y==m*n,j!=0,sat=True)
test('subthreshold',x>=2,q<z.Q(1,10**6),q>=x)
