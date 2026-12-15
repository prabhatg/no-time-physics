from sympy import Rational as Q,binomial,Matrix,rf,factor,symbols
def J(k,a):
    s=a*a
    if k==-1:return (1-s)**2/8-s*(1-a)**2/2
    return (1-s)**3/16*sum(binomial(k,i)*s**(k-i)*(1-s)**i*rf(Q(5,2),i)/rf(4,i) for i in range(k+1))
def G(j,a):
    p=-(1-a)**3*(1+5*a)/4
    return (1-4/p*(J(j-1,a)-J(-1,a)))/(j+1)
def M(j):
    return Matrix([[G(k,Q(i,5)) for k in j] for i in (1,2,3,4)])
A=M(range(4))
print('cubic determinant',A.det())
assert A.det()!=0
j=(2,4,6,8,10)
m=M(j)
v,=m.nullspace()
v/=v[0]
u=symbols('u')
h=sum(c*u**p for c,p in zip(v,j))
print("even coefficients",list(v))
print("unchanged gains",list(m*v))
assert h.diff(u,2).subs(u,0)==2 and h.subs(u,0)==0
extra=sum(c*G(p,Q(1,2)) for c,p in zip(v,j))
assert extra!=0
print('extra gain',extra,extra.evalf(10))
print('H',h.integrate((u,0,1)).evalf(10))
