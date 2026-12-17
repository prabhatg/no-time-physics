from heat import A,lo,hi
def g(x):return x*(-x/4).hypgeom_1f1(1,1.5)
l=A(3);r=A(32)
def w(x): return (x-2)*g(x)-2*x
assert w(l)<0<w(r)
for _ in range(60):
 m=(l+r)/2
 if w(m)>0:r=m
 else:
  assert w(m)<0
  l=m
print('peak bracket',lo(l),hi(r))
print('g maximum',lo(2*r/(r-2)),hi(2*l/(l-2)))
print('propagator minimum bound',lo((l-2)/l))
assert r<16 and 2*l/(l-2)<3
assert (-A(16)).exp()*196<4
