"""Reduced polynomial consequences. Inputs are symbolic identities checked separately."""
import z3 as z
def test(name,want,*expr,show=False):
 s=z.SolverFor('QF_NRA')
 s.set(timeout=15000)
 s.add(*expr)
 result=s.check()
 print(name,result)
 assert result==want
 if show:print('witness',[(str(k),str(s.model()[k])) for k in sorted(s.model().decls(),key=str)])
X,Y,T,N,C,P,E,q,a,b=z.Reals('X Y T N C P E q a b')
sat,unsat=z.sat,z.unsat
test('complex X velocity',unsat,a*a-b*b==0,2*a*b==0,z.Or(a!=0,b!=0))
test('weight defect',unsat,z.Or(*[z.BoolVal(i not in (1,4) and (8-i)%3==1) for i in range(7)]))
test('Y contribution alone cancels the derivative at first X zero',sat,Y*Y==18*T*T,T==1,show=True)
normal=9*N+2*T*Y==0
chi=9*C-18*T*T+Y*Y==0
row=2430+54*N*Y-58*Y*Y*T+180*T**3-90*T*C==0
pre=[normal,chi,row]
test('necessary product',unsat,*pre,2*T*Y**2!=81)
test('pre-Euler survivor',sat,*pre,Y==3,show=True)
test('T zero',unsat,*pre,T==0)
test('Y zero',unsat,*pre,Y==0)
hyp=[*pre,4*P==54*T+E,P==0,E==0]
test('joint seventh',unsat,*hyp)
for j in [0,2,3,4,5]:
 test('drop '+['normal','chi','T','Euler','radial','stationary'][j],sat,*(hyp[:j]+hyp[j+1:]),Y==3)
test('omitting chi alone still fails',unsat,normal,row,T==0)
test('added eta slope breaks Euler inference',sat,*pre,P==0,E==0,4*P==54*T+E+3*a*Y,Y==3,show=True)
test('balanced correction unique',unsat,928+120*q==0,15*q!=-116)
test('balanced base obstructed',unsat,q==0,928+120*q==0)
test('balanced degree five repaired',sat,928+120*q==0,show=True)
test('charged rank product required',unsat,X*Y*T!=0,X**4*Y*T**3==0)
