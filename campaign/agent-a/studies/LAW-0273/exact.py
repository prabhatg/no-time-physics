"""Phase/R checks, algebraic local SUGRA tests. All are satisfiability tests."""
from z3 import *
def test(label,expected,*constraints):
    solver=Solver()
    solver.add(*constraints)
    got=solver.check()
    print(label,got)
    assert got==expected
S,T,X,Y,H,U,L,C,N,D,R,Q,J=Ints('S T X Y H U L C N D R Q J')
# ordinary phase charge of superfields. H,U down/up. D,R positive pair, Q,J negative.
terms=[S==2,T==-2,X==0,Y==0,H==0,U==0,S+L+C==0,T+2*N==0,
       N+L+U==0,N+C+H==0,S+D+R==0,T+Q+J==0,D==0,Q==0]
test('ordinary',sat,*terms,L==-1,C==-1,N==1)
test('odd_chi_decay_even_SM',unsat,*terms,L%2==0)
test('QCD_phase_parity',unsat,*terms,(-2+2*(D+R+Q+J))%2!=0)
# Discrete R charges of superfields mod 2. Fermion has opposite parity.
par=[S==0,T==0,H==0,U==0,X==0,Y==0,L==0,C==0,N==0,D==1,R==1,Q==1,J==1]
allowed=[a%2==0 for a in [X,X+2*S+2*T,S+L+C,T+2*N,N+L+U,N+C+H,S+D+R,T+Q+J,L+1+1,1+1+H]]
test('R2',sat,*par,*allowed)
test('R2_fermion_L_even',unsat,*par,*allowed,(L-1)%2==0)
test('R2_gaugino_even',unsat,Int('V')==0,(Int('V')-1)%2==0)
test('R2_odd_SU2_instanton',unsat,*par,(L-1+C-1+U-1+H-1+4+3*(D-1+R-1+Q-1+J-1))%2!=0)
test('R2_odd_SU3_instanton',unsat,*par,(6+(D-1+R-1)+3*(D-1+R-1+Q-1+J-1))%2!=0)
# a nonzero constant W forbids exact continuous R with W carrying charge two
k=Int('k')
test('constant_R_greater_than_two',unsat,k>2,2%k==0)
a,b,w,h,m,F,c,d,r,v=Reals('a b w h m F c d r v')
test('stable_origin_zero_cost',unsat,a>=0,b>=0,a+b+h*h==0,Or(a>0,b>0,h!=0))
test('B_only_path',unsat,h!=0,m*m==h*h/2,m**4-h*h*m*m>=0)
test('negative_soft_rival',sat,a+b+h*h==0,h==1,a==-1,b==0)
common=[w>0,F>0,(1-3*c)*w*w==0,(1-3*c)*w*w+(1-d)*F==0,
        (r-1)*w==0,(v-1)*w*F==0]
test('tree_contact',sat,*common)
test('unique_tree_contact',unsat,*common,Or(3*c!=1,d!=1,r!=1,v!=1))
test('canonical_matter',unsat,*common,c==0)
test('minimal_stabilizer',unsat,*common,v==0)
test('order_F_and_no_w',sat,w==0,F>0,F*F-3*w*w>0)
test('flat_gravitino_with_order_only_today',unsat,F==0,w>0,F*F==3*w*w)
# Independent timing and spacing comparisons; units dimensionless, N integer.
t1,t2,x1,x2,f1,f2,q1,q2=Reals('t1 t2 x1 x2 f1 f2 q1 q2')
test('clock_dilation_at_fixed_range',sat,t1==1,t2==2,f1==2,f2==1,t1*f1==t2*f2,x1==1,x2==1)
test('length_dilation_at_fixed_duration',sat,t1==t2,t1==1,x1==1,x2==2,x1**4*q1==x2**4*q2,q1==16,q2==1)
test('calibrated_chi',unsat,q1>0,x1>0,x2>0,x1*x1*q1==1,x2*x2*q1==1,x1!=x2)
