# Tangential shapes begin at order two, transverse at four.
# P5 and P5k are the additional quadratic and mixed fifth sources.
from joint import *
ww=w.subs(w[8],0)
v=V*ww
P5=R.jacobian(x).xreplace(a)*v+B.xreplace(a)-s.Matrix([(v.T*h*v)[0]/2 for h in H])
ky=K*s.Matrix(s.symbols('y0:15'))
P5k=(R.jacobian(x).xreplace(a)*ky-s.Matrix([(ky.T*h*v)[0] for h in H]))
pr('kv',v)
pr('R5v2',P5)
pr('K^T R5v2',K.T*P5)
pr('K^T R5yv',K.T*P5k)
pr('K^TS',K.T*S)
pr('K^TF',K.T*F)
pr('v^T R5v2',v.T*P5)
assert not any((K.T*(S*ww+P5+P5k)).applyfunc(s.expand))
u=s.Matrix(list(z)+list(w))
b2=b+v
c3=(c+L*(S*ww+g*w[8]+P5+P5k.subs({s.Symbol('y'+str(i)):t for i,t in enumerate(N*z)}))).applyfunc(s.expand)
print('c3',c3.todok())
from itertools import combinations_with_replacement as cwr
with open('combined.txt','w') as out:
 for length in [1,2]:
  for inds in cwr(range(len(u)),length):
   term=s.prod(u[i] for i in inds)
   vals=[s.Poly(e,*u).coeff_monomial(term) for e in list(b2)+list(c3)]
   d=s.ilcm(*(e.q for e in vals))
   print(*inds,d,*[q*d for q in vals],file=out)
