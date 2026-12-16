from pair import *
from flint import arb_mat
from math import factorial
# Project u^3 (1-u)^2 P(u), a variation of the CDF, against kernel derivatives.
# Rows integrate 2u^4(1-u)^2 P(u) * dK_j(u²)/dF, divided by 100.
# derivative e^-w w^j/j! is Pois(j-1)-Pois(j). Use triangular equivalent
# E[Z² Pois(j;100 Z² u²)], Z~Beta(1,2), j=0..3.
ctx.prec=420
def weight(j,k):
    r=A(0);w=A(1)
    for i in range(421):
        m=2*(i+j)
        z=m+5+k
        r+=w*4/((m+3)*(m+4)*z*(z+1)*(z+2))
        w*=-A(100)/(i+1)
    return (r+A(0,abs(w).upper()))*100**j/factorial(j)
def constant(k):
    z=k+5
    return A(2)/(z*(z+1)*(z+2))
rows=[[constant(i) for i in range(6)]]+[[weight(j,i) for i in range(6)] for j in range(4)]
m=arb_mat([r[:5] for r in rows])
assert abs(m.det())>0
c=m.solve(arb_mat([[-r[5]] for r in rows]))
shape=R([c[i,0] for i in range(5)]+[1])
show('det, variation endpoint',m.det(),shape(1))
assert shape(1)>0
shape=shape*(1/shape(1))
for row in rows:
    res=sum(v*w for v,w in zip(shape.coeffs(),row))
    assert res.contains(0) and res.rad()<1e-25
show('P normalized',*shape.coeffs())
u=R([0,1])
def bounds(p):
    n=p.degree()
    z=[sum(p[i]*Q(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
    return min(v.lower() for v in z),max(v.upper() for v in z)
def assess(base,eps):
    ratios=[]
    for sign in [1,-1]:
        r=A(base)+sign*A(eps)*shape
        D=1+u*(1-u)*r
        L=2*u**2*(1-u)*D
        dens=L.derivative()+2*u
        # dens/(u(1-u))
        s=R([sum(dens[i] for i in range(1,j+2)) for j in range(dens.degree()-1)])
        assert all(v.contains(0) for v in (s*u*(1-u)-dens).coeffs())
        grid=[R([A(i)/64,A(1)/64]) for i in range(64)]
        low=lambda p:min(bounds(p(x))[0] for x in grid)
        if low(D)<=0 or low(s)<=0:return False
        # b=(x(1-x))^1/2 (6/(gJ))^1/4, V=(u(1-u)D) d log(gJ)/du
        # gJ = u²(1-u)^2 sD. V=Vn/s
        B=u*(1-u)*D
        Vn=2*(1-2*u)*D*s+u*(1-u)*(s*D).derivative()
        N=Vn**2-4*B*(Vn.derivative()*s-Vn*s.derivative())-4*s**2
        # extremal NEC sign by point values plus Bernstein bound
        samples=[N(A(j)/64) for j in range(1,64)]
        neg=any(v<0 for v in samples)
        integ=J(lambda x,analytic:-poly(r,x)/poly(D,x))
        amp=((2*integ).exp()*(1-2*r(1)/3)).sqrt().sqrt()
        ratios.append(amp)
        show('p e sign, D lower, s lower, A, negative NEC point',base,eps,sign,low(D),low(s),amp,neg)
    show('ratio',ratios[1]/ratios[0])
    return True
for e in ['.25','.1','.05','.01']:
    if not assess('.7',e):print('inconclusive positivity',e)
