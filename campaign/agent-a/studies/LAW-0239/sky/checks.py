import sympy as S
import z3 as z
rho,p,s,K,x=S.symbols('rho p s K x')
Q=1+(rho-3*p)/(4*K)
E=Q*rho-K*(Q-1)**2/2
Pi=Q*p+K*(Q-1)**2/2
D=1+3*(rho+p)*(1-3*s)/(16*K*Q)
def der(f):return f.diff(rho)+s*f.diff(p)
for a in (E+Pi-Q*(rho+p),der(E)-Q*D,der(Pi)-Q*(s+(D-1)/3)):
    assert S.cancel(a)==0
V=S.symbols('V')
assert S.cancel(Q.subs({rho:rho+V,p:p-V})-Q-V/K)==0
print('conservation, derivative and shift identities exact')
u,B,r=S.symbols('u B r')
F=(1-u*r)/(S.sqrt(1-r)*(1+B*r)**2)
poly=1-2*u-4*B+(u+5*B+2*u*B)*r-3*u*B*r*r
assert S.simplify(2*(1-r)*(1-u*r)*(1+B*r)*S.diff(F,r)/F-poly)==0
assert S.simplify(der(Pi).subs({rho:16*K*x,p:0,s:0})-x)==0
assert S.simplify(der(E).subs({rho:16*K*x,p:0,s:0})-1-7*x)==0
print('slope numerator and finite dust derivative identities exact')
def test(name,*args,want=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*args)
    check=solver.check()
    print(name,check)
    assert check==want
u,B,r,s,c,D,m,h=z.Reals('u B r s c D m h')
thermal=[u>0,u<=.125,B>=.5,r>=0,r<1]
test('initial rate falls',*thermal,1-2*u-4*B>=0)
test('slope numerator strictly increasing',*thermal,u+5*B+2*u*B-6*u*B*r<=0)
test('slope numerator positive at endpoint',*thermal,1-2*u-4*B+(u+5*B+2*u*B)-3*u*B<=0)
test('same H nontrivial branch',*thermal,u==.1,B==1,r>0,(1-u*r)**2==(1-r)*(1+B*r)**4,want=z.sat)
test('same H and same calibrated tensor transfer',*thermal,r>0,m**4*(1-r)==1,m==1)
test('causal sound condition',s>=0,3*s<=1,D>=1,3*c*D==3*s+D-1,z.Or(c<s,3*c>1))
test('dust finite reversal beyond z=2',s>=0,s<=.001,h>=2,h*h+2*s*(1+3.5*s)<=(1+4*s)*(1+7*s))
test('zero material density cannot have positive Einstein density on fixed branch',s==0,h==0,D==1+(s-3*h)/4,m==D*s-(D-1)**2/2,m>0)
