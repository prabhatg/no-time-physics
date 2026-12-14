"""Deterministic rational clock for compensated matter positivity."""
from boxes import Q,pi,Box,root
from math import isqrt,factorial
def sqrt(x):return Box(root(x.lo,2).lo,root(x.hi,2).hi)
def clip(x):
 s=10**16
 return Box(Q(x.lo*s//1,s),Q(-(-x.hi*s//1),s))
def stay(x):
 def c(t,n):
  assert 0<t<1
  return sum((-1)**j*t**(2*j+1)/(2**j*(2*j+1)*factorial(j)) for j in range(n+1))
 x=clip(x)
 return 2*Box(c(x.lo,15),c(x.hi,16))/sqrt(2*pi)
def moment(C,h,w):
 # C[k] in units 1/(12*n^4*(S*n)^(k+1))
 m,j,k,l=C
 return (m+12*w*h,j+h*(m+6*w*h),k+h*(2*j+h*(m+4*w*h)),l+h*(3*k+h*(3*j+h*(m+3*w*h))))
def integral(res):
 n=333*res;start=100*res;S=10**18
 def g(i):return isqrt(S*S*100000*n**4//(9*n**4+30000*i*n**3+69991*i**4))
 def inverse(i,l,h):
  numer=S*9*n**4*(n*S)**4
  return numer//h,numer//l+1
 L=H=(0,0,0,0)
 left=g(0);low=high=0
 for i in range(1,n+1):
  right=g(i)
  L=moment(L,right,(i-1)**4)
  H=moment(H,left+1,i**4)
  left=right
  if i>=start:
   # pi/x in S units
   a,b=inverse(i,L[-1],H[-1])
   if i==start:lo0,hi0=a,b
   else:
    w=i**6-(i-1)**6
    low+=w*a;high+=w*prev
   prev=b
 print('endpoint x',(S*pi/Box(a,b)).show(10))
 return clip(Box(low+start**6*lo0-n**6*b,high+start**6*hi0-n**6*a)/(9*S*n**6*pi))
for r in (25,300):
 t=integral(r)
 print(333*r,'variance for A=1',t.show(8))
 for A in (Box(1),Box('.5'),pi*Q('.08'),pi*Q('.16')):
  print('A, survival f=.30, f=.25',A.show(7),*[stay(Q(f)/(A*sqrt(t))).show(8) for f in ('.30','.25')])
