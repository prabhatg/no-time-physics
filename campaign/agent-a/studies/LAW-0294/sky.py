"""High energy expansion in spatial lattice units. Mass counts as p² at threshold."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=172
t,m,x,y,c=S.symbols("t m x y c")
# cosh E=1+P/2, E²=P−P²/12+...
W=m*t**2+t**2/2-c*t**4/24
for name,factor in [('plaquette',1),('Wilson',4),('improved',1)]:
    C=S.Rational(1,8) if name=='improved' else 0
    P=t**2-c*t**4/12 if name=='plaquette' else (t**2+(2*C-S.Rational(1,3))*c*t**4+W**2)/(1+W)
    # temporal derivative sin(iE)+C sin³(iE) gives correction −2C E⁴ to E².
    e=S.series(P-(S.Rational(1,12)-2*C)*P**2,t,0,5).removeO().expand()
    print(name,e)
    assert S.expand(e-(0 if factor==1 and name=='plaquette' else m**2*t**4)-t**2+factor*(1+c)*t**4/12)==0
u=x*(1-x)
poly=S.expand(u*((x**3+(1-x)**3)/3-S.Rational(1,12)))
assert S.expand(poly+(u-S.Rational(1,8))**2-S.Rational(1,64))==0
print('share',(S.Rational(1,2)-S.sqrt(2)/4).evalf(12))
for d in (1,3):
    C=1+A(1)/d
    E=A('1.42e6'); m=A('.000511')
    cut=E**2*C.sqrt()/(8*m)
    delay=A('7.32e11')*(C/12).sqrt()
    print('active directions, inverse a GeV survival proxy, GRB proxy',d,cut.str(11),delay.str(11))
    # bracket energy difference for equal fixed asymmetric shares, finite mass in lattice units
    a=A('1e-8'); x=(1-1/A(2).sqrt())/2
    def energy(p,photon):
        t=p/A(d).sqrt()
        W=a+d*(1-t.cos())
        z=2*d*(1-t.cos()) if photon else (d*t.sin()**2+W*W)/(1+W)
        return 2*(z.sqrt()/2).asinh()
    for r in ('0.999','1.001'):
        k=A(r)*(64*a*a/C).sqrt().sqrt()
        gap=energy(k,True)-energy(k*x,False)-energy(k*(1-x),False)
        assert (gap<0 if r=='0.999' else gap>0)
        print('trial',r,gap.str(11))
print('paired/fixed-axis information',S.Rational(13,9),'unknown common offset profile',S.Rational(1,18))
