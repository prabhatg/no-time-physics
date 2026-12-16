import sympy as S
import z3 as Z
s,a,b,c=S.symbols("s a b c",positive=True)
r=S.sqrt(s)
D=a+b*r+c*s
assert S.simplify(-4*r*D**3*S.diff(s/D,s,2)-(3*a*b+(8*a*c+b*b)*r+3*b*c*s))==0
print('exact chord concavity numerator')
x,y=Z.Reals("x y")
def exclude(name,*H):
    t=Z.SolverFor("QF_NRA")
    t.add(*H)
    print(name,t.check())
    assert t.check()==Z.unsat
exclude("heavy Dirac monotonicity",x>0,x<1,x*(1-x)>=(3-x)*(5-2*x))
q=Z.Real('q')
exclude("wave decreasing in t",q>0,x>=0,y>x,(y+q)*(y+4*q)<=(x+q)*(x+4*q))
