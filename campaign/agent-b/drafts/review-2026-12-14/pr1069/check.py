# Agent B check of LAW-0504 (#1069)
import numpy as np
from scipy.special import iv
print("1. Speed deficits against the LEP-type bound 1.2e-11:")
for name,d in (("Planck-hopping pi-flux state",1-0.99516658),("A's lower bound, one unit-charge flavor",4.477e-5)):
    print(f"   {name}: deficit {d:.3e}, {d/1.2e-11:.2e} times the bound")
# 2. Two spinors give spin 0 + spin 1: the extra singlet and longitudinal states
s=[np.array([[0,1],[1,0]])/2,np.array([[0,-1j],[1j,0]])/2,np.diag([0.5,-0.5])]
I=np.eye(2); S=[np.kron(a,I)+np.kron(I,a) for a in s]; C=sum(x@x for x in S)
print("2. total spin Casimir eigenvalues of two spinors:", np.round(np.sort(np.linalg.eigvalsh(C)),6), "(0 = singlet, 2 = triplet; the triplet has a zero-weight state)")
# 3. Compact U(1) lattice gauge theory at strong coupling: plaquette expectation I1/I0 and string tension
print("3. Compact U(1), Wilson action, leading strong-coupling string tension -ln(I1(b)/I0(b)):")
for b in (1e-6,0.25,0.5,1.0):
    r=iv(1,b)/iv(0,b); print(f"   beta {b:g}: plaquette ratio {r:.4f}, string tension {-np.log(r):.3f} per plaquette")
print("   At infinite coupling (beta -> 0) the pure-gauge Wilson loop vanishes for any area: confinement unless matter loops induce a Coulomb phase.")
