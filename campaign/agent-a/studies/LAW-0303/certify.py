"""Wide sign intervals and Mellin identities, including independent quadrature."""
from inverse import *
from math import comb
for x,l,h,margin in [(bd,'9.5','24','.049'),(six,'3.75','8','.152'),(C,'1','2','.177')]:
    L=A(l);H=A(h)
    p=[dot(v,x)/D*(-1)**k for k,(_,v) in enumerate(terms0)]
    v=[(H-L)**j*sum(p[k]*comb(k,j)*L**(k-j) for k in range(j,N)) for j in range(N)]
    bound=min(sum(v[k]*comb(i,k)/comb(N-1,k) for k in range(i+1)) for i in range(N))
    bound-=tail*sum(abs(t) for t in x)/D
    assert bound>A(margin)
    print('cut interval',l,h,'minimum coefficient lower test',bound.str(12))
# 1/G+ cut continuum positivity and endpoint bounds
assert D>0 and c>0 and U>0 and mass>0 and S>U
# Mellin transform of the interior composed with radial K transform
for q0 in ['1.53','1.65','1.75']:
    q=A(q0);p=1-q/2
    left=pi*4**(q-1)*a**(-p)*(q-1).gamma()*q.gamma()
    right=-a**p*2**(4*p-2)*(2*p).gamma()/(pi*(2-2*p).gamma())
    gap=left*right-pi/(pi*q).sin()
    assert gap.contains(0) and abs(gap)<A('1e-135')
    print('Mellin factors and residual',q0,left.str(10),right.str(10),gap.str(3))
# arithmetic independent of layer solve
for k,r in [(0,A(1)),(1,1/D),(2,P0)]:
    assert r>0
for j in range(3):
    h,d=poly(A(j+1)/2)
    assert dot(h,C).contains(0)
print('log ratio at u=2 for six and eleven')
line(*(dot(rows[-1],v)/dot(rows[-1],bd) for v in [six,C]))
print('analytic z^2 coefficient for eleven')
line(dot(terms0[2][0],C)/D)
