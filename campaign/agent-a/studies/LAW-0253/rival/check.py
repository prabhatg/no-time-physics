from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
x,y,z,u,v,h,t,p,w=Reals('x y z u v h t p w')
def test(name, *args,yes=False):
 s=Solver();s.add(*args);s.set(timeout=5000)
 a=s.check();assert a==(sat if yes else unsat)
 print(name,a)
test('tail envelope',h>=0,h<=.00042,x>=.9978,x<=1.0022,y>0,(1-1.5*h)*x<=y,y*(1-1.5*h)<=x,(y-1)**2>.01**2)
test('same force hidden direction',x*x+y*y==1,u*u+v*v==1,x*u+y*v==0,x>0,y>0,yes=True)
test('single pole active',x*x==1,u*u==1,x*u==0)
test('mixed amplification',x*x+y*y==1,u*u+v*v==1,(x*u+y*v)**2>1)
test('two source vacuum',x+y==0,x>0,y!=0,yes=True)
test('universal cancellation',x+y==0,(x+y)*(4*h+16*t*t)!=0)
test('positive tadpole suppresses force',x>=1,y>=0,(1+x)*y==1,4*y*y>1)
test('shift minimum',x>=0,(1+x)*y==x*z,y*y+x*(z-y)**2>x*z*z)
test('clock scaling',x>0,y>0,x!=y,x*u==1,y*v==1,u!=v,yes=True)
def show(*a):print(*[x.str(10) if isinstance(x,A) else x for x in a])
for ctx.prec in (128,192):
 pi=A.pi();M=A('2.435e18');m=A('5e-12');G=A(1500);beta=1/A(6).sqrt()
 d=A('608793474349');p=A('3.38843984428e-6');eps=(m*d)**2/(2*G**4)
 u=G**2/(A(3).sqrt()*M*m)
 show('bits',ctx.prec,'eps massMix angle kinetic',eps,m*m*d*p,m*m*d/(2*G**4*p), (eps/(1+eps)/d/p)**2)
 for N in [A(10),A('26.076')]:
  end=(1+3*u/2)/(1-3*u/2)*(-3*N).exp()
  show('N max_end_if_initial_energy=A required',N,end,eps)
  assert end<eps
 v=A('1180484.28888')
 for L in [G,v]:
  show('repair tadpole sensitivity',L,L**2*12/(32*pi**2*v**2))
 for B in [100,10**5,10**7,10**9]:
  b=A(B); scale=M/b.sqrt()
  V=(M*m)**2/(4*b+16*beta**2)
  show('B derivative scale, J limit, J 1pc, residualDE',B,scale,V,V/100,A('3e-47')/V)
  for L in [A(173),G]:
   J=L**4/(64*pi*pi);x=4*b*J/(M*m)**2
   fl=x*(-2*beta**2/b).exp()
   show('threshold, fixed shift, alpha lower and upper',L,J/V,2*beta**2/(1+x)**2,2*beta**2/(1+fl)**2)
   assert (x-fl)/x<A('.004')
 hbarc=A('1.973269804e-16')
 rho=A('.4')*(hbarc*100)**3
 amp=(2*rho).sqrt()/(m*M)
 w=2*pi*hbarc/A('1.55e-6')
 phase=2*w/m*beta*amp
 N=A('31557600')/(w*A('1.602176634e-10'))
 show('amp, alpha q, wavelength_um, peak_arm_um, phase, N, shot rms, gap',amp,beta*amp,
      2*pi*hbarc/m*10**6,pi*hbarc/(2*m)*10**6,phase,N,1/N.sqrt(),1/(N.sqrt()*phase))
 assert 1/(N.sqrt()*phase)>10**12
 for row in open('rival.log'):
  if row.startswith('end '):
   vals=row.split()[-8:]
   h=A(vals[0]);Q=A(vals[5])
   assert h<A('.00042') and Q>A('.9978') and Q<A('1.0022')
