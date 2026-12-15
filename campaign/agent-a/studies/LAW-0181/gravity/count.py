"""Conditional proper-time and flat determinant comparison at one lattice cutoff."""
from math import pi, log, asinh, sinh, exp
from scipy.special import exp1
from z3 import Solver,Reals,Ints,unsat,sat
import pathlib
from mobile import beta_mobile
mass=.1
beta_face=1/(2*sinh(4*asinh(mass/2))**2)
gap=log(1+mass)
x=gap**2/(4*pi)
W=2*(exp(-x)-x*exp1(x))
alpha1=4*pi*(beta_face+beta_mobile)
print('beta face %.10f mobile %.10f inverse_alpha %.9f alpha %.9f'%(beta_face,beta_mobile,alpha1,1/alpha1))
assert beta_mobile>0 and 4*pi*beta_face>155
print('log-only inverse alpha Wilson %.9f'%(2*log(1/gap)/(3*pi)))
print('m=.1 W per Dirac %.10f'%W)
def record(label,w):
    print(label,'W %.9f M2 %.9f 1/(8pi M2) %.9f'%(w,w/(24*pi),3/w))
record('carrier only',W)
record('carrier+Maxwell',W-4)
for line in (pathlib.Path(__file__).parent.parent/'vacuum'/'audit.log').read_text().splitlines():
    f=line.split()
    if f[0]=='L':L=int(f[1])
    if L==128 and f[0] in ('site','electric') and f[1]=='1':
        record(f[0],W+float(f[f.index('Wvec')+1]))
for photon in [False,True]:
    counts=[i for i in range(1,100) if abs((i*W-4*photon)/(24*pi)-1)<=.01]
    print('shared vector',photon,'n, M², inverse alpha',[(i,round((i*W-4*photon)/(24*pi),8),round(i*alpha1,5)) for i in counts])
print('B log 51.5 Q² %.9f n %.9f charge-one inverse alpha at n=38 %.9f'%(137*3*pi/103,12*pi,38*103/(3*pi)))
print('face rescaling perturbation for unit M2 %.10f'%(((W-4)/(24*pi)-1)/48))
print('m² perturbation response per |xi| %.9f %.9f'%(
       12*4/(mass*(4+mass**2)**.5)*__import__('math').tanh(4*asinh(mass/2)),
       12*4/(mass*(4+mass**2)**.5)/__import__('math').tanh(4*asinh(mass/2))))
def check(tag,conds,expected=unsat):
    s=Solver()
    s.add(*conds)
    result=s.check()
    assert result==expected
    print(tag,result)
n,=Ints('n')
a,b,c,p,q,r=Reals('a b c p q r')
check('paired imports',[n>=1,a>=155,b>=0,n*(a+b)<=138.37])
check('B unit Dirac shared photon',[n>=1,10.92*n<=138.37,2*n-4>=74.64])
check('B unit Dirac bare count',[n>=1,10.92*n<=138.37,2*n>=74.64])
check('independent charges',[n==38,a==12.5,10.93*a>=135.63,10.93*a<=138.37,2*n>=74.65,2*n<=76.15],sat)
check('same flat different curved',[p==0,q==1,r!=0,p*r==q*r])
check('minimum sign',[a<2,a-4>=0])
check('common offset',[a-b!=(a+c)-(b+c)])
check('slope pressure rival',[a!=b,p!=q,(a-b)==(a+p)-(b+q)])
