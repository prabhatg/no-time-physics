from math import factorial
from fractions import Fraction as F
from flint import arb as A,ctx
ctx.prec=1024
# integral of past-volume fraction^j and bottom invariant fraction^p
def beta(p,j):return F(factorial(p)*factorial(2*j),factorial(p+2*j+1))
def moment(p,j):
 return 12*(beta(p+2,j)*beta(p,j)-beta(p+1,j)**2)
assert moment(0,0)==1
def mean(p,L):
 t=2*A.pi()/3/L**4
 # exponential Taylor through N including signed layer polynomial
 y=A(0)
 for i in range(4):
  c=[1,-9,16,-8][i]
  v=A(0)
  N=180+int(4*float(t))
  for j in range(N,-1,-1):
   v=A(str(moment(p,j+i)))-t*v/(j+1)
  v+=A(0,t**(N+1)/factorial(N+1))
  y+=c*t**i/factorial(i)*v
 return 4/A(6).sqrt()/L**2*(1-t*y)/(p*(p+1))
if __name__=='__main__':
 for j in [2,3,4,5,6,7,8,10,12,16]:
  L=A(j)/8
  print('L',j,'/8, floor ratio to target x1e9',*[int((mean(p,L)*10**9).floor().unique_fmpz()) for p in (3,4)],'min n',int((2*A.pi()/3/L**4).ceil().unique_fmpz()))
