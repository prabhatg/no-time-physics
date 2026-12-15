"""Exact algebraic consequences, QF_NRA over the reals."""
import z3 as z
def test(name,*clauses,expected=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.set(timeout=10000);s.add(*clauses)
    r=s.check()
    print(name,r)
    assert r==expected

v,w,t,a,b,e,M,c=z.Reals('v w t a b e M c')
test('one orbit, some charged overlap',t*a==v*e,t*b==w*e,e!=0,M!=0,w!=2*v,(b-2*a)*M==0)
test('zero soft overlap control',t*a==v*e,t*b==w*e,e==0,M!=0,w!=2*v,(b-2*a)*M==0,expected=z.sat)
test('sin/f cannot add',-1<c,c<1,c*(2+c)==1+2*c*c)
# Lifting a symmetric conserved source.
q=z.Reals('q0 q1 q2 q3')
C=z.Reals('C0 C1 C2 C3')
x=z.Reals('x0 x1 x2 x3')
test('coarse transverse implies fine transverse',
    sum(i*j*k for i,j,k in zip(q,C,x))==0,
    sum(i*(j*C[3]*k) for i,j,k in zip(q,C,x))!=0)
# For two aliases with nonnegative weights w_i and decay r_i,
# a negative first reflected 2x2 minor cannot occur.
u,r=z.Reals('u r')
test('first reflected minor',v>=0,w>=0,u>0,r>0,
    (v*u+w*r)*(v*u**3+w*r**3)<(v*u**2+w*r**2)**2)
# On a spatial momentum with x>0, pair the temporal aliases.
# 1/(x+8−8c)+1/(x+8+8c) is increasing in c².
x=z.Real('x')
test('folding positive coefficient',x>0,c>=0,c<=1,(x+8)**2-64*c*c<=0)
test('joint subtraction',v+t*w-t*w!=v)
