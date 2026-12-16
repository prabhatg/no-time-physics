from evaluate import *
from math import isqrt
n=28
def f(L):return n*J(L,0,'0')/(64*A.pi()**2)
l=8192;r=65536
assert f(l)<1<f(r)
while r-l>1:
 m=(l+r)//2
 if f(m)<1:l=m
 else:r=m
assert f(l)<1<f(r)
print('bracket',l,r,tick(f(l)),tick(f(r)))
L=l
b=J(L,0,'0')
m=J(L,0,'total');s=J(L,0,'stress')
e=8*A.pi()**2/(n*b);G=3*A.pi()/(n*s);D=2*A.pi()**2/(n*m)
assert (3/G+8*A.pi()/e-2*A.pi()/D).contains(0)
assert gate(e*8)
print('e2,G,D,trace',*(tick(x) for x in [e,G*10**9,D*10**9,J(L,0,'trace')/(2*s)]))
for q in ['0.0625','0.25','1','4']:
 x=A(q);h=J(L,0,q)
 c=(x/(4+x)).sqrt()
 ratio=(b-h)/(2*(c.atanh()/c-1))
 assert gate(ratio)
 print(q,tick(4*A.pi()**2/(n*x*h)),tick(ratio))
for q in ['-2.25','-3.9601']:
 print('relative cost',q,tick(J(L,0,q)/b))
