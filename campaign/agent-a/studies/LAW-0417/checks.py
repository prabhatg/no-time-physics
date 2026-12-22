from z3 import Real, Reals, Solver, Or, And, unsat, sat, RealVal
def test(label,expect,*conds):
 s=Solver();s.add(*conds);r=s.check();print(label,r);assert r==expect
a,b,c,d,t,u,p,q=Reals('a b c d t u p q')
test('atmospheric',unsat,c>0,a*c==(1-a)*c,a*2!=1)
test('dirac',unsat,a*b!=0,4*a*b*c==0,c!=0)
test('endpoint loophole',sat,a==0,4*a*b*c==0,c!=0)
test('isotropic maximal imaginary',unsat,a*a+b*b+c*c+d*d==1,a*a+b*b==c*c+d*d,a*c+b*d==0,4*(a*d-b*c)**2!=1)
test('null normalized row',unsat,a+b+c==1,b>RealVal('.5744'),t>=b-a-c,t<=RealVal('.1488'))
test('sharp root optimum',unsat,a>0,b>0,c>0,d>0,c*c==a*b,(a-d)*(d-b)*c>(a-c)*(c-b)*d)
test('covariance',unsat,1+(t-a)*p==0,1+(t-b)*q==0,p-q+(a-b)*p*q!=0)
for lower,upper in [(-138,30),(-92,-4)]:
 for sign in [-50,50]:
  test('T2K NOvA interval %d %d'%(lower,sign),sat if sign<0 else unsat,
      Or(*[a==sign+x for x in [-200,0,200]]),lower<=a,a<=upper)
for i,x in enumerate(['20.19274','6.007618','68.891154','4.003984','23.24435','5.072228','71.95555','3.2636']):
 test('below 5.99147 '+str(i),sat if float(x)<5.99147 else unsat,a==RealVal(x),a<RealVal('5.99147'))
for i,x in enumerate(['1.428','3.674','18.795','48.627']):
 test('KamLAND all responses '+str(i),unsat,a>=28,a<=122,a==122,RealVal(x)>a)
test('KamLAND strong response IO',sat,a>=28,a<=122,RealVal('48.627')>a)
