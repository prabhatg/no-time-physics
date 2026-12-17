"""B's pure time-dependent basis control, dimensionless two-level system."""
from sympy import Matrix, I, cos, sin, symbols, simplify, diag, zeros
t=symbols("t",real=True)
U=Matrix([[cos(t),-sin(t)],[sin(t),cos(t)]])
H=diag(0,1)
psi=U.H*Matrix([1,0])
obs=U.H*H*U
motion=obs-I*U.H*U.diff(t)
assert simplify(U.H*U)==diag(1,1)
assert simplify(I*psi.diff(t)-motion*psi)==zeros(2,1)
right=simplify((psi.H*obs*psi)[0])
wrong=simplify((psi.H*H*psi)[0])
assert right==0 and wrong==sin(t)**2
print('covariant energy',right,'fixed detector mistake',wrong)
print('omitted connection residual norm squared',simplify((psi.diff(t).H*psi.diff(t))[0]))
