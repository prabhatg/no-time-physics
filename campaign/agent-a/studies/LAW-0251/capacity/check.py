from flint import arb as A,ctx
from z3 import Reals,Solver,Q,sat,unsat
def test(n,*eqs,yes=False):
 s=Solver();s.set(timeout=10000)
 s.add(*eqs)
 q=s.check(); assert q==(sat if yes else unsat)
 print(n,q)
 if yes:print(s.model())
a,b,m,r,h,d,z,L=Reals('a b m r h d z L')
test('eta plus flow',-(1-2*(a-m))+2*m!=2*a-1)
test('vacuum polarization',m==0,a==Q(3,4),-(1-2*a)!=0,yes=True)
test('large gauge copy',a==Q(3,2),m==1,a-m==Q(1,2),2*m>0,yes=True)
test('diagonal bound',r>=0,h>=0,4*h<=5,1+(r+h)/3+(r*r+h*h)/4>2+r/3+r*r/4)
test('axial count',a<=2,b<=1,d<=1,a+2*b+d>5)
test('first hit',z>0,z**4<=Q(157,10**9)*40*z**3,z>Q(628,10**8))
test('two sector overlap',a+b==0,m==0,a-b==2,yes=True)
test('finite size floor',d>0,z**4<=d*5*L**3,L==1,z**4>5*d)

for prec in [128,192]:
 ctx.prec=prec
 p=A.pi()
 half=A(1)/2
 t=half**2
 assert (6*t).sqrt()<A('1.25')
 g=(4*p)**(-A(3)/2)
 # normalized radial moments of 3D Gaussians, interpolated with Cauchy
 assert A(6).sqrt()<3 and A(6*60).sqrt()<19 and A(60*840).sqrt()<225
 f=(4*3+A(4)/3*6/2+A(10)/9*19/4+A(60)/6/8+A(225)/16/16)
 assert f<24
 diagonal=g*3*24*4/3
 for i in (1,2,3):
  assert A(2).sqrt()**3*(4*i/A(1).exp())**(A(i)/2)<30
 q=A(-100).exp()
 theta=(1+2*q/(1-q))**3
 assert theta-1<1
 images=(30+3*3*30*2*t)*g*t**(-2)*q
 assert images<A('1e-6')
 heat=2*t.exp()*g*t**(-A(3)/2)*theta
 count=t.exp()*heat
 eta=2*t.sqrt()/p.sqrt()*(diagonal+images)+heat
 assert eta<2 and count<1
 print(prec,'diagonal, images, eta, count',diagonal,images,eta,count)
 # dimensionless factors use G=1500 GeV, 5200 scalar mass units
 G=A(1500); M=A('2.435e18'); m=A('5e-12')
 d=2*p*p*G/(A('.3')**2*M*A('.0025'))
 W=A(2).sqrt()+5*d
 D=d*(2*W+3*G**2*5200/(m*M))
 assert D<A('1.57e-7')
 target=p*p*A('106.75')*170**4/(30*G**4)
 print('L=G work ceiling, L<=2 z G ceiling, target, ratio',5*D,(40*D)**4,target,target/(5*D))
 assert target/(5*D)>7300
 # fixed flux eB Lx Ly=2pi, example a=3/4 and Lx=Ly=200 Lz
 print('thin-box half axial charge / magnetic rho^(3/4), e=1',half*200/(2*p*p)**(A(3)/4))
