"""Gauge placement, charge, atomic rates and stability. All scales dimensionless."""
import sympy as s
import z3 as z
from flint import arb as R,ctx
ctx.prec=168
a,b,g,Z,u=s.symbols('a b g Z u', positive=True)
w=s.symbols('w', real=True)
def fields(a,b,g,w):
    er=(1-w)+w*b*b/(a*g)
    et=(1-w)+w*g/a
    mr=(1-w)+w*a*g/(b*b)
    mt=(1-w)+w*a/g
    return er,et,mr,mt
er,et,mr,mt=fields(a,b,g,w)
x,y,t=s.symbols('x y t')
V=g*b*b
D=[g,b,b]
E=[V/(a*i*i) for i in D]
M=[a*i*i/V for i in D]
assert all(s.cancel(i*j-1)==0 for i,j in zip(E,M))
# Static Green function normalization 1/sqrt(det(E) x.E^-1.x)
assert s.cancel(s.prod(E)*sum(i*i/j for i,j in zip([x,y,t],E))-(g*g*x*x+b*b*(y*y+t*t))/a**2)==0
assert s.cancel((mt/et).subs(w,1)-(a/g)**2)==0
assert all(s.cancel(v.subs(w,1)-(a/b)**2)==0 for v in [mt/er,mr/et])
assert s.cancel((mr*er-mt*et)-w*(1-w)*(a*a-b*b)*(g*g-b*b)/(a*g*b*b))==0
print('Maxwell reciprocal pairs, Coulomb Green function and birefringence exact')
# Full Fourier spatial Maxwell matrix incl. Gauss constraint, radial and one transverse k
K=s.Matrix([[0,0,y],[0,0,-x],[-y,x,0]])
ee,ff,mm,nn=s.symbols('ee ff mm nn')
D0=t*s.diag(ee,ff,ff)+K*s.diag(mm,nn,nn)*K
assert s.expand(D0.det()-t*(t*ff-nn*x*x-mm*y*y)*(t*ee*ff-nn*(ee*x*x+ff*y*y)))==0
print('all directional Maxwell dispersion polynomials exact')
e,m=1-w+w/u,1-w+w*u
assert s.cancel(m-1+u*(e-1))==0
assert s.cancel(m/e-1-w*(u*u-1)/(u*e))==0
# First-order hydrogenic angular shifts from a radial axis, delta=g/b-1
# relative potential = (1+(2 delta + delta^2) cos^2)^(-1/2)
d=s.symbols('d')
assert s.diff((1+(2*d+d*d)*t*t)**(-s.Rational(1,2)),d).subs(d,0)==-t*t
for shape,r in [(1,s.Rational(1,3)),(t*t,s.Rational(3,5)),(1-t*t,s.Rational(1,5))]:
    assert s.integrate(shape*t*t,(t,-1,1))/s.integrate(shape,(t,-1,1))==r
print('isotropic light and charge inversion, S and P angular averages exact')
def check(name,*f,expected=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*f)
    out=solver.check()
    print(name,out)
    assert out==expected
u,w,e,m,p,k,a,g,b,v,R0,H=z.Reals('u w e m p k a g b v R H')
base=[u>0,w>0,w<=1,e*u==(1-w)*u+w,m==1-w+w*u]
check('electric and magnetic positivity',*base,z.Or(e<=0,m<=0))
check('equal cone with unequal ratios',*base,e==m,u!=1)
check('equal electrostatic calibration with unequal ratios',*base,e==1,u!=1)
check('mixed inverse uniqueness',*base,e!=1,v*(e-1)==1-m,v!=u)
check('clock can be tuned while photon speed differs',*base,u==.5,R0>0,R0==e,m!=e,expected=z.sat)
check('pure Maxwell speed independent of common coupling',*base,w==1,m!=e*u*u)
check('angular degeneracy away from special axes',a>0,b>0,g>0,a!=b,g!=b,(a*a-b*b)*(g*g-b*b)==0)
# Electron mass=1, vacuum emission condition 2 (p-u H)=(1-u^2)k
on=[u>0,u<1,H>0,H*H==1+p*p,k>0,2*(p-u*H)==(1-u*u)*k]
check('Cherenkov below threshold',*on,H*H*(1-u*u)<=1)
check('Cherenkov above threshold',*on,u==.5,p==.75,H==1.25,H-u*k>0,expected=z.sat)
check('pair kinematic exclusion',u>0,u<=1,k>0,(u*u-1)*k*k>=4)
check('pair threshold accessible',u>1,k>0,(u*u-1)*k*k==4,expected=z.sat)
print('isotropic sample, gauge weight, photon speed, static coupling, atomic rate, travel time, emission channel and threshold (m_e)')
for tag,ratio in [('vacuum',R(1)),('center',R('.5049009900990099')/R('.99')),('cosmic',R('1.0304109755658097')/R('.99'))]:
    for f in [R(0),R(1)/2,R(1)]:
        e,m=1-f+f/ratio,1-f+f*ratio
        v=(m/e).sqrt()
        if v<1:chan,limit='electron',1/(1-v*v).sqrt()
        elif v>1:chan,limit='photon',2*v/(v*v-1).sqrt()
        else:chan,limit='none',0
        print(tag,*[format(float(i),'.10g') for i in [f,v,1/e,1/e**2,1/v]],chan,format(float(limit),'.10g'))
# Frozen patch eigenvalues rounded from fluid/kernel.py prepare(.7)
a,b,g=R('.50490099'),R('.9905100541869245'),R('.9917070618902639')
print('shell weight, radial, tangent ordinary, tangent extraordinary, fractional splitting')
for w in [R(0),R(1)/2,R(1)]:
    er,et,mr,mt=fields(a,b,g,w)
    vr=(mt/et).sqrt()
    vo=(mr/et).sqrt()
    vx=(mt/er).sqrt()
    print(*[format(float(i),'.11g') for i in [w,vr,vo,vx,vo/vx-1]])
    assert min(er,et,mr,mt)>0
    if w==R(1)/2:assert vo<vx
d=g/b-1
print('shell pure hub static factors along radius,tangent and first order P splitting in units reduced mass times effective alpha squared / n²')
print(*[format(float(i),'.11g') for i in [a/g,a/b,d*2/5]])
