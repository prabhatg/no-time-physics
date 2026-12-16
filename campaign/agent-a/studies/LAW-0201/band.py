from z3 import *
from flint import arb as A,ctx
ctx.prec=150
def test(label,*terms,expected=unsat):
 s=SolverFor('QF_NRA')
 s.add(*terms)
 q=s.check()
 assert q==expected
 print(label,q)
q,x,c,z,b,a,e,g,m,t,j,v,p,w,r=Reals('q x c z b a e g m t j v p w r')
test('band floor',q>0,x>0,a>0,b>0,x*a*a<=16,b*q<=1,c*x*b==1,16*c<q*a*a)
test('positive spectral remainder',q>0,x>0,a>0,x*a*a<=16,c*x>=q,16*c<q*a*a)
test('growing inverse rival',q>0,x>0,a>0,x*a*a==16,b*q==1+x,c*x*b==1,16*c<q*a*a,expected=sat)
test('charge runs',q>0,z*(32+q)>=q,3*z<=32*w,32*w<3,(3-32*w)*q>1024*w)
test('charge coarse',q>0,z*(32+q)>=q,3*z<=32*w,16*w<=1,q>1024*w)
test('velocity',p>3,g>0,c>0,v>=0,2*p*g*v<=3*c,2*g*v>c)
test('mass extension',p>3,g>0,c>0,v>=0,t>0,q>0,2*p*g*v<=3*c,
  q*(1-v)==4*c*t,g>c,q>=8*c*t)
test('heavy rival',a>0,a<=1/4,c==a**3,v==a**3,32*x*c==1,t==x*(1-v),
  2*p*g*v==3*c,p>3,Or(2*p*g!=3,t<1,32*t*c!=1-c))
def ticks(y):
 return (int((y*10**10).lower().floor().unique_fmpz()),int((y*10**10).upper().ceil().unique_fmpz()))
value=int(open('positive/calibrate.log').readlines()[1].split()[1])
for name,q0 in [('target',A(1)/8),('vertex',(A(value)+A(0.5,0.5))/10**9)]:
 loss=1-(-q0/32).exp()
 for k in range(6,19):
  a=A(1)/2**k
  E=-(1-3*loss/8).log()/(4*a)
  assert (E>1 if k>=12 else E<1)
  print(name,k,*ticks(E))
# Pure spectral atom, one copy. The mass follows the prescribed pitch.
for k in [6,8,10,12,18]:
 a=A(1)/2**k
 c=a**3
 x=1/(32*c)
 t=x*(1-c)
 J=64*A.pi()**2
 M=2*A.pi()**2/c
 assert (M/x-J).contains(0) and t>1
 for z in [A(1)/16,A(1)/4,A(1),A(4)]:
  r=(z/(4+z)).sqrt()
  ratio=J*z/(4*x+z)/(2*(r.atanh()/r-1))
  assert ratio<1/100 if k>=8 else ratio<1
  print('atom',k,int((16*z).unique_fmpz()),*ticks(ratio))
# Exploratory consequence. Use only e² >= 1/8, no high-frequency contact.
from math import factorial
l=A(1)/3000
theta=1-3*(1-(-A(1)/256).exp())/8
assert theta<(-4*l).exp() and (4*l).exp()<2
alpha=l/2
def U(j):return 160*alpha.exp()*factorial(j+3)/alpha**(j+4)
for k in [64,72,80,88]:
 a=A(1)/2**k
 assert l-4*a>=alpha
 R=(4*a)**4*U(4)/24
 err=4*R*9**4/(2*a*a)
 tune=81*(2*a*a*U(2)+R)
 print('isotropic',k,'error and tuning upper in 1e-20',
       *(int((x*10**20).upper().ceil().unique_fmpz()) for x in [err,tune]))
 if k==88:
  assert err<A('1e-10') and tune<A('1e-18')
  for m in [A('1.50'),A('1.99')]:
   for P in [1,2]:
    x=m*m+P*P
    assert 1<x-err<x+err<9
    print('pole',int((m*100).unique_fmpz()),P,
          ticks((x-err).sqrt())[0],ticks((x+err).sqrt())[1])
