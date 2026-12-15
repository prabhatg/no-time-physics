"""Sturm isolation followed by rational interval evaluation, J=1."""
from sympy import symbols,Poly,Rational,diff,cancel,fraction,Matrix
from math import sqrt
x,y,u=symbols("x y u")
A=Matrix([[u,-1,0,-1],[-1,0,-1,0],[0,-1,0,-1],[-1,0,-1,0]])
assert (A.charpoly(x).as_expr()-x*(x**3-u*x**2-4*x+2*u)).expand()==0
f=x*(x*x-4)/(x*x-2)
R=(y-2)**2/(y*y-2*y+8)
assert cancel(diff(f,x)*R.subs(y,x*x)-1)==0
U=y*(y-4)**2/(y-2)**2
P=y**3-20*y**2+64*y-48
Q=y**5-4*y**4-20*y**3-336*y**2+1536*y-1408
D=y**2-2*y+8
F=4*R**2*(1-U/12)
assert cancel((U-12)*(y-2)**2-P)==0
assert cancel(diff(F,y)+(y-2)*Q/(3*D**3))==0
def boxes(p):
    poly=Poly(p,y)
    ans=[]
    for (a,b),m in poly.intervals(eps=Rational(1,10**17)):
        assert a<b and m==1 and poly.count_roots(a,b)==1
        print('root',a,b,'~ %.13f'%float((a+b)/2))
        ans.append((a,b))
    assert len(ans)==3
    return ans
p,q=boxes(P),boxes(Q)
assert 0<p[0][0]<p[0][1]<q[0][0]<q[0][1]<2<q[1][0]<q[1][1]<p[1][0]<p[1][1]<4<q[2][0]<q[2][1]<p[2][0]
assert F.subs(y,0)==1 and F.subs(y,4)==Rational(1,4)
a,b=q[-1]
# At y>4 all terms below have positive factors.
lo=(a-2)**4/(b*b-2*b+8)**2*(4-b*(b-4)**2/(3*(a-2)**2))
hi=(b-2)**4/(a*a-2*a+8)**2*(4-a*(a-4)**2/(3*(b-2)**2))
assert Rational('1.0862303521412')**2 < lo < hi < Rational('1.0862303521413')**2
assert Rational('4.03006532862')**2 < p[-1][0] < p[-1][1] < Rational('4.03006532863')**2
print('speed in (1.0862303521412,1.0862303521413)')
print('ground energy in (-2.03006532863,-2.03006532862)')
