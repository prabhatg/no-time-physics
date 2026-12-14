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
xr,xi,yr,yi,a,b=z.Reals('xr xi yr yi a b')
def mul(u,v):
 x,y=u;r,s=v
 return x*r-y*s,x*s+y*r
def nz(u):return z.Or(*[v!=0 for v in u])
x2=mul((xr,xi),(xr,xi))
p=mul(mul(x2,(yr,yi)),mul((a,b),(a,b)))
# Complex multiplicativity of norms, followed by a nonnegative real product check.
test('complex norm',unsat,p[0]**2+p[1]**2!=(xr*xr+xi*xi)**2*(yr*yr+yi*yi)*(a*a+b*b)**2)
test('fifth obstruction on both complex charts',unsat,P>0,N>0,Y>0,P**2*N*Y**2==0)
test('drop x',sat,xr==0,xi==0,yr==1,a==1,*[i==0 for i in p])
test('drop y',sat,yr==0,yi==0,xr==1,a==1,*[i==0 for i in p])
test('separator norm',unsat,P>0,N>0,Y>0,P**4*N*Y**3==0)
test('derivative misses eta control',sat,54*X==Y**2-18*T**2,X==0,T==1)
# Scalar names are squared complex norms.
test('sixth r row forces eta zero',unsat,P>0,Y>0,T>0,N>0,N*P**2*Y**2*T==0)
test('sixth reciprocal incompatible',unsat,P>0,Y>0,T>0,N>0,P**2*Y**2*T*N==0)
test('zero v loses test',sat,P>0,Y>0,N>0,T==0,P**2*Y**2*T*N==0)
test('free shape constant defeats naive integration',sat,N==2,N+a==0)
