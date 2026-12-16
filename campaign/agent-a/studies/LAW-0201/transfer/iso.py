"""Certified constants for the switching and moment estimates."""
from flint import arb as A,ctx
from math import factorial
ctx.prec=192
def ceiling(v):return int(v.ceil().unique_fmpz())
def floor(v):return int(v.floor().unique_fmpz())
C=min(A(line.split()[-1])/10**10 for line in open('moments.log') if line.startswith('sum'))
d=C*2**19
theta=1-3*(1-(-d).exp())/8
l=A(1)/20
assert theta<(-4*l).exp() and (4*l).exp()<2
assert A.pi()**2/16<1
print('d floor, theta ceiling and growth factor ceiling in ppm',floor(d*10**6),ceiling(theta*10**6),ceiling((4*l).exp()*10**6))
# Upper moments under the max-norm shell count and Taylor prefactor
alpha=A(1)/25
def bound(k):return 160*alpha.exp()*factorial(k+3)/alpha**(k+4)
B2,B4=bound(2),bound(4)
B2lo=A(2)/9**4
print('ceiling raw moment two and four',ceiling(B2),ceiling(B4))
for k in (10,16,24,32,36,40,44,48):
 a=A(1)/2**k
 assert l-4*a>=alpha
 R4=(4*a)**4*B4/24
 err=4*R4/(a*a*B2lo)
 der=R4/(a*a*B2lo)
 tuning=(A(2)*a*a*B2+R4)*81
 print('a=2^-k',k,'error 1e-12',ceiling(err*10**12),'derivative 1e-12',ceiling(der*10**12),'relative cost 1e-12',ceiling(tuning*10**12))
 if k==48:
  assert err<A(1)/10**5 and der<A(1)/2 and tuning<A(1)/10**12
  for m in [A('1.50'),A('1.99')]:
   for P in [1,2]:
    x=m*m+P*P
    assert 1<x-err<x+err<9
    assert (1+err/(P*P)).sqrt()<A('1.01') and (1-err/(P*P)).sqrt()>A('.99')
    print('pole 1e-8',int(float(m)*100),P,floor((x-err).sqrt()*10**8),ceiling((x+err).sqrt()*10**8))
