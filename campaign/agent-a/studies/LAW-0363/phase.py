"""Asymptotic response versus a common unitary carrier. Exploratory."""
import math
from flint import arb as R,ctx
ctx.prec=120
def chord(n,t):
    W=R(0)
    for i in range(n):
        u=R(i)/n;v=R(i+1)/n
        mass=(v*v*(3-2*v)-u*u*(3-2*u))
        def fourth(k):
            return 1/(1+R(max(n-t*k,0))**8/n**8)**4
        W+=mass*fourth(i).union(fourth(i+1))
    return 1/(2*W.sqrt())
x=chord(8192,1);y=chord(8192,2)
def show(a):
    return '%.6f %.6f'%((math.floor(float(a.lower())*1e6)-1)/1e6,(math.ceil(float(a.upper())*1e6)+1)/1e6)
print('H01',show(x),'H02',show(y),'H12 1')
d=x-y
print('gap',show(d),'Gram determinant',show(-d*d))
assert d>0
for e in ['.0001','.0005','.001','.002','.005']:
    u=R(e)
    print('uniform absolute error',e,'excludes passive fit',int(d>2*u+(2*u).sqrt()))
# Radiation. Reciprocal square = 1 + 4/5*z + z^2/7. z=2 cosh x - 2.
roots=[(14+s*math.sqrt(21))/5 for s in (-1,1)]
# c1+c2=28/5, c1*c2=7
print('root constants',*(round(r,10) for r in roots))
for ratio in [1,1.5,2,5,10]:
    x=math.log(ratio)
    z=(ratio-1)**2/ratio
    h=1/math.sqrt(1+.8*z+z*z/7)
    prod=1.0
    N=5000
    for c in roots:
        theta=math.acos(1-c/2)
        for j in range(-N,N+1):
            prod/=math.sqrt(1+(x/(2*j*math.pi+theta))**2)
    bound=x*x/(2*math.pi**2*(N-.5))
    assert -1e-10<=math.log(prod/h)<=bound+1e-10
    print('ratio H product log_error_bound coherent_survival phase_survival',ratio,
          *(round(v,9) for v in (h,prod,bound,h*h,1.)))
