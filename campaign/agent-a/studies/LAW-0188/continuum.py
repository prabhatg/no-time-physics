# Independent differentiation of the local transport and radial PDE.
import sympy as sy
import numpy as np
from kernel import series
t,x,y,z,s,w,f,m=sy.symbols('t x y z s w f m',real=True)
I=sy.I
P=(t,x,y,z)
def box(h):
    return sy.diff(h,t,2)-sum(sy.diff(h,a,2) for a in P[1:])
def cov(h):
    def D(k,X):
        return sy.diff(X,P[k])+I*[f*x/2,-f*t/2,0,0][k]*X
    return D(0,D(0,h))-sum(D(i,D(i,h)) for i in [1,2,3])
W=t*t-x*x; S=W-y*y-z*z
for j in range(4):
    for k in range(4):
        a=S**j*W**k
        ref=f*f/4*W*a
        if j:ref+=4*j*(j+1+2*k)*S**(j-1)*W**k
        if k:ref+=4*k*k*S**j*W**(k-1)
        assert sy.expand(cov(a)-ref)==0
print('operator verified on 16 basis polynomials')
# Rational power-series recurrence, derivative of the 4D front and 2D constant.
for d in (2,4):
    c=series(d,1,1.3,9)
    if d==4:c*=2*np.pi
    rat=sum(sy.Rational(float(c[j,k])).limit_denominator(10**26)*s**j*w**k for j,k in zip(*np.nonzero(c)))
    r=4*s*rat.diff(s,2)+2*d*rat.diff(s)+(1+sy.Rational(169,400)*([s,w][d==4]))*rat
    if d==4:
        r+=8*w*rat.diff(s,w)+4*w*rat.diff(w,2)+4*rat.diff(w)
        b=4*(rat+2*w*rat.diff(w)).subs(s,0)+1+sy.Rational(169,400)*w
        assert max(abs(float(x)) for x in sy.Poly(b,w).all_coeffs())<1e-12
    else:assert rat.subs(s,0)==sy.Rational(1,2)
    err=max(abs(float(v)) for (j,k),v in sy.Poly(r,s,w).terms() if j+k<9)
    assert err<1e-12
    print(d,'PDE residual below 1e-12 through degree eight')
