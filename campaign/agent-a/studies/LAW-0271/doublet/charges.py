"""Mass-sector charge constraints in doubled winding units."""
from z3 import Ints,Solver,sat,unsat
from math import pi,sqrt
l,c,n,p,q=Ints('l c n p q')
def test(tag,items,answer):
    s=Solver()
    s.add(*items)
    status=s.check()
    assert status==answer
    print(tag,status)
# This charge is an additional vector symmetry with neutral order field.
test('vector_forbids_L2',[l+c==0,l!=0,2*l==0],unsat)
test('vector_forbids_Lc2',[l+c==0,l!=0,2*c==0],unsat)
mass=[2+l+c==0]
test('bare_singlet_one',mass+[n==0,n+l==0],sat)
test('bare_singlet_both',mass+[n==0,n+l==0,n+c==0],unsat)
aligned=mass+[n+l==0,n+c==0,2*n==2]
test('aligned_order_mass',aligned,sat)
test('aligned_unique',aligned+[(l!=-1)|(c!=-1)|(n!=1)],unsat)
test('aligned_forbids_dimension_five',aligned+[(2*l==0)|(2*c==0)],unsat)
test('aligned_even_scalar_decay',aligned+[p==0,q==0,p%2==0,q%2==0],sat)
T=1100/27
H=pi*sqrt(86.25/90)*T*T/2.435e18*sqrt(1+.03939894866)
print('H_f GeV, scalar_decay_lambda_min, Gamma_over_H_at_1e-7',*(('%.7g'%v) for v in (H,sqrt(16*pi*H/1100),1e-14*1100/(16*pi*H))))
