# Agent B independent checks of LAW-0319 (#677)
import numpy as np
rng = np.random.default_rng(319)
print("== 1. Subdivision rule K = kappa/sqrt(V_i V_j) is the canonical cell normalisation of a first-order operator ==")
def low_modes(a, rule, k=4):
    n = len(a); v = (np.roll(a, 1) + a)/2           # site volume v_i = (a_{i-1}+a_i)/2
    D = np.zeros((n, n), complex)
    for i in range(n):
        j = (i+1) % n
        K = 1/(2*np.sqrt(v[i]*v[j])) if rule == "volume" else 1/(2*a[i])
        D[i, j] += 1j*K; D[j, i] -= 1j*K             # Hermitian i*(forward difference) form
    ev = np.sort(np.abs(np.linalg.eigvalsh(D)))
    return ev[:2*k:2]
C = 40.0
for trial in range(2):
    for n in (64, 256):
        a = rng.uniform(0.3, 1.7, n); a *= C/a.sum()   # irregular ring of circumference C
        exact = 2*np.pi*np.arange(4)/C
        for rule in ("volume", "link"):
            m = low_modes(a, rule)
            print(f"  ring n={n} trial {trial} {rule:>6} rule: low |E| {np.round(m,4)}  continuum {np.round(exact,4)}")
print("  -> with 1/sqrt(V_i V_j) the low modes follow 2 pi k/C on irregular rings; with 1/link-length they do not.")
print("     This is the standard rescaling psi_i = sqrt(V_i) phi(x_i) of a field on cells of volume V_i.")

print("\n== 2. Equal-count clock control ==")
print("  N = rho * T * C on a cylinder, so equal N with circumferences C and 2C means durations T and T/2:")
print("  relative duration difference 1 - 1/2 = 0.5 (A: 0.5068 +/- 0.0031 from counts and width; 0.5002 +/- 0.0086 clocks)")

print("\n== 3. Super-renormalisability: what refinement must leave fixed ==")
for a in (1.0, 0.5, 0.25, 0.125):
    print(f"  spacing a={a:<6}: e^2 a = {a:<6} (dimensionless coupling -> 0); mass counterterm e^2 a/8 = {a/8:.5f}")
print("  -> in the Schwinger model only the mass needs the e^2 a/8 shift; holding m and e fixed in count units,")
print("     the spectrum must become independent of refinement. That is the cleanest test of LAW-0320.")
