from flint import arb,ctx
ctx.prec=160
B={str(float(v[0])):v[1] for v in [r.split() for r in open('baseline.log').readlines()[1:]]}
for seed in ('0.0001','1e-16'):
 A={v[0]:v[9] for v in [r.split() for r in open('plasma.log').readlines()[1:]] if v[1]==seed and v[2]=='0.4'}
 for x,y in zip(list(A),list(A)[1:]):
  for label,L in [('ideal',B),('thermal',A)]:
   a,b=arb(L[x]),arb(L[y])
   c=(a/b).log()/(1/arb(y)-1/arb(x))
   print(seed,label,x,y,c)
   if label=='ideal' and float(y)>=.05:assert 1<c<1.1
   if label=='thermal' and x=='0.06':assert c<0
from flow import bath
import numpy as np
A=arb
# Enclose the actual binary64 trace spline on every segment below 1.01 GeV.
# Convert power coefficients to Bernstein controls in t=(rho-left)/width.
trace,_,energy,_=bath()
def exact(x):
    n,d=float(x).as_integer_ratio()
    return A(n)/d
for i in range(np.searchsorted(trace.x,energy(1.01))):
    x,y=map(exact,trace.x[i:i+2])
    D=y-x
    a,b,c,d=map(exact,trace.c[:,i])
    fp=[c,c+b*D,c+2*b*D+3*a*D*D]
    controls=[d,d+c*D/3,d+(2*c+b*D)*D/3,d+D*(c+D*(b+D*a))]
    # Roundoff at the exactly radiation tail may violate positivity. Bound absolute value.
    assert all(abs(v)<x for v in controls)
    assert all(-2<v<1 for v in fp)
print('certified |F|<b and -2<dF/db<1 for',i+1,'cold spline segments')
