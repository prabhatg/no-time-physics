from z3 import Reals, SolverFor, unsat
import sympy as S
a,b,c,d,e,f,g,h=Reals('a b c d e f g h')
def check(label,*conds):
    z=SolverFor('QF_NRA')
    z.add(*conds)
    assert z.check()==unsat
    print(label,'unsat')
check('visible spin window',a>0,b>=0,100*b<a,c>=0,d>=0,
      c*a*a<=2*b*b,d*a*a<=4*b*b,10000*(1-c-d)<9994)
check('mixed spectral bound',a>0,b>0,b<=1/100,d>0,c>=0,e>=0,
      (a-2*d)**2>=c,4*b*b*e==(a-2*d)**2,2*e<c)
check('energy margin',a>=0,b>=0,c>=0,a*a<=12*b*b,c<=a+b/4,4*b<c)
check('pure string floor',a>=0,b>=0,c>=0,d>=0,e>=0,c>=a*b,e<=d,c-e<a*b-d)
check('optical sign',a>=0,b>a,d>0,e>=0,e/(b+d)>e/(a+d))
check('no passive inverse',a>0,b>0,c>0,d>0,a<b,d>=c,a*c>=b*d)
# Verify both active branches with exact Wilson blocks.
m=S.symbols('m',real=True)
r,k=S.expand_complex((m+S.I)**12).as_real_imag()
w=(m*m+1)**6-r
for expr in [k,w,k-100*w,(m*m+1)**6-400*k]:
    assert all(v>0 for v in S.Poly(S.expand(expr.subs(m,m+13005)),m).all_coeffs())
x=S.Matrix([[0,1],[1,0]])
g=S.kronecker_product(x,S.eye(2))+S.I*S.kronecker_product(S.diag(1,-1),x)
assert g*g==S.zeros(4)
assert (g.subs(S.I,5)**2)%13==S.zeros(4)
assert (5*5+1)%13==0 and (3*3+3+1)%13==0
assert all(int(S.binomial(13,i))%13==0 for i in range(1,13))
assert (108*10**12*pow(5,-1,13))%13!=0
assert 2*(4096*9+64*(32+12+45*16**2)+192*(1024+2))+2<10**9
print('n >= 1000, W/k < .01, 3k < .01, G^2=0, 108-cleared 2k survives')
# Independent local spin-color row norms for hops in the two orientations.
for sig in [x,S.Matrix([[0,-S.I],[S.I,0]]),S.diag(1,-1)]:
    for t in [1,-1]:
        u=(sig*t/(2*S.I)).row_join(-S.eye(2)/2)
        assert u*u.adjoint()==S.eye(2)/2
print('six hopping row blocks, squared norm 1/2')
