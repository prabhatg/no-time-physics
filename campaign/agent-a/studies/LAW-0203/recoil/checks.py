"""Rational polynomial checks and rounded-out certificates."""
import sympy as s
from flint import arb as A, ctx
import z3
ctx.prec=128
def prove(label,poly):
    num=s.fraction(s.together(poly))[0]
    # Recheck expanded unsimplified polynomial equalities in Z3 via a separate encoding.
    def z(expr):
        if expr.is_Number:return z3.RealVal(str(expr))
        if expr.is_Symbol:return z3.Real(str(expr))
        if expr.is_Add:return sum(z(a) for a in expr.args)
        if expr.is_Mul:
            w=1
            for a in expr.args:w*=z(a)
            return w
        if expr.is_Pow:
            a,b=expr.args
            assert b.is_Integer and b>0
            w=1
            for j in range(int(b)):w*=z(a)
            return w
        raise ValueError(expr)
    assert s.expand(num)==0
    S=z3.SolverFor("QF_NRA")
    S.add(z(num)!=0)
    assert S.check()==z3.unsat
    print(label,'unsat')
u,m,x,t,p=s.symbols('u m x t p')
# t = exp(rapidity), x = p cos(theta)
y=u*(t-1/t)/2
L=u*(t+1/t)/2
k=y+x
E2=u**2+x**2
C=m**2+u**2/2-x**2
prove('denominator',(L+k)**2-E2-2*k*(L+y))
# s denotes positive transverse spin contraction
e,l,k0,S,F=s.symbols('e l k S F')
prove('crossed',-S*(l+k0+e)+(2-S)*(l+k0-e)-2*((1-S)*(l+k0)-e))
prove('gauss',E2-k*x-(u**2-x*y))
# Integral of e times the full normalized energy shift. Constant C times log t.
I=(m**2-x*y)*(L+k)/(L*(L+y))-E2/(L+y)+(u**2-x*y)/L
B=-2*x*L-x*m**2/(u*t)+u**2/(4*t**2)
prove('radial',I*L-C-t*s.diff(B,t))
# lower endpoint y=-x, L=e, u/t=e+x. Average x and -x.
A0=-2*x*e-x*m**2*(e+x)/u**2+(e+x)**2/4
prove('lower_even',(A0+A0.subs(x,-x))/2+x*x*m**2/u**2-(e**2+x*x)/4)
U=m**2+p**2-x**2
prove('angular_derivative',s.diff(x*(m**2+U/2),x)-C.subs(u**2,U))
# upper - lower - rest, after integrating by parts
D=2*x**2+x**2*m**2/U-(m**2+p**2+x**2)/4+m**2/4-x**2*(m**2+U/2)/U
prove('angular_remainder',D-(5*x**2-p**2)/4)
prove('angular_average',(5*p**2/3-p**2)/4-p**2/6)
# Positive shifted block. One square after multiplication by its denominator.
r,b,w,d=s.symbols('r b w d')
prove('schur',d*(d*r*r+2*r*w*b)-(d*r+w*b)**2+w*w*b*b)
# Soft cloud angular integral over μ, primitive in s=1−v μ including log term.
v=s.symbols('v')
prove('soft',((v*v-(1-t)**2)/t**2)-s.diff((1-v*v)/t-t,t)-2/t)
# At m=0 and p→0 in positive-rest convention, S=1 and Gauss overlap vanishes.
prove('zero_mass',(-S*(l+k0+e)+(2-S)*(l+k0-e)).subs({S:1,e:0}))
# Scalar kinetic correction cancels p² independently at all tested p.
zq,Z,pi2,p1,p2=z3.Reals('q Z pi2 p1 p2')
s1=z3.SolverFor("QF_NRA")
s1.add(zq>0,pi2>0,p1>0,p2>0,24*pi2*Z*p1**2+zq*p1**2==0,24*pi2*Z*p2**2+zq*p2**2!=0)
assert s1.check()==z3.unsat
print("one_speed unsat")
def ticks(w):return int((w*10**10).floor().unique_fmpz())
q=A(1)/8
for P in (1,2,3):
    p=A(P)/2
    e=(1+p*p).sqrt()
    v=p/e
    shift=q*p*p/(12*A.pi()**2*e)
    shallow=shift/((4+A(P)**2).sqrt()-((A(199)/100)**2+P*P).sqrt())
    alpha=q/(4*A.pi()**2)*(((1+v)/(1-v)).log()/v-2)
    assert alpha>0 and shallow>A(1)/100
    print('limit',P,*map(ticks,(shift,shallow,alpha,(-alpha*A(10**6).log()).exp())))
