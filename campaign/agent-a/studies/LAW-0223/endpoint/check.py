from math import comb
from flint import arb as A, arb_poly as Poly, acb as C, ctx
import sympy as s
import z3 as z
ctx.prec = 220
x = Poly([0, 1])
def sign(p):
    n = p.degree()
    # Each coefficient bounds a control point on the full unit interval.
    v = [sum((p[j]*comb(i,j)/comb(n,j) for j in range(i+1)),A(0)) for i in range(n+1)]
    assert all(t>0 for t in v)
    return min(t.lower() for t in v).str(7)
def drop(p):
    assert p[0].contains(0) and p[1].contains(0)
    return Poly(p.coeffs()[2:])
def check(base,scale):
    r=A('-1.0442993532720073','1e-11')
    t=A('.236020429128338','1e-11')
    p=A(base)+A(scale)*(x*x+r*x+t)
    d=1+x*(1-x)*p
    a=x*(1-x)*d
    h=3+x*(3-5*x)*p+x*x*(1-x)*p.derivative()
    n=2*(1-2*x)*d*h+x*(1-x)*(d*h).derivative()
    q=n*n-4*a*(n.derivative()*h-n*h.derivative())-4*h*h
    # q is divisible by x²(1−x)² by construction as checked symbolically below.
    q=drop(drop(q)(1-x))(1-x)
    q1=(n*n-4*a*(n.derivative()*h-n*h.derivative())-4*h*h).derivative().derivative()(1)/2
    print('base',base,'scale',scale,'minimum Bernstein coefficients D H',sign(d),sign(h))
    if scale=='-.8':
        assert q1<0
        print('NEC fails near 1, endpoint numerator',q1.str(8))
        return
    print('NEC numerator minimum Bernstein coefficient',sign(q))
    # Uniform perturbation enclosure, independent of the integral quadrature.
    def fun(u,analytic):
        v=A(base)+A(scale)*(u*u+r.mid()*u+t.mid())
        return v/(1+u*(1-u)*v)
    mid=C.integral(fun,0,1,rel_tol=1e-24,abs_tol=1e-26)
    assert mid.imag.contains(0) and mid.real.rad()<1e-13
    j=mid.real+A(0,'2e-11')
    amp=(-j/2).exp()*(h(1)/3).sqrt().sqrt()
    m=-(2*h+n).derivative()(1)/h(1)
    f=q1/(h(1)**2)
    print('log integral, amplitude, M1, NEC endpoint',*[v.str(10) for v in [j,amp,m,f]])
    if base=='.25':
        assert m>j.exp()/4
        print('expanding at kappa=1/16')
        if scale=='.2':
            assert f>3*m**2
            print('FLRW DEC fails near 1 for every expanding gauge')
    elif scale=='.5':
        assert m<0
        print('always contracting near 1')
    return amp
# Check the polynomial cancellations for a general quadratic.
u,A0,A1,A2=s.symbols('u A0 A1 A2')
p=A0+A1*u+A2*u*u
D=1+u*(1-u)*p
a=u*(1-u)*D
J=2*u*a
H=3+u*(3-5*u)*p+u*u*(1-u)*p.diff(u)
g=(1-u)*H
assert s.cancel(1+J.diff(u)/(2*u)-g)==0
N=2*(1-2*u)*D*H+u*(1-u)*(D*H).diff(u)
assert s.cancel(a*(g*J).diff(u)/(g*J)-N/H)==0
Q=N*N-4*a*(N.diff(u)*H-N*H.diff(u))-4*H*H
for i in [0,1]:
    assert Q.subs(u,i).expand()==Q.diff(u).subs(u,i).expand()==0
assert (N+2*H).subs(u,1).expand()==0
for c,d in [('.7','.5'),('.25','.2')]:
    win=check(c,d)
    lose=check(c,'-'+d)
    assert lose/win>A('1.02021')
    print('amplitude ratio', (lose/win).str(10))
check('.7','-.8')

def deny(label,*facts):
    solver=z.SolverFor("QF_NRA")
    solver.add(*facts)
    res=solver.check()
    print(label,res)
    assert res==z.unsat
e,n,w,y,lam,v,b,B,D=z.Reals('e n w y lam v b B D')
deny('large joint error',e>0,n>=1,n*e**2<=z.RealVal('0.00000001'),w>=1-3*e**2,2*n*(1-w)>=z.RealVal('.000001'))
deny('simultaneous tolerance',e>0,e<=z.RealVal('.0001'),w>=1-3*e*e,v>0,4*w*v*v==1,y>=z.RealVal('.99'),y<=z.RealVal('1.01')*v)
deny('projective DEC',lam>=z.RealVal(31)/32,b>=1,D<=-lam*b,B>=0,B<b*lam**2,D*D<=B)
deny('order and scale invariance',e>0,lam==1-e,y>=0,y<=1,v==1-lam*y,v>0,v-e*y!=1-y)
tau,x0,s0,bs,bx,ys,yx=z.Reals('tau x0 s0 bs bx ys yx')
deny('finite diamond comparison',e>0,e<=z.RealVal('.0001'),lam==1-e/32,
    tau>=0,tau<=e/256,x0>=0,x0<=1,s0>=0,s0<=1,
    x0<=s0*(1+tau),s0<=x0+tau,bs==1-lam*s0,bx==1-lam*x0,
    z.Or(8*bs<7*bx,8*bs>9*bx))
deny('finite diamond cap',bs>0,bx>0,8*bs<=9*bx,e>0,e<=z.RealVal('.0001'),
     yx>=0,ys>=0,ys<e,yx*bx<=ys*bs*(1+z.RealVal('.001')),2*yx>=3*e)
assert 3*9**4*9 < 19*7**4*4
deny('finite TV',e>0,n>=1,n*e**2<=z.RealVal('0.00000001'),w>=1-19*e**2,2*n*(1-w)>=z.RealVal('.0000004'))
deny('mean-square obstruction',e>0,n>=1,38*n*e**2<=z.RealVal('.0000004'),y>=z.RealVal('.47'),v>=0,y*y<=4*38*n*e**2*v,v<=138000)
