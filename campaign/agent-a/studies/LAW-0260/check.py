from flint import arb as A,ctx
import z3 as z
import numpy as np
from math import log,pi
x,y,g,b,c,t,h,d,v,u,k,m=z.Reals('x y g b c t h d v u k m')
def test(name,expected,*args):
 s=z.Solver();s.add(*args);assert s.check()==expected;print(name,expected)
test('diag_max',z.unsat,x>=0,x<=1,3125*x**3*(1-x)**2>108)
test('width',z.unsat,b>=0,3125*b*b<=729*108,y>=0,y<=.004,v*(b+y+1)==b+y,v>.84)
test('clears',z.sat,b==260,v*(b+1)==b,g==2.858,g*(1-v)<.06*v)
test('same_mass',z.sat,x==1,y==0,h>0,k==0,(x*x+y*y)*(h-k)**2>1)
test('kinetic_null',z.unsat,h==k,(h-k)**2>0)
test('determinant',z.unsat,x*x+y*y==1,(b*x+c*y)*d*x-(-b*y+c*x)*d*y!=b*d)
test('signed_gate',z.unsat,b>0,g>0,g*(1-v)<b*v,(g+b)*v<=g)
for j1,j2 in [('mirror',7.447),('free',2.858)]:
 for tag,q in [('equal','.5'),('cold','.000004'),('small','.01')]:
  test(j1+tag,z.unsat if tag=='equal' else z.sat,u==z.RealVal(q),v+u==1,j2*u<.3*v)
for tag,q in [('isolated','.000004'),('colder','1e-9'),('filled','1e-10')]:
 test(tag,z.sat if tag=='colder' else z.unsat,u==z.RealVal(q),u<=(2.94e-11 if tag=='filled' else 3.5e-8))
test('noBsource',z.unsat,x==0,y==0,x==y,y>0)
test('equalAsymmetry',z.sat,m==5.4,x==1,y==1,m*y==5.4*x)
test('untied',z.sat,x==1,y>0,m==1,m*y==5.4*x)
test('thermal_moving',z.unsat,u>=0,t>0,u<2*t,u*u>=4*t*t)
test('barrier',z.unsat,d>0,h>0,h<=1,x<=h,b>0,b<4*d,x*b>=4*h*d)
test('units',z.sat,x>0,t>0,k>0,k!=1,g==k*x,b*k==t,b*g==x*t)
for ctx.prec in (160,256):
 def say(tag,*xs):print(ctx.prec,tag,*(x.str(11) for x in xs))
 P=A.pi();G=A('1552498.707');M=A('2.435e18');f=(M*A('.938272')).sqrt()
 m=A(32).sqrt()*G**2/f;H=G**2/(A(3).sqrt()*M);a=m**3/(32*P*f**2)
 c=A(43)/7*(A('10.75')/A('106.75'))**(A(1)/3)
 d=A('3.044')+A(8)/7*(A(11)/4)**(A(4)/3)
 z1=4*A('.08')**2/P**2
 for v in map(A,['.3','.1','.06']):
  say('threshold_free_mirror',v,c/(c+v),d/(d+v))
 x=A(6000)/m;B=12*(4*P)**2*x*x*(1-x*x)**2
 limit=27*(A(108)/3125).sqrt()
 say('m diagMax diagDeltaFloor rot rotV rotDelta',m,limit,c/(limit+A('.004')),B,(B+z1)/(1+2*z1+B),(c+d*z1)/(B+z1))
 assert c/(limit+A('.004'))>A('.56') and (c+d*z1)/B<A('.012')
 # maximum useful reservoir per Hubble time, no inverse heating
 T=A(18000);X=A(90000)/m;r=T/m;t=r/2;u=X*X-1
 lo=1/(1+(u/(2*r)).exp());hi=1/(1+((u+2)/(2*r)).exp())
 w=12*X**2*(u*u-4*t*t).sqrt()*(u+2*t*t)*(lo-hi)
 need=4*P**2*A('106.75')/30*(T/G)**4*H/a
 say('barrier_Gamma_over_A required_fraction_gg seedEnergyFraction',w,need,(need-w)/z1,need*a/(4*H))
 assert (need-w)/z1>A('.14')
 # KSVZ charge -1/3, N_DW=1
 ag=(A('1.92','.04')-A(2)/3)/(2*P*A('137.036')*f)
 say('gPhoton gap n1 n2',ag,A('5.8e-11')/ag,(A('.0755')**4).sqrt()/f,A(2).sqrt()*A('.0755')**2/f)
 ratio=f*A('.001')/90000
 say('LambdaRatio neededInverseCouplingShift',ratio**(A(2)/27),ratio.log()/(3*P))
 for Q in [A(6000),A(90000),f*A('.001')]:
  y=Q/f-A('9.906731731e-13')
  eta=A('9.906731731e-13')/y
  say('Q eta shell tau_s',Q,eta,4*(G/(4*P*f))**2/eta,A('6.58212e-25')*16*P/(A('1e-16')*Q))
for q in (1511520,90000):
 N,V,W,U,T,T1=np.loadtxt('history%d.dat'%q).T
 s=V**.75+W**.75+U**.75/106.75**.25
 assert s.min()>=0 and np.diff(s).min()>-2e-7 and np.all(np.diff(N)>=0)
 print('Qp V W U entropy minStep peakT ratio etaMirrorForEqualCounts emittedEntropyRatio',q,*['%.8g'%x for x in (V[-1],W[-1],U[-1],s[-1],np.diff(s).min(),max(T),(W[-1]/V[-1])**.25,8.6e-11*(V[-1]/W[-1])**.75,(W[-1]/V[-1])**.75)])
 for z0 in (0,.03,.1,.3):
  D=2.85792356*U[-1]/V[-1]+7.44720466*W[-1]/V[-1]+z0
  print('DeltaAdded Delta conditional_logL_vs_SM',z0,'%.10g %.10g'%(D,-.5*((D+3.044-2.89)**2-(3.044-2.89)**2)/.11**2))
