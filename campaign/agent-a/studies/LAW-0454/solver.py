"""Exact QF_NRA probes. Failed or unknown results abort replay."""
from z3 import *
l,r,s,x,t,k,a,b,c,d,y,z=Reals('l r s x t k a b c d y z')
def test(label,goal,*clauses):
    q=SolverFor("QF_NRA")
    q.set(timeout=5000)
    q.add(*clauses)
    status=q.check()
    print(label,status)
    assert status==goal
    if goal==sat:
        assert all(is_true(q.model().eval(p,model_completion=True)) for p in clauses)
unit=[s>0,l>0,r<0,l*r==-s*s]
test('positive_diagonal_norm',unsat,*unit,a>0,b>0,a*r==b*l)
test('real_tangent_spectrum',unsat,*unit,x*x==l*r)
test('massless_transport',sat,*unit,l==1,r==-1)
test('mass3_same_scale',sat,*unit,l==2,2*r==-1,s==1,2*(l+r)==3)
test('shift_keeps_product',unsat,*unit,x*y==1,(l*x)*(r*y)!=-s*s)
test('variable_rapidity',unsat,t+s+d==0,t+s-d==0,d!=0)
test('invariant_current',unsat,a*l==b*r,a*r==b*l,a!=0,l*l!=r*r)
test('sterile_R_massive_L_current',unsat,*unit,a==0,a*r==b*l,b!=0)
test('family_tau_negative',unsat,x>=1,b>200,c< -3400,a*a==1,a+c==2*b*x)
test('cosmic_spacing_box',unsat,x>=1,b>206,b<207,c>3476,c<3478,a*a==1,
     a+c==2*b*x,t>=0,t<1,t*t*(x*x-1)==b*b-a*c)
test('parity_static',unsat,k*x==-k*x,x!=0,k!=0)
test('time_reversal_static',unsat,k*y==k*(-y),y!=0,k!=0)
test('pseudoscalar_reference',sat,x==1,2*k==1,k*x==(-k)*(-x))
# two compositions with binding fractions x,y and anomalous weight k
test('universal_binding',unsat,x!=y,1+k*x==1+k*y,k!=0)
test('common_gap_total',unsat,b!=0,d!=0,a==x*b,c==x*d,a*d!=c*b)
test('bench_bias_margin',unsat,1000*x<=15,1000*x>=-15,Or(25+64*x<=Q(41,2),16+64*x>=Q(41,2)))
test('gas_decision_both_signs',unsat,40*x<=1,40*x>=-1,8*a<=Q(65,100),a>=0,
     Q(1,2)+x<=Q(235,1000)+Q(29,10)*a)
test('independent_newton',sat,s==1,a==1,b==2,a*x*s*s==1,b*y*s*s==1,x!=y)
test('flat_dilation',sat,x==1,y==2,a*x==b*y,a>0,b>0,x*x!=y*y)
test('Xe_blind',sat,100000*x+337337*y==0,x>0,x<1,y<0,y> -1)
test('optical_passivity_bound',unsat,2*x==1,2*y==1,c*c+d*d==1,
     (c*x-d*y)**2+(d*x+c*y)**2>x*x+y*y)
