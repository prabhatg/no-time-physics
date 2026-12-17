from z3 import Reals, SolverFor, unsat
import sympy as s
a,b,c,d,e,f,g,h = Reals('a b c d e f g h')
def check(tag,*args):
    z=SolverFor("QF_NRA"); z.add(*args)
    assert z.check()==unsat
    print(tag,'unsat')
check('passive sign',a>0,b>a,c>0,d>=0,d/(c+a)<d/(c+b))
check('triplet loss',a>=0,b>=0,4*a+b>=66,11-2*a/3-b/6>0)
check('compositeness',a>0,b>=0,c>0,a+b*c<=0)
check('spectral leakage',a>0,b>=0,c>=0,d>=0,b*100<=a,b*b>=a*a*c,b*b>=a*a*d/4,10000*(1-c-d)<9995)
check('nonresonance',a!=0,b!=0,h!=0,a*b==h*g,g==0)
# Integer polynomials, no real trigonometric solver. k = Im (m+i)^12 / (m²+1)^6
m=s.symbols('m',real=True)
r,k=s.expand_complex((m+s.I)**12).as_real_imag()
r=s.expand(r);k=s.expand(k)
w=(m*m+1)**6-r
def positive(p):
    assert all(v>0 for v in s.Poly(s.expand(p.subs(m,m+13005)),m).all_coeffs())
positive(k);positive(w);positive(k-100*w);positive((m*m+1)**6-200*k)
print('exact 0<W<k/100 and 0<3k/2<.01, all m>=13005')
I=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
Z=s.diag(1,-1)
G=s.kronecker_product(X,I)+s.I*s.kronecker_product(Z,X)
assert G**2==s.zeros(4)
assert (5*5+1)%13==0 and (3*3+3+1)%13==0
A=s.Matrix(G.subs(s.I,5))
assert (A**2)%13==s.zeros(4)
assert (10**12*pow(10,-1,13))%13!=0
assert all(int(s.binomial(13,j))%13==0 for j in range(1,13))
print('Wilson nilpotence over C and mod 13, cyclotomic specialization, nonzero k and Frobenius')
print('null without Wilson hopping',((s.I*s.kronecker_product(Z,X))**2).trace())
