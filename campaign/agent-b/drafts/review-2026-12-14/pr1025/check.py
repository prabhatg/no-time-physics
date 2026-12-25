# B: LAW-0482's sign identities are Pauli algebra; Gram determinant
import numpy as np, sympy as sp
H=np.array([[1,1],[1,-1]])/np.sqrt(2); Z=np.diag([1,-1]); X=H@Z@H
print("HZH = Pauli X:", np.allclose(X,[[0,1],[1,0]]))
C=X@Z@np.linalg.inv(X)@np.linalg.inv(Z); print("X Z X^-1 Z^-1 =", C.round(12).tolist(), "-> -I because X and Z anticommute")
print("(-1)^(n^2) = (-1)^n for n=0..20:", all((-1)**(n*n)==(-1)**n for n in range(21)), "(n^2 and n have the same parity)")
K=sp.symbols('K'); G=sp.Matrix([[2*(K-1),K-1],[K-1,K]]); print("det G =", sp.factor(G.det()), "-> rank 1 needs K = 1 (K >= 1)")
# a planar realization: the same X, Z act on a 2-mode doublet with no reference to embedding dimension
print("the doublet supplies su(2): 3 generators =", len([X, Z, 1j*X@Z]), "-> three internal axes come from choosing a two-state system")
