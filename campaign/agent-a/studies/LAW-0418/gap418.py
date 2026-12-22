"""Uniform randomized split. Exact lower and upper certificates for its spectral gap."""
import sympy as S
from fractions import Fraction as F
from math import comb
x=S.symbols('x')
# On 0<u<=1/2 use x=(2u)^(1/6), g(u)=(1-u) x^(-7) P(x). Reflect for u>1/2.
u=x**6/2
# Found by polynomial optimization. Only the rational verification matters here.
deg=[0,2,3,4,5,6,8,9,10,11,12]
nums=[100000000,-9078497400,78792652932,-328383435463,774244996649,-938950939673,
       1947459907960,-3277957942955,2738646843562,-1211757625976,226962895353]
P=sum(c*x**k for k,c in zip(deg,nums))/S.Integer(10**8)

def primitive(f):
    # Primitive of f(u)*g(u) du, using substitution x=(2u)^(1/6)
    poly=S.Poly(S.cancel(x**6*f*(1-u)*P*S.diff(u,x)),x)
    z=0
    for (i,),q in poly.terms():
        j=i+1-6-7
        assert j!=0
        z+=x**j*q/j
    return z
def tail(z):return z.subs(x,1)-z
def bernstein_min(poly):
    p=S.Poly(S.cancel(poly),x)
    assert p.degree()<=70
    return min(sum(v*S.Rational(comb(k,i),comb(70,i)) for (i,),v in p.terms() if i<=k)
               for k in range(71))

a=primitive(u/(1-u))
b=primitive(u**2)
# Integral over s<u and s>u of the derivative operator, by symmetry.
left=a+b/u**3
right=a.subs(x,1)+tail(primitive((1-u)/u))+(b.subs(x,1)+tail(primitive((1-u)**2)))/(1-u)**3
# Polynomial forms after multiplying by x^7*(1-u)^3.
g=(1-u)**4*P
h=x**7*(1-u)**3*(left+right)/2
l=S.Rational(702,1000)
m1,m2=bernstein_min(g),bernstein_min(l*g-h)
assert m1>0 and m2>0
print("positive Bernstein minima %.9g %.9g, lower bound %.9g"%(float(m1),float(m2),2*(1-float(l))))

# Construct a real antisymmetric step function on a symmetric rational grid.
N=10**15
half=[0]+[round(N/(1+1.04**j)) for j in range(700,-1,-1)]
pts=half+[N-i for i in half[-2::-1]]
vals=[]
for a,b in zip(half,half[1:]):
    t=(a+b)/(2*N)
    vals.append(round(1e7*(t**(-.2)-(1-t)**(-.2))))
vals+=list(-v for v in vals[::-1])
assert len(vals)==len(pts)-1
A=B=C=var=mean=num=0
for a,b,z in zip(pts,pts[1:],vals):
    assert b>a
    var+=(b-a)*z*z
    mean+=(b-a)*z
    # For earlier intervals i, integrate u/t² over the i,j rectangles.
    # The reflected triangles have equal contributions, canceling the 1/2.
    if a>0:num+=F((b-a)*(C-2*B*z+A*z*z),a*b)
    A+=b*b-a*a
    B+=(b*b-a*a)*z
    C+=(b*b-a*a)*z*z
assert mean==0 and F(596,1000)*var<num<F(600,1000)*var
print("exact step trial, bins",len(vals),"upper bound %.9g"%float(num/var))
