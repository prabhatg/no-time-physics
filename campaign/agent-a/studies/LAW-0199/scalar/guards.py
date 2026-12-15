from z3 import *
def test(label,terms,expect=unsat):
 s=SolverFor('QF_NRA')
 s.add(*terms)
 result=s.check()
 print(label,result)
 assert result==expect
T,E,X,Y,k,h,l,r,Q,N,A,B,F,S,W,D=Reals('T E X Y k h l r Q N A B F S W D')
test('no positive common speed',[T>E,E>0,k>0,X>0,Y>0,X*X==T*T+k,Y*Y==E*E+k,X-Y>=T-E])
test('unequal shell costs',[T>E,E>0,k>0,h>0,X>0,Y>0,X*X==T*T+k,Y*Y==E*E+h,X-Y>T-E],sat)
test('three separated charges',[N>=3,Q*100>=99,N*Q<=Q*0+RealVal('2.84')])
test('larger net sector',[100*Q>=99,100*S>=186,Q+S<=RealVal('2.84')])
test('scalar minimum',[Or(A==0,A==1),Or(B==0,B==1),F*F-2*F*(A+B)+A+B < -2*A*B])
test('rank-one monotonicity',[l>0,r>l,D>=0, A*(l+D)==1,B*(r+D)==1,A<=B])
test('spin strong sign',[100000*T<=11889,100000*X>=12202,T>=X])
test('sea forecast fails',[100000*T>=300214,100000*X<=226109,T<=X])
