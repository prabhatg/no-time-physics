# A local mixed state and the cost of bounded fluctuations

**VERIFIED obstruction.** Suppose the covariance V has finite second moments and the original integer commutator D. Positivity requires $V+iD/2\ge0$. Take two equal-time rows in 1+1 embedded in 3+1, $A_i=(0,i)$ and $B_j=(n+1/2,j-n)$, $0\le i,j<n$. Within rows every pair is spacelike. Across rows the links have $T_{ij}=1_{i\le j}$ since $i-j+n<n+1/2$ exactly then. These strict inequalities persist on open sets of sprinkled configurations. Take the SVD of T. Orthogonal changes within each row reduce D to pairs with commutator magnitudes $\sigma_j(T)$. By the uncertainty inequality and arithmetic-geometric mean, each pair contributes at least $\sigma_j$ to the trace. Thus
$$
\frac{\mathrm{tr}\,V}{2n}\ge\frac1{2n}\sum_{j=1}^n
\frac{1}{2\sin[(2j-1)\pi/(4n+2)]}
\ge\frac{2n+1}{2n\pi}\sum_{j=1}^n\frac1{2j-1}.
$$
Indeed $T^{-1}$ is the first difference with ones on the diagonal and negative ones immediately above. Its transpose times itself has diagonal $1,2,\ldots,2$ and adjacent entries $-1$. Substituting $\cos[(k-1/2)\theta]$ at coordinate $k=1,\ldots,n$ gives eigenvalue $4\sin^2(\theta/2)$ with $\cos[(n+1/2)\theta]=0$. The lower bound diverges. No state rule with uniformly bounded point variance can retain every original link on all orders, including correlated and non-Gaussian rules. This does not exclude finite mean entropy per link on typical orders. [Numerical checks](test.log) include n through 128.

**CONDITIONAL construction.** In the supplied rest frame keep only links of duration at most one discreteness unit. Keep each such link only if among the shortest K eligible outgoing links at its base and the shortest K incoming at its tip. Times are continuous, ties are null. Give each kept link one independent vacuum oscillator. Add its momentum to the base and position to the tip. Pad unused slots with one independent vacuum quadrature each. The field operator at a vertex is the sum over its 2K slots, so its symmetric covariance is $V=KI$ and its commutator is exactly the signed retained adjacency with positive future-past entry. Shared vertices are consistent across overlapping sets. This is a purification using extra degrees of freedom. It need not be a ground state of a scalar Hamiltonian. A kernel of D can carry classical fluctuations in this construction.

**VERIFIED locality.** Any competing link or intervening vertex affecting an endpoint pair of duration at most one is within time and spatial separation one of at least one of the endpoints. Thus a diameter-10 concentric diamond includes the necessary margin for the entire diameter-6 inner record. The original inner horizon marks remain fixed by causality. All their retained ranks agree upon enlargement from 10 to 12. This finite margin uses embedding and a preferred frame.

**VERIFIED entropy.** Every retained link has $\nu=K$, $z=\ln[(K+1/2)/(K-1/2)]$ and $s=\ln(K+1/2)+(K-1/2)z$. For a nonsingular principal subset of 2r retained endpoints, the integer determinant bound gives $\prod\nu_i^2\le K^{2r}$, so $S\le r(1+\ln K)$ independently of diamond size. No entropy is assigned to the center. The outer-independent separate-pair entropy is a mixed record entropy. It is not a calculation of spatial entanglement across the horizon.

| K | Retained at diameter 6 | Retained at 10 and 12 | Gap | Pair entropy | Joint ceiling per retained mark |
|---:|---:|---:|---:|---:|---:|
| 1 | 34 | 31 | 1.098612 | .954771 | 1 |
| 2 | 42 | 41 | .510826 | 1.682529 | 1.693147 |
| 3 | 46 | 46 | .336472 | 2.093944 | 2.098612 |

**VERIFIED numerical.** The same 56 marks in 24 trials as the parent challenge give 18 windows with readings per row. Nine links are too long. The cap loses an additional 16, 6 or 1 by row at diameter 10. [Protocol](protocol.md) · [Generator](test.py) · [All ranks](ranks.dat) · [Replay](replay.sh). Zero ranks denote discarded long links. Comparison at all five sizes uses the inherited coordinates and seeds.

**REFUTED in scope.** Only K=3 passes the separate .4104523756 gap screen. None reaches 36.276 nats per original mark even ignoring all losses. The local regulator also removes long near-null hops essential to the original retarded propagator. **UNRESOLVED** A Lorentz-compatible state with the correct response and typical horizon entropy remains to be constructed.
