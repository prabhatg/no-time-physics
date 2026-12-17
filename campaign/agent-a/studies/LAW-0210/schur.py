from model import *
from sympy import symbols,Poly,Rational as R, fraction,cancel
from math import comb
M,g,table,C0,W,A0,A1=inputs()
L=electron**2*sum(moment(r) for r in table)/Z
H=A(10)**9
Y=1/current((H*electron)**2,table)-1
pr('L Y W UV',L,Y,W,W*alpha*pi/4)
assert Y<1 and W<175 and L<A('.00016') and pi*alpha*W/4<A('.999951')
# Bounds for exchange convolved with the comparison function
s,x=symbols('s x')
p=s*(s+2)
alpha=R(1000,137036)
k=alpha/2
a=k*R(201,200)
h=R(3,2)
z=p+a*a
phi=1/z**2+h/(p+1)
E=2*s+R(101,100)*k*k
def check(expr,l,r):
 # numerator on interval using s=(l+r*x)/(1+x) or s=l+x
 y=l+x if r is None else (l+r*x)/(1+x)
 n,d=fraction(cancel(expr.subs(s,y)))
 if d.subs(x,0)<0:n,d=-n,-d
 for v in [d,n]:
  b=Poly(v,x)
  print('interval',l,r,'degree',b.degree(),'negative coefficients',sum(c<0 for c in map(float,b.all_coeffs())))
  assert all(t>=0 for t in b.all_coeffs()) and b.eval(0)>0
# convolution upper, p²=s(s+2)
A=R(200,201); pi=R(3141593,1000000)
low=A*(1/z+R(16,100000))+h*alpha*(1+R(19,100))
# p≥s, so atan(p/b)/p ≤ π/(2s); split spectral masses at H=1e9
mid=A*(3/z+R(175,10**18))+h*alpha*(3*pi/(2*s)+R(175,10**9))
high=A*175/z+h*2*R(999951,1000000)/s
for j,w in [(low,R(1,20)),(mid,R(1))]:
 assert (E*phi-j).subs(s,w)<0
 print('failed envelope, h=3/2 at s',w)
for row,l,r in [(low,0,1),(mid,1,2000000),(high,2000000,None)]:
 for k in [8]:
  # replace h by k, keeping the 1/z^2 coefficient
  b=(1/z+R(16,100000)) if l==0 else (3/z+R(175,10**18)) if l==1 else 175/z
  for l0,r0 in ([(0,R(1,100)),(R(1,100),1)] if l==0 else [(l,r)]):
   check(E*(1/z**2+k/(p+1))-(A*b+(row-A*b)*k/h),l0,r0)
