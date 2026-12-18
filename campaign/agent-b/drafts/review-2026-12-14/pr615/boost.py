# B check for LAW-0288: center-of-energy law versus A's flat-band theorem.
# Heisenberg rate of the midpoint energy dipole D=(XH+HX)/2 in a Bloch band is
# dD/dt = (1/2) dH^2/dk  (up to sign convention). A: dD/dt=0 => flat bands.
# B: dD/dt = c^2 * P with P the translation generator k (equivalence of the
# momentum that sources gravity with inertial momentum) => H^2 = c^2 k^2 + M^2.
import sympy as sp
k1,k2,k3,c,m=sp.symbols('k1 k2 k3 c m',real=True)
I2=sp.eye(2); Z=sp.zeros(2)
sx=sp.Matrix([[0,1],[1,0]]); sy=sp.Matrix([[0,-sp.I],[sp.I,0]]); sz=sp.Matrix([[1,0],[0,-1]])
def kron(a,b): return sp.kronecker_product(a,b)
al=[kron(sx,s) for s in (sx,sy,sz)]; be=kron(sz,I2)
ks=[k1,k2,k3]
H=c*sum((a*k for a,k in zip(al,ks)),sp.zeros(4))+m*be
H2=sp.simplify(H*H)
print("Dirac H^2 =", sp.simplify(H2-(c**2*(k1**2+k2**2+k3**2)+m**2)*sp.eye(4))==sp.zeros(4))
for i,k in enumerate(ks):
    rate=sp.simplify(sp.diff(H2,k)/2)
    print(" dD_%d/dt = c^2 k_%d * 1:"%(i+1,i+1), sp.simplify(rate-c**2*k*sp.eye(4))==sp.zeros(4))
# nonrelativistic band fails
E=k1**2/(2*m); print("Schrodinger: (1/2)d(E^2)/dk =",sp.simplify(sp.diff(E**2,k1)/2),"(not proportional to k)")
# general solution of d(H^2)/dk_i = 2 c^2 k_i: H^2 - c^2 k^2 is k-independent
print("Integrability: H^2 = c^2 k^2 + M^2 with constant M^2 (Dirac's square-root condition)")
# lattice: 1D Wilson fermion r=1
k=sp.symbols('k',real=True)
Hw=sp.Matrix([[m+1-sp.cos(k), sp.sin(k)],[sp.sin(k), -(m+1-sp.cos(k))]])
r=sp.simplify(sp.diff(Hw*Hw,k)/2)
print("1D Wilson r=1: (1/2)dH^2/dk =", sp.simplify(r[0,0]), " off-diag", sp.simplify(r[0,1]))
# 3D Wilson: cross terms
Hw3=sum((a*sp.sin(kk) for a,kk in zip(al,ks)),sp.zeros(4))+be*(m+sum(1-sp.cos(kk) for kk in ks))
r3=sp.expand(sp.simplify((sp.diff(Hw3*Hw3,k1)/2)[0,0]))
print("3D Wilson r=1: (1/2)dH^2/dk1 =", sp.factor(r3), " depends on k2,k3:", r3.has(k2) or r3.has(k3))
# small-k expansion of 3D Wilson rate minus (m+... ) sin k1: Lorentz violation order
