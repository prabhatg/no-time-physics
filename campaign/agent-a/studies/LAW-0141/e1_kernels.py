# Agent B check of LAW-0137 field-theory table: spin kernels, Maxwell logs, quartics, anomaly a.
import sympy as sp
t,a,b=sp.symbols('t a b')
x,y=t*a,t*b
K=x*y/(sp.sinh(x)*sp.sinh(y))
D=-2*K*sp.cosh(x)*sp.cosh(y)
V=K*(2*sp.cosh(2*x)+2*sp.cosh(2*y)-1)
H=D+2*K            # hypermultiplet (charge 1)
W=V+2*D+K          # massive N=2 vector multiplet pair (charge 1)
def ser(e): return sp.expand(sp.series(e,t,0,5).removeO())
def parts(e):
    s=ser(e); return sp.factor(s.coeff(t,0)), sp.factor(s.coeff(t,2)), sp.factor(s.coeff(t,4))
for name,e in [('scalar K',K),('Dirac D',D),('vector V',V),('hyper H',H),('W pair',W),('N=4 pair W+2H',W+2*H),('W-2H',W-2*H)]:
    print(name, parts(e))
h0,h2,h4=parts(H); w0,w2,w4=parts(W)
cH=sp.simplify(h4/(a**2-b**2)**2); cW=sp.simplify(w4/(a**2-b**2)**2)
qH=sp.simplify(h2/(a**2+b**2)); qW=sp.simplify(w2/(a**2+b**2))
print('W quartic is pure (a^2-b^2)^2:', sp.simplify(w4-cW*(a**2-b**2)**2)==0)
# Units: hyper quartic = 1/3 (alpha^2/m^4) [LAW-0136, rechecked by Agent B]; Maxwell log: hyper = +1.
uq=lambda c: sp.Rational(1,3)*c/cH; ul=lambda c: c/qH
# Charge-2, mass-2 states (image annulus, Mobius): quartic scales q^4/m^4 = 1, log scales q^2 = 4.
rows=[('8 x 37 hyper',8*uq(cH),8*ul(qH)),
      ('image annulus (W+2H)/2',uq((cW+2*cH)/2),4*ul((qW+2*qH)/2)),
      ('Mobius (W-2H)/2',uq((cW-2*cH)/2),4*ul((qW-2*qH)/2))]
tot=sum(r[1] for r in rows); totl=sum(r[2] for r in rows)
for r in rows: print(r)
print('total quartic',tot,' total Maxwell log',totl)
# N=2 a-anomaly: a = (5 n_v + n_h)/24. SU(2) Nf=4 -> U(1): Delta a
da=sp.Rational(5*(3-1)+8,24); print('Delta a',da,' 8 Delta a',8*da)
print('per-multiplet: 8a(H)=',8*sp.Rational(1,24),' quartic H',uq(cH),'; 8a(W pair = 2 vectors)=',8*sp.Rational(10,24),' quartic W',uq(cW))
print('N=4 pair: 8*(2*(5+1)/24)=',8*sp.Rational(12,24),' quartic',uq(cW+2*cH),' (LAW-0136 parallel D3: one-loop = kappa/2 = 4N)')
# USp(2N+2) -> USp(2N) x U(1) with 4 fund + antisym (Aharony-Fayyazuddin-Maldacena probe), minus one free neutral hyper
N=sp.symbols('N')
nv=lambda k:k*(2*k+1); nh=lambda k:8*k+k*(2*k-1)
dnv=sp.expand(nv(N+1)-nv(N)-1); dnh=sp.expand(nh(N+1)-nh(N)-1)
print('AFM probe: dn_v',dnv,' dn_h',dnh,' 8 Delta a =',sp.expand(8*(5*dnv+dnh)/24))
