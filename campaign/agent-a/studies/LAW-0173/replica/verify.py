"""Odd rotation quotients, normal Hodge pairing and scalar relative entropy."""
import sympy as sy
import z3 as z

X, xi = sy.symbols('X xi')
N = sy.symbols('N', positive=True)
def odd(Ni):
    # X represents exp(2 pi i / Ni). All operations exact over Q[X]/Phi.
    ring = lambda p: sy.Poly(p, X, domain='QQ')
    P = ring(sy.cyclotomic_poly(Ni,X))
    chi = lambda j: X**(j%Ni)+X**((-j)%Ni)
    total = [ring(0) for _ in range(3)]
    for j in range(1,Ni):
        g = ring(2-chi(j)).invert(P)
        for i,c in enumerate([1,-2*chi(j*((Ni+1)//2)),chi(j)]):
            total[i] = (total[i]+g*ring(c)).rem(P)
    return [a.as_expr()/Ni for a in total]

k0 = (N**2-1)/(12*N)
models = [k0,2*k0,2*k0-(1-1/N)]
print("N signed fixed-plane trace coefficients scalar Dirac Maxwell")
for ni in range(1,18,2):
    answer = odd(ni)
    assert answer == [a.subs(N,ni) for a in models]
    print(ni,*answer)

def weight(k):
    return sy.expand(6*k.diff(N).subs(N,1))
s,d,v = [weight(k) for k in models]
sc = weight(k0-xi*(1-1/N))
assert (s,d,v,sc) == (1,2,-4,1-6*xi)
print("area coefficients scalar Dirac Maxwell scalar(xi)",s,d,v,sc)
b0,b1,t = sy.symbols('b0 b1 t')
paired = 2*t+b1-2*(t+b0)
assert paired == -(2*b0-b1)
assert v-2*s == -6
print("normal vector excess over paired scalars",paired)
print("real Weyl gauge xi covariant polarization")
for a,b,c in [(4,45,12),(4,48,12)]:
    for u in [0,sy.Rational(1,6),sy.Rational(1,3)]:
        print(a,b,c,u,a*sc.subs(xi,u)+b*d/2+c*v,a*s+b*d/2+2*c*s)

x = sy.symbols('x', real=True)
phi = sy.exp(-x*x/2)
boost = lambda y: sy.integrate(x*y,(x,0,sy.oo))
C = boost(phi.diff(x)**2/2)
I = C-xi*boost((phi**2).diff(x,2))
W = -xi*phi.subs(x,0)**2
assert C == sy.Rational(1,4) and sy.expand(I-W-C) == 0
for u in [0,sy.Rational(1,6),sy.Rational(1,3)]:
    print('wave xi / Kimp / Wald / relative',u,I.subs(xi,u),W.subs(xi,u),C)

a,b,c,h,A = z.Reals('a b c h A')
def check(name,*tests):
    solver = z.Solver()
    solver.add(*tests)
    answer = solver.check()
    print('Z3',name,answer)
    assert answer == z.unsat
cov = a*(1-6*h)+b-4*c
pol = a+b+2*c
check("no equality if Maxwell and nonnegative xi",a>=0,c>0,h>=0,cov==pol)
check("SM minimal sign",a==4,b==45,c==12,h==0,cov<=0)
check("SM conformal sign",a==4,b==45,c==12,h==z.Q(1,6),cov>=0)
check("unique SM equality requires xi=-3",a==4,b==45,c==12,cov==pol,h!=-3)
check("boundary cancellation all amplitudes",A*A*(z.Q(1,4)-h)-(-A*A*h)!=A*A/4)
check("improved-only boost can fail positivity",A!=0,h>z.Q(1,4),A*A*(z.Q(1,4)-h)>=0)
