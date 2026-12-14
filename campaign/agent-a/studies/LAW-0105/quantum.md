# From SU(2) matter frames to a testable local rate

## Physical space and ledger

Place a rigid matter rotor $g_v\in SU(2)$ at each vertex and a transporter $U_{vw}$ on each oriented link. Gauge transformations act by $g_v\mapsto k_v g_v$, $U_{vw}\mapsto k_v U_{vw}k_w^{-1}$. The dressed coordinates $W_{vw}=g_v^{-1}U_{vw}g_w$ are invariant and separate the gauge orbits. Every orbit has a representative with all frames equal to identity. Haar invariance thus identifies the physical wave functions with functions of independent dressed links. There is no external gauge charge. The right action on matter frames induces a physical global conjugation of the W variables, distinct from the removed local gauge redundancy.

Use complete multiplets $|n,a,b\rangle=\sqrt{n+1}D^{n/2}_{ab}(W)$ with $n=0,\ldots,K$ and $0\le a,b\le n$. The link dimension is $\sum(n+1)^2$, or 5 and 14 at K=1 and 2. This cutoff preserves the left and right rotation algebras. Multiplication by a fundamental matrix entry followed by projection can lose unitarity at the top representation. See [Phys. Rev. D 109, 074501](https://doi.org/10.1103/PhysRevD.109.074501) for related SU(2) link bases. We use rigid matter, no fermions, and no identification with a weak or strong interaction spectrum.

For $i,j=0,1$ the upward element of $W_{ij}$ ending in $(n+1,a+i,b+j)$ is
$$\sqrt{\frac{f_i(a)f_j(b)}{(n+1)(n+2)}},\qquad f_0(a)=n+1-a,\quad f_1(a)=a+1.$$
The lowering matrix follows from $W_{ij}^\dagger=(-1)^{i+j}W_{1-i,1-j}$. End generators are the dual spin on the source and the ordinary spin on the destination. The diagonal generator stored as z is twice the magnetic number. Local matter kinetic energy is proportional to $4(\sum_{e\ni v}\mathbf J_{ev})^2$. Cross terms are $2z_i z_j+4(J_i^+J_j^-+J_i^-J_j^+)$. These are the intertwiners used in the search. No singlet constraint is imposed on the global right action.

[Model](rotor.py) uses $3L+1$ links. Rungs numbered 0 through L point down, upper and lower rails point right. At unit weights the energy in thousandths of ε is the sum of

- link $(31+e\bmod 7)4j_e(j_e+1)-(243+11e)\,\mathrm{Tr}\,W_e$,
- vertex $(22+v\bmod5)4\mathbf J_v^2$,
- plaquette $-(171+7p)\mathrm{Tr}(W_{\rm top}W_{\rm right}W_{\rm bottom}^\dagger W_{\rm left}^\dagger)$,
- four neutral probes with X coefficients (410,580,330,510), Z coefficients (180,270,160,140), and Z times anchor trace coefficients (261,307,224,273).

A and C sit on the first rung, B and D on the last. A and B are clocks. C and D store work in two levels. The pinned variant replaces the last two trace couplings with $W_{10}-W_{01}$ and $i(W_{00}-W_{11})$. These select nonparallel physical orientations in the matter frame. The orientation standard is supplied. Removing B's contact is a separate control. At a given station j let $h_j$ collect all terms centered there, including the full vertex kinetic energy. Stations are vertices in the radial projection and horizontal midpoints. Use weights one or $1+0.1x$, with x the station coordinate divided by total length. The inverse follow-up adds five samples of the stellar lapse. This is an imposed spatial weighting, with no source feedback in the lattice evolution.

## Exact finite search

Allow every single-factor matrix modulo identity, a separate scalar product for each pair of links at a vertex, each traced fundamental plaquette and each spin contact. A discarded B contact remains in the search basis. Matrix units except the last diagonal represent a basis modulo identity. The additional directions have distinct maximal supports and nonzero traceless components there. Complexifying the Hermitian space preserves the dimension sought because the commutant is closed under adjoint. The search includes the Hamiltonian and twice total $J_z$ and the two global ladder operators in the unpinned case. Their Hermitian span gives three rotations.

[Rank algorithm](rank.py) evaluates $\langle u|[H_N,B_k]|v\rangle$ on independent product covectors and vectors over the residue fields of primes 1009 and 2521. Each factor contracts to one. Multiplication of untouched factors therefore drops out. Nontrivial overlaps use the two orders of local matrix multiplication. With K at most 2 the entries use rational numbers, $\sqrt2,\sqrt3$ and $i$ with denominators invertible at both primes. Mapping those generators to consistent roots gives a ring homomorphism on the localized coefficient ring. A nonzero minor of the projected rows certifies at least that rank over characteristic zero. Sampling cannot turn an actual linear dependence into an independence. It can miss rank. Explicit symmetries bound rank from above. Intermediate integer sums in the blocked elimination stay below $2^{53}$ before modular reductions. Seeds and nonpivot columns permit replay. [All 32 primary ranks](rank.csv)

| Squares | K | Columns | Nullity, uniform | Nullity, gradient | Pinned gradient | Detached B |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 117 | 4 | 4 | 1 | 5 |
| 1 | 2 | 801 | 4 | 4 | 1 | 5 |
| 2 | 1 | 196 | 4 | 4 | 1 | 5 |
| 2 | 2 | 1,393 | 4 | 4 | 1 | 5 |

The lower bounds on nullity come from H, the three independent conjugation generators when all contacts are traces, and B's isolated energy when detached. The terms are rotationally invariant Casimirs or traces, and the unpinned state space includes nontrivial global multiplets. In the pinned case H alone suffices for the lower bound. In every entry the modular rank saturates the corresponding upper bound. We solve on the full dressed space. A generator required to conserve energy **only** on some smaller sector could have additional directions.

**Wider follow-up.** At one square and K=1 [wide.py](wide.py) replaces the four dot products and four contacts by all operators on those eight pairs, retaining singles and the loop. For a pair i,j subtract each local scalar contraction before multiplying two insertions, then restore singles. This accounts for Hamiltonian terms overlapping both sites exactly once. The column count is $108+4(24^2)+4(24\cdot3)+1=2701$. At prime 1009 the [two minors](wide.log) have size 2,697 unpinned and 2,700 pinned. No such result is claimed for general multiplaquette neighborhoods, arbitrarily large representations or the continuum.

## What a symmetry can hide

[Independent small-volume check](audit.py) forms explicit 10,000-dimensional sparse operators, assembles vertex Casimirs by squaring their total generators, checks the loop against every local flux generator and evolves via a sparse matrix exponential. The charge commutators are below $7\times10^{-16}$ and maximum change from the Chebyshev result on the checked channels is $7.55\times10^{-15}$. This check shares the link matrices with the generator.

Take $G'=H_N+0.13(2J_z^{\rm total})$ in calibrated units. On a singlet this gives the same state. On a superposition of vacuum with one specified magnetic component of the first upper link it changes a transverse vacuum-to-component probe by up to 0.427415. The two clocks, end Casimir and loop differ by less than $5\times10^{-16}$. The additional term is physical when a reference permits orientation readout. Fully rotationally invariant observations cannot see it. [Traces](orientation.csv)

## Coupled evolution

Start on the first upper link with $(|0\rangle\pm i\,\mathrm{Tr}(W)|0\rangle)/\sqrt2$ and all other links in vacuum. The excited component is normalized by Haar orthogonality. Clocks start in plus X, stores in zero. With real trace contacts the two states are conjugates and H is real symmetric. All spectral probabilities coincide. [Chebyshev recurrence](evolution.py) uses an absolute row-sum bound. Both signs evolve without postselection. Times are 0 to 5 in $\hbar/\epsilon$ with spacing 0.25. The check increases polynomial order by ten and halves sampling intervals. Shared samples agree to printed precision. The finite samples give lower bounds on continuous peak response.

| Gradient case | Amplitudes | Peak A | Peak B | Store C | Store D | Far 4J² | Last loop |
|---|---:|---:|---:|---:|---:|---:|---:|
| One square, K=1 | 10,000 | .007639 | .014950 | .010874 | .008176 | .119314 | .071163 |
| One square, K=2 | 614,656 | .011501 | .007205 | .002917 | .003611 | .070063 | .151026 |
| Two squares, K=1 | 1,250,000 | .005004 | .000345 | .007949 | .000218 | .003480 | .004179 |

Peaks are maximum absolute plus-minus differences. The cutoff changes predictions substantially. No converged continuum values can be inferred. At two squares the gradient yields unweighted energy drift 0.00027927 and weighted drift below $1.3\times10^{-14}$. The homogeneous bare drift is below $1.2\times10^{-14}$. The midpoint belongs to the left cut. For $H_L$ the sum on the left, outward power is $2\,\mathrm{Im}\langle H_N\psi|H_L\psi\rangle$ in simulation units. Integrating by Simpson quadrature gives absolute balance errors $1.08\times10^{-6}$ and $6.67\times10^{-8}$ at the two time steps. This computational current uses the Hamiltonian. The switched mechanical control in [exchange.md](exchange.md) accounts for work separately. [Raw records](records.csv) · [Refinement](evolution.log)

## Inverse problem

The [follow-up](inverse.md) varies the imposed weight vector and records local ensemble energies. For each history the reader subtracts the initial row and uses the 20 plus-sign changes, forming a matrix A. No numeric times enter the least squares solve $A_{:,1:}w_{1:}=-A_{:,0}$ with $w_0=1$. This assumes the same calibrated local energy standard at all stations and access to separate ensembles for incompatible observables. The minus-sign history is held out. The wave states were generated with the target weights. This is an identifiability test within the model.

[Independent QR check](scoring.py) finds rank four in each case. The recovered stellar weights are (1, 1.006407, 1.025500, 1.056904, 1.1). Omitting the center raises the held-out residual from below $1.63\times10^{-13}$ to about 0.006. The weakest singular value for the linear profile is 0.000160 versus 1.102 for the strongest. Errors in the design matrix bias ordinary least squares. Some estimates even turn negative at high noise. They are retained.

| Independent Gaussian error in each change | Flat identified | Linear identified | Star identified |
|---:|---:|---:|---:|
| $10^{-7}$ | 4000 | 4000 | 4000 |
| $10^{-5}$ | 3666 | 945 | 674 |
| $10^{-3}$ | 4000 | 0 | 0 |

Each cell uses 4,000 trials. At the highest noise the original estimator always selects flat, including for physically impossible fitted weights. **Exploratory alternative.** With advance knowledge of the three profiles, minimize $\|Aw\|_2/\|w\|_2$ across them. This is the distance to the nearest matrix conserving that profile for independent equal-variance entry errors. It identifies all 12,000 cases at $10^{-5}$ on the same noise draws. At $10^{-3}$ it identifies 1,838 flat, 1,914 linear and 3,670 stellar. This improvement uses a restrictive prior and has no new blind validation. No unknown shape can be discovered by this procedure. [Energy rows](blind.csv) · [Primary estimates](inferred.csv) · [Exploratory confusion counts](comparison.csv)
