"""Massless sphere check using the unreduced tensor numerators. Midpoint comparison."""
import sympy as s
import numpy as np
v=x,y,z,w=s.symbols('x y z w',real=True)
n=x+s.I*y
def avg(poly):
    def moment(p):
        if any(a%2 for a in p):return 0
        return s.prod(s.rf(s.S.Half,a//2) for a in p)/s.rf(2,sum(p)//2)
    return sum(c*moment(p) for p,c in s.Poly(poly,*v).terms())
assert avg(z*z*n**4)==0
f=4*avg((x*x-y*y)**2)
pieces=[4*n*(-x/3+s.I*y/6),6*n*n*(x*x-y*y),
        16*(-2*n**3*(x**3+s.I*y**3)/3+n**4*sum(i**4 for i in v)/2-n**4*z*z/3)]
vals=[avg(z*z*p) for p in pieces]
g=32*sum(vals)
print('sphere',f,vals,g,f-g)
assert f==s.Rational(2,3) and g==-s.Rational(4,15)
# N cells per full axis, exploit even parity
for mu,ref in [(.25,(.01759227352143,-.0032835285650)),(.1,(.02540882816691,-.00616254832176))]:
    for N in (16,32,64,96,192):
        c=np.cos((np.arange(N//2)+.5)*(2*np.pi/N))
        a,b,d=c[:,None,None],c[None,:,None],c[None,None,:]
        B=(a-b)**2; S=2-a*a-b*b
        F=G=0
        for e in c:
            h=8+mu*mu-2*(a+b+d+e)
            F+=np.mean((2*B+4*S)/(3*h**3))
            G+=np.mean((8/15)*d*(B-S)/h**3)
        F*=2/N; G*=2/N
        err=max(abs(F-ref[0]),abs(G-ref[1]))
        print(mu,N,'%.9f %.9f %.2e'%(F,G,err))
    assert err<2.e-6
