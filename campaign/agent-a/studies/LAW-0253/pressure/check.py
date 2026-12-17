from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
def test(label,*conds,want=unsat):
 s=Solver();s.add(*conds);assert s.check()==want;print(label,want)
h,v,x,y,b,d,r=Reals('h v x y b d r')
test('hubble cap',h>=.19,y>=-.081,y<=.081,v>=-.08,b<=.0115,(1+y)*h*h+h*v==b+y*y/4)
test('linear comparison',h>=0,y>=-.081,d>=0,v>=-r,r>=0,x>=0,y*y<=(r+x)**2,(1+y)*h*h+h*v==d*d+y*y/4,h>1.05*d+1.4*r+1.4*x)
test('trace',b>0,y<=.30*b,4*b-y<3.7*b)
test('kinematic',0<=h,h<=.19,r>=0,r<=.08,x>=0,x<=.0001,3*h+1.5*r+2.25*x>1.1*.67)
test('negative trace',b==1,y<0,y>=-.002*b,want=sat)
test('static displacement alias',y==x,y>0,v==0,(y-x)**2+v**2==0,want=sat)
def show(*a):print(*[x.str(10) if isinstance(x,A) else x for x in a])
for ctx.prec in (128,192):
 print('precision',ctx.prec)
 C=3*(A('2.435e18')*A('5e-12'))**2
 top=A(1500)**4
 u=(top/C).sqrt();Y0=4*u*u
 assert u<A('.107')
 z=A('.67');zz=A('1.33');eps=A('.0001')
 assert (2+3*A('.19')+A('.75')*A('.08')+A('1.5')*eps)/(2*z.sqrt())<A('1.62')
 # u, x all dimensionless. Normalize entropy at the exact initial EOS knot.
 B5=A(float(2.210380152327304e-09))
 T5=A('.005')
 for dt in (A('.1'),A('.75')):
  lo=Y0*(2*dt.cos()-1)-eps;hi=Y0*(1+dt)+eps
  assert hi+eps<A('.08')
  for var,j in [(eps,A(3)),(A(0),A(0))]:
   I=(zz.sqrt()*hi+A('1.62')*var)/(z.sqrt()*A('.95'))
   drift=(3*(A('1.05')*u*2/A('3.7')+A('1.4')*I+A('1.4')*var/A('1.5'))+A('1.5')*I+A('2.25')*var/A('1.5'))/(2*z)
   amp=z.sqrt()*lo*(-drift).exp()-A('1.62')*var
   assert amp>0
   red=(B5/top)**A('.75')*(-A('.75')*j/A('3.7')).exp()
   cold=amp**2*red*C/(4*B5)
   target=cold*(3*T5)/(4*A('.4374643e-9'))
   show('duration var I drift amplitude cold/plasma yield/target',dt,var,I,drift,amp,cold,target)
   assert target>10**8
 # inverse engineered endpoint, dominant energy verified by comparison for h
 # h' = Y/2-2h². monotone h. interval chain by raw integration
 n=4000;T=A(5);dt=T/n
 hb=u;hlo=u
 # lower bound for h using comparison with exact solution for constant Y in each interval
 for i in range(n):
  a=A(i)/n;c=A(i+1)/n;s=(a+c)/2+A(0,(c-a)/2)
  Y=Y0*(1-s)**2*(1+2*s)
  Ylo=Y0*(1-c)**2*(1+2*c)
  v=-6*s*(1-s)*Y0/T;acc=6*(2*s-1)*Y0/T**2
  p=Ylo.sqrt()/2 if i+1<n else A(0)
  t=(2*p*dt).tanh()/p if i+1<n else 2*dt
  hlo=(hlo+p*p*t)/(1+hlo*t)
  # h lies between new hlo and u
  bmin=(1+Y)*hlo*hlo+u*v-Y**2/4
  fhi=Y+acc+3*hlo*v;flo=Y+acc+3*u*v
  assert bmin>0 and bmin*4>fhi and flo>0 and fhi<Y0,(i,bmin,fhi,flo)
 show('slow control minimum h bound',hlo)
