from model import *
import core
M,g,R,C0,W,A0,A1=inputs()
def X(Q):
 if Q<GeV**2*10**5:return 1/charge(5,M,g,Q,True)
 return current(Q,R)
def form(Q):return 1-C0*Q*X(Q)
for p in [electron,GeV,200*GeV,MP,A('.5'),A(1),A(2)]:
 Q=p*p
 x=X(Q);F=form(Q);D=F/x
 assert 0<F<1 and 1<D<W and (F**2/x+Q*C0*F).overlaps(D)
 pr('p X loss F QD_A QD_P QD_half QD_Uhalf',p,x,1-F,F,1/x,D,D+Q*C0/4,1+(D-1)/4)
 pr('inverse kinetic difference',C0*Q*x*x/F)
pr('rms / lP',MP*(6*C0).sqrt())
half=solve(lambda v:A('.5')-form(v),A('.001'),A(100),48)
pr('half Q and momentum over MP',half,half.sqrt()/MP)
# analytically continue below all charged thresholds
t=3*electron**2
# integral from positivity alone: 1<=X(-t)<=4
pr('subthreshold F-1',C0*t*A(1).union(4))
# metric profile comparison
a=core.F(1,8);f=1+a*(1-core.x**2)/2
p=core.poly(core.x**2*f*(1-core.x**2)**2)
c=core.moment(p,1)/core.moment(p)
rho1=core.poly(4*core.x**2*f*(1-core.x**2)**2*(core.x**2-c))
assert core.moment(rho1)==0
i=core.radial(a,1)[1]
assert i==core.radial(a,-1)[1]
v=sum(core.F((-1)**j*2**(2*j),core.factorial(2*j))*core.moment(rho1,j-1)*(-core.F(2*j*j,2*j+1)-3*j) for j in range(1,20))/(a*a*i)
eps=sum(map(abs,rho1))*2*core.F(2**40,core.factorial(38))/(a*a*i)
assert eps<core.F(1,10**20)
V=A(v.numerator)/v.denominator+A('0 +/- 1e-20')
Q=(electron*alpha*16)**2
D=C0*Q*X(Q)
assert abs(V*(1-D))>A('.01')
pr('stress product, profile deficit, change',V,D,-V*D)
# EFT matching
for name,m in [('Ps',electron/2),('H',electron/(1+1/A('1836.152673426')))]:
 U=-8*C0*m**2*alpha**2
 E=U*m*alpha**2/2*me/electron
 pr(name+' relative, eV, 1S-2S Hz',U,E,-7*E/(16*pi*hbar))
 gR=q*C0
 k=m*alpha
 for K in [10*k,100*k,electron]:
  inv=1/gR+m*K/pi**2
  T0=-1/(inv-m*K/pi**2)
  Tk=-1/(inv-m*(K-k*(K/k).atan())/pi**2)
  Tinf=-1/(1/gR+m*k/(2*pi))
  err=m*k*(pi/2-(K/k).atan())/pi**2*(-Tk)
  assert T0.overlaps(-gR) and err>0 and (Tk/Tinf-1).overlaps(err)
  pr('K/m_e, fractional running, finite-energy relative error',K/electron,-m*K/pi**2/inv,err)
 # delta shell flow at the Coulomb energy. Match g(R0)=gR then move outward.
 R0=1/m
 def ant(r):
  return 2*k*(2*k*r).ei()-(2*k*r).exp()/r
 for n in (2,10):
  r=n*R0
  I=ant(r)-ant(R0)
  den=(2*k*R0).exp()/gR-m*I/(2*pi)
  gr=(2*k*r).exp()/den
  assert ((2*k*r).exp()/gr+m*I/(2*pi)).overlaps((2*k*R0).exp()/gR)
  pr('shell ratio, g/gR, Born correction',A(n),gr/gR,m*I/(2*pi*den))
