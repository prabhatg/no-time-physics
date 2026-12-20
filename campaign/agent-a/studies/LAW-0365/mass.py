"""Exploratory comparison. Exact rational polynomial factors, floating exp and ratios."""
from math import exp, factorial
from fractions import Fraction as Q
def state(l,m):
    p=[Q(l**i,factorial(i)) for i in range(m+1)]
    L=exp(-l)
    C=float(sum(p[:-1]))*L
    d=float(p[-2])*L
    f=m-float(sum((m-i)*k for i,k in enumerate(p)))*L
    assert abs(f-(l*C+m*(1-C-float(p[-1])*L)))<1e-11
    R=l*C/f
    b=-l*d/C
    return f,R,b,R*(1-R+b)
print('lambda m f R s w (1+3w) cs2')
for l,m in [(1,1),(4,4),(8,4),(12,4),(16,4),(64,32)]:
    f,R,b,dR=state(l,m)
    for s in [1.,-4/3,0.]:
        w=s*(R-1)
        c=w+s*s*dR/(1+w)
        if s==1:assert abs(c-b)<1e-4 and c<0
        if s<0 and l>=16:assert w>1 and c>1
        if s==0:assert w==c==0
        print(l,m,*('%.9g'%x for x in (f,R,s,w,1+3*w,c)))
print('half and double n with fixed m. epsilon ratios to initial')
for s in [1,-4/3,0]:
    def avg(l):
        return (4-exp(-l)*sum((4-i)*l**i/factorial(i) for i in range(4)))/l
    print('s %.9g'%s, *('%.9g'%(q*avg(8*q**s)/avg(8)) for q in [.5,2]))
print('wall trace check for R=2 and P= -3, 0, 4 with 4pi suppressed')
for P in [-3,0,4]:
    r=Q(2)
    p_s=-P*r/2
    assert P*r**3+2*p_s*r**2==0
    print(P,p_s,3*abs(p_s)/r)
