# Agent B independent checks of LAW-0317 (#673)
import numpy as np, itertools, sympy as sp
print("== 1. Recovery theorem = irreducibility of signed permutations on C^n ==")
def commutant_dim(gens, n):
    # solve X G = G X for all generators; dimension of solution space
    rows = []
    for G in gens:
        A = np.kron(np.eye(n), G.T) - np.kron(G, np.eye(n))   # vec(XG - GX) for row-major vec
        rows.append(A)
    M = np.vstack(rows); s = np.linalg.svd(M, compute_uv=False)
    return int(np.sum(s < 1e-10)) + max(0, n*n - M.shape[0])
for n in range(2, 7):
    gens = []
    for i in range(n-1):                      # adjacent swaps
        P = np.eye(n); P[[i, i+1]] = P[[i+1, i]]; gens.append(P)
    for i in range(n):                        # independent pi phase on one arm
        D = np.eye(n); D[i, i] = -1; gens.append(D)
    full = commutant_dim(gens, n)
    print(f"  n={n}: commutant of swaps + independent sign flips has dimension {full} (1 = irreducible);"
          f" swaps alone: {commutant_dim(gens[:n-1], n)} (the symmetric line splits off)")
print("  -> with independent phases the only stable subspaces are 0 and C^n (A's theorem); with common phases")
print("     the permutation representation splits into the symmetric line plus the rest, so compression is possible.")

print("\n== 2. Instruments ==")
print("  clock T = sqrt(2X/rho), ruler L = sqrt((X_A+X_B)/rho) - sqrt(2 X_AB/rho): for diamond T=3, L=1:",
      "N_A = rho T^2/2, N_AB = rho (T-L)^2/2 ->", "L =", float(sp.sqrt(sp.Rational(2*9,2)) - sp.sqrt(2*sp.Rational(4,2))))
print("  halving the overlap weight at T=3, L=1: L_hat =", round(float(3 - sp.sqrt(sp.Rational(4,2))), 4), "(A 1.594 +/- 0.004)")

print("\n== 3. Gauss law makes the field a which-path record (1+1, flux eigenstates) ==")
# A charge in superposition of sites x1 and x2 on a line with background flux 0 to the left.
# Gauss law: flux on links between x1 and x2 differs by one unit between the branches.
for x1, x2 in [(0, 1), (0, 3), (2, 7)]:
    links = 10
    flux1 = [0 if j < x1 else 1 for j in range(links)]
    flux2 = [0 if j < x2 else 1 for j in range(links)]
    diff = sum(1 for a, b in zip(flux1, flux2) if a != b)
    print(f"  sites {x1},{x2}: flux differs on {diff} links -> overlap of field states 0 in the electric basis")
print("  -> in the strong-coupling (flux-eigenstate) limit the field fully records the path; with hopping the")
print("     flux fluctuates and the overlap becomes a function of separation and coupling. That function is the")
print("     gauge-theory version of 'which information must survive'.")
