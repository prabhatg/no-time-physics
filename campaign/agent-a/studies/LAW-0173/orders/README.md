# Is the scalar horizon entropy local under extension?

**REFUTED for the exact nesting requirement.** The LAW-0172 massless retarded scalar links inside a causally convex diamond survive enlargement exactly. Computing a fresh global Sorkin–Johnston state on each diamond changes the entropy of the same horizon pair even if every added event is spacelike to its two sites. This concerns a proposed state selection rule. It implies no superluminal signal. A rival fixes one ambient state once and restricts it consistently, paying for ambient preparation or a boundary condition.

## Counterexample with no center

**VERIFIED.** Use coordinates $(t,x,0,0)$ in units of $1/20$. Inside $|t|+|x|<40$ take $p=(-18,0)$, $q=(-6,-9)$, $u=(11,-1)$, $v=(28,0)$. The links form a chain. The pre-cut crossing of $x=t$ at negative times has base p and unique later pre-cut tip q. Enlarge the radius to $2a+30$, for any $a\ge20$, adding only $w=(-a,a+20)$ and $r=(-a-6,a+23)$. They are both spacelike to p, q and u, while $r\prec w\prec v$. Their invariant spacelike distances from p and q can be arbitrarily large. All inequalities are strict. [Symbolic geometry check](path.py).

**VERIFIED.** Both global integral commutators $D=L-L^T$ have determinant one. In vertex order p,q,u,v,w,r the links are an oriented path. Diagonal phases transform $iD$ to the unoriented path adjacency by making each successive off-diagonal entry positive. Thus for $n=4,6$, the diagonal of $2V=|iD|$ is
$$
d_j=\frac{2}{n+1}\sum_{k=1}^n
  \sin^2\left(\frac{jk\pi}{n+1}\right)
  \left|2\cos\left(\frac{k\pi}{n+1}\right)\right|.
$$
The absolute matrix is block diagonal by vertex parity, so $V_{pq}=0$. The canonical mode has $\nu=\sqrt{d_1d_2}/2$ and entropy $s=(\nu+1/2)\ln(\nu+1/2)-(\nu-1/2)\ln(\nu-1/2)$. [Arb enclosures](path.log) give a fall from 0.19403235956 to 0.17964035836 nats with change $-0.014392001204$ within $10^{-12}$. Even invertibility and unaltered incident links at both record sites fail to restore consistency.

## Recomputed states on nested sprinklings

**VERIFIED numerical.** [Frozen protocol](protocol.md) · [Calculation](nested.py) · [All windows](windows.dat) · [All pair readings](pairs.dat) · [Aggregate](nested.log). Concentric diamonds have diameters T in unit-density lengths. At T=6 the retained [prior comparison](prior.dat) is columns 2–6 and 8 of LAW-0172 subspace.dat for its T=6 rows. All 24 preparations recur, four empty and 20 yielding 56 marks, 44 canonical modes and seven windows with a nontrivial center. Enlarging to T=7 then 8 uses independent Poisson shells and the same 56 marks throughout. Indeed any later pre-cut point of a marked base lies in the initial diamond by causality and the upper-tip bound for negative times. Removing all initial-to-shell couplings at T=7 restores the initial covariance within $10^{-9}$. This disconnected control tests the matrix calculation only.

| T | Joint entropy sum | Reverse pivot sum | Conditioned sum | Lowest joint gap | Joint gaps below 0.4104523756 |
|---:|---:|---:|---:|---:|---:|
| 6 | 46.914665 | 46.145096 | 44.302936 | .619514 | 0 |
| 7 | 58.457422 | 57.737075 | 55.748131 | .464256 | 0 |
| 8 | 67.894293 | 67.458538 | 65.284431 | .394386 | 1 |

**VERIFIED numerical.** All entries in nats except counts and T. All 20 nonempty windows and all 56 pair readings increase in entropy at both larger sizes compared with T=6. The exact counterexample above excludes a universal sign. The new passing gap is in trial 22, with six endpoints and rank six. Its minimum gap evolves as .620738, .464256, .394386. Counting a successful modular step as evidence of a uniquely local physical interaction would therefore depend on the outer region.

**VERIFIED algebra.** Let K be the endpoint commutator, B the restricted real covariance, Z a basis of $\ker K$. Reversing vertex order before pivot selection changes the chosen representatives of the canonical coordinates. Two such choices differ by an invertible change of basis plus additions of central variables. For a Gaussian state condition on these commuting variables, replacing B by
$$
B_c=B-BZ(Z^TBZ)^+Z^TB
$$
where $+$ denotes the Moore–Penrose inverse. Positivity gives $B_cZ=0$ and $0\le B_c\le B$. The Schur complement of the central block of $B+iK/2$ also implies $B_c+iK/2\ge0$. Thus both forms descend to the quotient. Any representatives give simultaneous congruence and the same symplectic spectrum. The LAW-0172 Hadamard entropy bound still applies to this conditional covariance by the same diagonal bound. It gives no classical entropy of the center.

**VERIFIED numerical.** All seven windows with a center show pivot sensitivity at each size, up to .180848 nats at T=6. The conditioned entropy, minimum gap and count agree for the two pivot orders within the stated numerical checks. The outer dependence persists. The pseudoinverse drops singular values below relative $10^{-10}$, rank of K is exact, covariance identities use absolute tolerance $10^{-8}$, and positivity accepts $10^{-9}$ roundoff. [Replay](replay.sh) uses the study environment with OpenBLAS single-threaded and compares output bytes.

**UNRESOLVED.** An asymptotic area term, a continuum vacuum selected independently, a regulated center measure or other matter content need separate tests. Finite-state changes alone do not disprove a local UV curvature counterterm. The samples at three sizes share inner random points and are not independent evidence for any extrapolation.
