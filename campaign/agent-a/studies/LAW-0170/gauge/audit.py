from flint import arb as A,ctx
from z3 import Reals,SolverFor,unsat
ctx.prec=180
def show(label,*args):print(label,*[x.str(8) for x in args])
D=A('3.711911458e-9')
c=A(299792458); h=A('6.582119569e-16');pi=A.pi()
mp=A('938272088');me=A('510998.95');u=A('931494100')
rho=mp/me
M=mp+me
alpha=A('.00729735256')
ne=Z=54;mn=131*u
def filt(E):return 1/(1+(E*1000)**2)**2
show('white S_E two-sided (V/m)^2 s',D*(mp/(c*c))**2)
show('1 eV/(.001 eV) ratio, response spectral ratios BASE and 10eV',A(1000),filt(2*pi*h*17845000),filt(A(10)))
show('electron isolated variance rate SI',D*rho**2)
for R in (-1,0,1):
 cm=2*D*(mp/M)**2*(1-R)
 rel=D*(1+rho**2+2*R*rho)
 heat=A(3)/2*D*mp*(1+rho)/c**2
 fr=cm*M/(D*mp*(1+rho))
 show('H pair R='+str(R)+' CM SI, relative SI, cm frac, internal eV/s',cm,rel,fr,heat*(1-fr))
hx=A(3)/2*D*(mp**2)*(Z**2/mn+ne/me)/c**2
show('white Xe impulse eV/s, W/kg',hx,hx*c**2/(mn+ne*me))
for E in (A('1'),A(10),A(100)):
 x=E/10
 show('oscillator E eV, electric accel power gain, filter times gain',E,
      (gain:=x**4/((1-x**2)**2+A('.0001')*x**2)),gain*filt(E))
# S1 orbital input: energies eV, radii in thousandths of an angstrom.
N=[2,2,6,2,6,10,2,6,10,2,6]
R=[15,64,55,170,165,149,395,412,461,1024,1231]
assert sum(N)==Z
a=[A(r)/(10**13*h*c) for r in R]
def f(b,E,integral=False):
 if not integral:return (b*E).sinc()
 if b==0:return E.log()
 return (b*E).ci()-(b*E).sinc()
def g(a,b,E,integral):
 if not integral:return f(a,E)*f(b,E)
 def H(q):
  if q==0:return -1/(2*E**2)
  return -(q*E).cos()/(2*E**2)+q*(q*E).sin()/(2*E)-q*q*(q*E).ci()/2
 return (H(A(0) if a is b else abs(a-b))-H(a+b))/(2*a*b)
def shape(E,model,shell=False,integral=False):
 base=f(A(0),E,integral)
 sing=sum(n*f(r,E,integral) for n,r in zip(N,a))
 pair=A(0)
 for i,(n,x) in enumerate(zip(N,a)):
  for j,(m,y) in enumerate(zip(N,a)):
   if shell:t=g(x,y,E,integral)
   else:
    d=x*A(model) if i==j else abs(x-y)*A('1.04')
    t=f(d,E,integral)
   pair+=n*(m-int(i==j))*t
 ee=ne*base+pair
 def coherent(A0,B0):return A0*A0*base+2*A0*B0*sing+B0*B0*ee
 return coherent(Z,-1),coherent(Z**2*mp/mn,rho)
Nt=A('6.02214076e23')*10**6/A('131.293')
scale=Nt*31557600*2*alpha*D/(pi*c**2)
show('photons per t y per log per unit shape',scale)
ub=scale*(Z**2*mp/mn+rho*Z)**2*A('1.5').log()*filt(A(20000))
show('absolute filtered bound per t y',ub)
assert ub<A('1e-12')
for case in ('1.25','1','1.5','shell'):
 def calc(E,integ=False):return shape(A(E),case,case=='shell',integ)
 for E in (0,1000,10000,20000,30000,100000):
  m,b=calc(E)
  if E==0:assert m.contains(0)
  else:assert m>0
  if case in ('1.25','shell'):show(case+' '+str(E)+' eV mass, gauge shape',m,b)
 lm,lg=calc(20000,True)
 hm,hg=calc(30000,True)
 X=scale*(hg-lg)
 assert X>0
 show(case+' band mass count, gauge count, max transfer',scale*(hm-lm),X,A('571.3')/X)
 # independent quadrature midpoint check
 if case in ('1.25','shell'):
  dx=A(10000)/512
  approx=sum(calc(20000+(i+A('.5'))*dx)[1]*dx/(20000+(i+A('.5'))*dx) for i in range(512))
  rel=abs(approx/(hg-lg)-1)
  show('midpoint fractional error',rel)
  assert rel<A('1e-5')
p,q,w,r,x,y,z=Reals('p q w r x y z')
def verify(name,*bad):
 s=SolverFor('QF_NRA')
 s.add(*bad); status=s.check()
 print(name,status)
 assert status==unsat
verify('covariance',r>=-1,r<=1,x*x+y*y+2*r*x*y<0)
verify('pair positive',p>0,q>0,r>=-1,r<=1,p*p+q*q+2*r*p*q<0)
verify('partition',2*(1-r)*p*q+p*p+q*q+2*r*p*q!=(p+q)**2)
verify('neutral drop',p+q==0,p*p+q*q+2*p*q!=0)
verify('radiates coherent charges',p>0,q>0,p*p+q*q+2*p*q<=0)
verify('neutral atom',z>0,p>0,y<0,z*p+y==0,z*z*p*p+y*y+2*z*p*y!=0)
verify('restoring',x>0,x<=1/2,y>0,9*x**4>(1-x*x)**2+y*y*x*x)
verify('filter',x>=1,y>=x,(1+y*y)**2<(1+x*x)**2)
