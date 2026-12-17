import z3 as z
from flint import arb as R,ctx
u,v,a,b,f,d,g,p,q,k,x,y,r,s=z.Reals('u v a b f d g p q k x y r s')
def test(name,expect,*conditions):
 w=z.SolverFor('QF_NRA');w.add(*conditions)
 got=w.check();print(name,got)
 assert got==expect
 if got==z.sat:print(w.model())
no=z.unsat;yes=z.sat
test('flux',no,p*(q-u)+v*(u-q)+(q-u)*(v-p)!=0)
test('kick',no,k>0,a>0,32*k*k*a<=0)
test('shift',no,(u+r)-(v+r)!=u-v)
test('one_record',yes,u>0,v>0,u!=v,u*u*a==v*v*b,a>0,b>0)
test('moments',no,a==5*b,a-b==2.5,8*a!=25)
test('pressure',no,k>=0,d>=0,k+d+v==1,4*v+2*d-2*k>4)
test('over_then_return',yes,p<0,x>0,k>0,k+p*x<0)
test('inertia',yes,p<0,x<0,k<0,k+p*x>0)
test('equal_area',yes,u==1,v>u,u*u==a*b,a+b>2*v,a>0,b>0)
test('heat',no,u>=0,u<=1.2,v>=0,v<=1,u**6*v>3)
test('ambiguity',yes,a>0,b>0,a!=b,u>0,v>0,a*u**3==b*v**3)
test('same_rate',no,a>0,u>0,v>0,a*u**3==a*v**3,u!=v)
test('slow_source',no,r>0,x>0,x<z.RealVal('2e-10'),k>=0,k<=6,r*x*k>=z.RealVal('1.2e-9')*r)
for prec in [128,192]:
 ctx.prec=prec
 def beta(x,y):return x.gamma()*y.gamma()/(x+y).gamma()
 mi=R('10.7819495619');v0=R('1180484.28888');m=R('5e-12');H=R(1500)**2/(R(3).sqrt()*R('2.435e18')*mi)
 gamma=mi**2/(64*R.pi()*v0**2)
 I=R(2)**R('1.25')/8*beta(R('.75'),R('1.5'))
 J=R(2)**R('2.75')/8*beta(R('2.25'),R('1.5'))
 loss=32*(3*H*I+gamma*J)
 kick=32*I*3*mi/(2*R.pi()*v0*R(8).sqrt())
 scale=kick*R('3.125').sqrt()/1280
 print(prec,'I J loss slope C area heat',*(x.str(14) for x in (I,J,loss,kick,scale,96*I,32*gamma*J)))
 assert R('3.88e-12')<loss<R('3.90e-12')
 assert R('1.405e-5')<kick<R('1.407e-5')
 for f in ('.01','.1','.25','1'):
  t=(R(f)/scale).root(3)
  print('rms',f,t.str(12),'mt',(m*t/mi).str(12))
 assert 2*gamma*3*400<R('1e-9')
 assert 400*H<R('2e-11')
 assert 400*m/mi<R('2e-10')
 # Closed-box stress of initial-state uncertainty for the linear model
 print('squeezed',*( (R('.25')/(scale*a)).root(3).str(10) for a in (R('.5'),R(2)) ))
 for line in open('held.log').readlines()[:8]:
  vals=line.split()
  y,t=map(lambda x:R(x,'0.000001'),vals[9:11])
  assert abs(y-t)/y<R('.008')
# Trace enclosure from the LAW-0253 monodromy rechecked against numerical evolution in period.py.
for prec in [128,192]:
 ctx.prec=prec
 tr=R('2.956877301225','1e-12')
 mu=(tr+(tr*tr-4).sqrt())/2
 period=R('7.863290280011414','1e-14')
 time=-R('4e-7').log()*period/mu.log()
 print('eigenvalue, gain, extrapolated z, cycles',mu.str(11),(mu**24).str(12),time.str(12),(time*R('5e-12')/R('10.7819495619')/(2*R.pi())).str(10))
 assert mu>R('2.56') and mu<R('2.58')
 assert 120<time<125
