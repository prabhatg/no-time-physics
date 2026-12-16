from z3 import *
from fractions import Fraction as F
from math import factorial,comb
t,u,v,x,y,l,p,m,r,a,b,w,d,j=Reals('t u v x y l p m r a b w d j')
def no(name,*cs):
 s=SolverFor('QF_NRA');s.add(*cs);assert s.check()==unsat
 print(name,'unsat')
n=RealVal('3.9601')
no('clipped reciprocal',4*t>=1,5*t<=4,11*t*x==4-5*t,
   Or(x<0,x>1,x*(n-1)>n-4*t))
no('interior triangle',v>=0,v<=1,1-4*v*(1-v)/5-n*v*v/4<=0)
no('open channel',a>=0,b>=0,5*a*a<=4,5*b*b<=4,(a+b)**2>=n)
no('phase product',4*t>=1,5*t<=4,4*u>=1,5*u<=4,
   l==n*n-2*n*(t+u)+(t-u)**2,
   Or(l<=0,l*l<n*n*(n-4*t)*(n-4*u)))
no('exponent',a>=0,b>=0,b<=1,a*a>=b,a**3<b*b)
no('integrated floor',1600*d>=6435,16*w<=17,11*j>=4*d-5*w,j*440<431)
print('exact moment lower and independent interval')
# n-th powers of (v(1-v)/4 + m²xy), k factors of m²xy
# discard terms n-k>5, exact finite lower by flooring each at 1e-20
def lower():
 s=0;fac=[factorial(i) for i in range(1100)]
 for n in range(501):
  for h in range(min(n,5)+1):
   k=n-h
   s+= (10**20*comb(n,h)*39601**k*fac[n+k+1]*fac[h]*fac[k]**2)//(10000**k*4**h*fac[2*n+2]*fac[2*k+1])
 return F(s,10**20)
C=lower()
print('C lower',C)
def ratio(t):
 return t/(F(64)*F(22,7)*F(199,100)**3*F(1,100))
# coarser pi rational would spend much of our margin
pc=F(3141593,10**6)
qlo=F(499698,10**6)
phase=F(39601,10000)*F(29601,10000)
root=F(34237,10000)
assert root**2<phase
J=F(431,440)
coef=ratio((qlo*C/(2*pc*pc))**2*phase*root)*J*J
from line import A,pi,e2
assert pi<A(3141593)/10**6 and e2>A(499698)/10**6
print('coefficient exact',coef)
for line in open('pair/resolution.log'):
 tag,k,ln,up,*_=map(int,line.split())
 if tag==199:
  f=coef*10**9/up
  print('n floor per 1e10',k,f*10**10//1)
  assert f>F(1,100)
# An added light component of tiny weight plus a heavy closed mode
t=F(1,100);u=F(4);W=F(17,16)
z=(F(65,16)-W/u)/(1/t-1/u)
assert 0<z<W and z/t+(W-z)/u==F(65,16)
print('rival light weight',z)
# Upper bound the rival using the uniform positive denominator ≥ 1-m²/4
# (triangle has area 1/2), and phase^{3/2} ≤ m^6.
mass=F(199,100)
Cup=1/(2*(1-mass**2/4))
assert pi>3 and e2<F(1,2).numerator/A(2)
rr=(z*Cup/(4*3**2))**2*mass**3/(64*3*F(204,1000)*F(1,100))
print('rival crude upper',rr)
# Tighter: light C ≤ C(.5,.5) < 1.174 by independently replayed pair/cuts.log
row=next(line for line in open('pair/cuts.log') if line.startswith('partial 2 199 0 '))
assert int(row.split()[5])<1174000000
rr=(z*F(1174,1000)/(4*3**2))**2*mass**3/(64*3*F(204,1000)*F(1,100))
assert rr<F(1,100)
print('rival upper per 1e10',rr*10**10//1+1)
