# Agent B checks for LAW-0306 (#650). Exact (fractions/sympy) where stated, else numerical.
import itertools, numpy as np, sympy as sp
from fractions import Fraction as Fr
print("== 1. Exact CHSH for Phi+, Alice Z,X, Bob (3Z +- 4X)/5")
E = lambda a, b: a[0]*b[0] + a[1]*b[1]          # Phi+: <ZZ>=<XX>=1, <ZX>=0 ; vectors in (Z,X) coefficients
A0, A1, B0, B1 = (1,0), (0,1), (Fr(3,5),Fr(4,5)), (Fr(3,5),Fr(-4,5))
print(" CHSH =", E(A0,B0)+E(A0,B1)+E(A1,B0)-E(A1,B1))
print("== 2. Detector-efficiency condition and the M thresholds")
eta, V = sp.symbols('eta V', positive=True)
S = 2*eta**2*sp.sqrt(1+V**2) + 2*(1-eta)**2
print(" S>2 <=> eta^2 V^2 > 4(1-eta):", sp.simplify(sp.expand((2-eta)**2 - eta**2*(1+V**2)) - (4*(1-eta) - eta**2*V**2)) == 0)
for et in [0.85, 0.90]:
    Vmin = np.sqrt(4*(1-et))/et
    for M in range(0, 30):
        K = int(np.floor(np.sqrt(M))); ell = 2*K + 1; v = np.cos(np.pi/(ell+1))
        if v > Vmin:
            Sval = 2*et**2*np.sqrt(1+v**2) + 2*(1-et)**2
            print(f" eta={et}: V_min={Vmin:.5f}; first shell M={M} (K={K}, chain {ell}, V={v:.6f}), CHSH={Sval:.6f}"); break
print("== 3. Repair normalization Z_n = sum_j C(n,j)(1+ij) = 2^n(1+in/2)")
n = sp.symbols('n', integer=True, nonnegative=True)
print(" check n=0..8:", all(sum(sp.binomial(k,j)*(1+sp.I*j) for j in range(k+1)) == 2**k*(1+sp.I*sp.Rational(k,2)) for k in range(9)))

print("== 4. Closing condition on the final unlabelled order (B proposal)")
# naturally labelled growth: element k's past is a downset of {0..k-1}; complex percolation amplitude p^m (1-p)^(k-|S|)
p = sp.Rational(1,2) + sp.I/2
def downsets(rel, k):
    out = []
    for bits in itertools.product([0,1], repeat=k):
        S = {i for i in range(k) if bits[i]}
        if all(j in S for i in S for j in range(k) if rel[i][j]): out.append(S)
    return out
def canon(rel, N):
    best = None
    for perm in itertools.permutations(range(N)):
        key = tuple(rel[perm[i]][perm[j]] for i in range(N) for j in range(N))
        best = key if best is None or key < best else best
    return best
def histories(N):
    hs = [((), [[0]*N for _ in range(N)], sp.Integer(1))]
    for k in range(N):
        new = []
        for tag, rel, amp in hs:
            for S in downsets(rel, k):
                maxima = [i for i in S if not any(rel[j][i] for j in S)]  # rel[j][i]=1 means i<j? we store rel[a][b]=1 if b<a
                r2 = [row[:] for row in rel]
                for i in S: r2[k][i] = 1
                a = amp * p**len(maxima) * (1-p)**(k-len(S))
                new.append((tag + (tuple(sorted(S)),), r2, a))
        hs = new
    return hs
for N in [2, 3, 4]:
    hs = histories(N)
    total = sp.nsimplify(sum(a for _,_,a in hs))
    classes = {}
    for tag, rel, a in hs: classes.setdefault(canon(rel, N), []).append(a)
    amps = {c: sp.simplify(sum(v)) for c, v in classes.items()}
    norm = sp.nsimplify(sum(sp.Abs(a)**2 for a in amps.values()))
    print(f" N={N}: {len(hs)} labelled histories, sum of amplitudes {total}; {len(amps)} unlabelled final orders;"
          f" rank of D with closing = {len([a for a in amps.values() if a != 0])} (scalar rule: 1); D(Omega,Omega)=sum|a(C)|^2 = {norm} = {float(norm):.6f}")
