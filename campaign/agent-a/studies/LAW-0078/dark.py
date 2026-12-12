"""Rational dark pair for the width-seven array. No spectral cutoff."""
from bank_check import build
import numpy as np
A,X,Y,S=build(7,2)
# Four times the local generator, integral.
J=np.rint(4*A).astype(int)
assert np.array_equal(J,4*A)
u=np.zeros(len(A),dtype=int)
u[Y[14+14]]=1
u[Y[14+29]]=-1
v=np.zeros_like(u)
v[X[14]],v[X[29]],v[X[37+14]],v[X[37+29]]=-1,1,2,-2
assert not (u[0] or v[0] or u@v)
assert (u@u,v@v)==(2,10)
matter=np.zeros_like(J)
matter[:,Y[14:]]=J[:,Y[14:]]
matter=matter-matter.T
assert np.array_equal(matter@u,4*v)
assert np.array_equal(matter@v,-20*u)
for f in Y[:14]:
    assert not J[:,f]@v and not J[:,f]@u
print('width 7: matter maps u to v and v to -5u. All faces annihilate both. Port orthogonal.')
