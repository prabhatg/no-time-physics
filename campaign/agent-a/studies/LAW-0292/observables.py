"""Analytic leading terms only. Physical inputs are examples."""
from fractions import Fraction as Q
from flint import arb as A,ctx
ctx.prec=160
def show(*v):
    print(*(x.str(11) if isinstance(x,A) else x for x in v))
g=Q(4,27)
t=Q(2,9)
z=0
for q in (1,-1):
    gap=Q(169,81)-(1+q*t)**2
    z+=-g*2*(1+q*t)*q*t/gap**2
bz=-z*Q(20,33)
R=Q(10063,7128)
bx=R-1+bz
assert 1+bx-bz==R
print('B_xi/B, B_zeta/B, Hilbert coefficient of B',bx,bz,bz-1)
C=Q(1873,2673)
M=Q(22,9)
h=(2*C-M)/M**2
print('H coefficient',h)
a=A(1)/137
mu=A(20)/33
b=mu*a*a/2
gap=3*b/4
dphi=512*A.pi()/3465/600
show('binding gap radius',b,gap,1/(mu*a))
show('proper example, free, internal',dphi,10*dphi/9,10063*dphi/7128)
show('H correction, abs eta, floor leading',b*h.numerator/h.denominator,
     182239*gap/574992*11/10,800*gap/2673*9/44)
gw=mu**3*a**5*(A(6272)/3481).union(A(3042)/1681)
pw=256*mu*a**5/6561
show('width S, P, combined/gap range',gw,pw,(gw+pw)/gap)
for speed in ('0.01','0.03','0.05'):
    diff=A(80)/2673*A(speed)**2
    show('speed, leading fraction, width ratio range',speed,diff,diff*gap/(gw+pw))
d=A(1)/4
L=1+d
show('pair and triple',2+1/d,(((2*L**2-d**2)/d)**2-L**2).sqrt())
show('asymmetric K factor, small share, illustrative cutoff eV',
    A(12).sqrt().sqrt(),(1-1/A(3).sqrt())/2,A('1.42e15')**2/(A(12).sqrt()*511000))
for T,g,gs in [('1e7','10.75','10.75'),('.26','3.36','3.91'),('2.35e-4','3.36','3.91')]:
    T,g,gs=map(A,(T,g,gs))
    ratio=30*(T/A('1e7'))**2*gs**2/(A('10.75')*g)
    rho=A.pi()**2*g*T**4/30
    k=(2*ratio*rho).sqrt()
    show('T, ratio, K|Ydot| eV², m crossing eV',T,ratio,k,(k*a.sqrt()).sqrt())
    if T.contains(A('.26')):show('CMB illustrative 1% budget', (2*rho/100).sqrt())
