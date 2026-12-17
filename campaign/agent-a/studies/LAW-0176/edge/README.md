# Does a Gauss-constrained cut give the gauge contact?

**REFUTED for a direct count.** The extended electric-flux entropy is nonnegative. Adding it to two flat-space polarizations cannot supply the negative gauge contact in the inherited prescription. Two explicit physical states match *every* equal-configuration Wilson moment and the entire electric covariance but give different boundary entropy. Even discarding the positive terms and taking only the determinant with the inherited heat prescription leaves a conflict at one surface mode per area unit.

**CONDITIONAL positive result.** A Gauss-closed pure state gives a positive half log determinant of the surface Laplacian in its broad-flux entropy. On imposing the continuum surface heat prescription, that same determinant contributes exactly −6 units, giving the desired −4 with the two polarization units. The clock and ruler records do not supply that prescription. A signed, renormalized area term is different from the entropy of a finite link register.

## A marked cut on one order

**CONDITIONAL construction.** Take a connected oriented graph G with m vertices, oriented incidence B, and make an order with three ranks. An early event per edge e has two links to the middle events i and j at its ends. Each middle event i has one outgoing link to a single final event. Use a supplied cut separating the final event from the middle rank. Label those m crossing links with a total area $m\ell^2$ for the primary normalization test. This is a marked graph family. The construction does not show typicality in a sprinkling or supply an intrinsic null horizon. If one assigns fewer vertices per area, the positive entropy mismatch remains and the heat-count ceiling tightens.

**VERIFIED finite state.** Each link carries $L^2(U(1))$ with normalized Haar measure and integer flux basis. For each e the early outgoing fluxes are $n_e,-n_e$. Put $q=Bn$ on the final links. Divergence vanishes at all three ranks, including the final one since $\sum_i q_i=0$. Use the single normalized state
$$
|\Psi\rangle=\sum_n \left(\prod_e c_{n_e}\right)|n,-n\rangle |Bn\rangle,\qquad \sum_k|c_k|^2=1.
$$
The corresponding angle wavefunction is a product of Laurent polynomials in the relative two-path holonomies. These are gauge invariant because endpoint rotations cancel. The graph has exactly one independent loop per e. The construction is a quantum state on link registers, not a proof that spacetime path-integral histories factor into simultaneous hardware copies. The global state, access to the marked links, choice of center, coherent preparation and meter are inputs. Neither a Hamiltonian ground state nor preparation and recoil dynamics are claimed.

**VERIFIED entropy.** Split each crossing link isometrically as $|q_i\rangle\mapsto |q_i\rangle_L|q_i\rangle_R$. Tracing the left register yields the diagonal probabilities $P(q)=\sum_{Bn=q}\prod_e|c_{n_e}|^2$. Thus the electric center contributes exactly $H(P)$ nats. Conditional on q the right state is pure. In an algebra excluding that center there is no such term here. No entropy of an independent second preparation is included. Compare [Donnelly](https://arxiv.org/abs/1109.0036). Non-Abelian representation dimensions would add nonnegative terms in the corresponding extended-Hilbert construction. This does not determine the interacting non-Abelian contact.

## A rival invisible to the stated calibration

**VERIFIED witness.** Use ascending polynomial coefficient lists
$$
a=(1,2,1,-2,-1,-2,-1),\qquad b=(1,-2,-2,1,-1,-2,2).
$$
Set $f=z^{-6}a(z)b(z)/\sqrt{228}$ and $g=z^{-6}a(z)z^6 b(1/z)/\sqrt{228}$. For $|z|=1$ their squared moduli agree pointwise. Therefore any experiment diagonal in all link angles, including all Wilson loop products, agrees on every G. Direct integer sums give nearest-loop moment $37/114$, mean $n_e=0$, and $\langle n_e^2\rangle=392/57$ for both. Independence and the same B fix **all** second moments of the link electric fields. This includes the mean energy for any common quadratic electric plus angle-potential Hamiltonian. Mixed, time-separated or higher electric moments are outside this calibration.

| Order | State | P(all q zero) | Entropy in nats | W proxy | W proxy minus target |
|---|---|---:|---:|---:|---:|
| Two-path diamond | f | 0 | 1.68271747 | 12.09630 | 16.09630 |
| Two-path diamond | g | 4/57 | 2.06815844 | 14.40895 | 18.40895 |
| Three linked diamonds on a triangle | f | 10879/164616 | 4.57949002 | 20.31796 | 24.31796 |
| Same triangle | g | 4429/164616 | 5.17634975 | 22.70540 | 26.70540 |

**VERIFIED interpretation.** The [LAW-0173 units](../../LAW-0173/induction.md) give one W per $1/(12\ell^2)$ of area entropy density. The table tests $2+12H(P)/m$ per U(1), adding the candidate boundary record to a supplied polarization proxy. The target is −4. Positive raw entropy misses by at least six W in this test. If one instead uses H as the entire entropy, the mismatch is at least four. This does not bound entropy derivatives with scale-dependent states or after subtracting a counterterm. A fresh binary measurement of zero normal flux on the isolated diamond distinguishes the rivals. In the ideal g state the probability of missing it in N independent trials is $(53/57)^N$. Count unregistered trials separately. No postselection, empirical efficiency or inaccessible joint flux and angle measurement is used.

## From the same state family to a determinant

**VERIFIED fixed-graph asymptotic.** Take $|c_k|^2\propto e^{-k^2/(2\sigma^2)}$. Delete the last row of B to form D. Then $L=BB^T$ and $\det DD^T=\det' L/m$ by the cofactor identity. In the independent output coordinates the allowed integer lattice is full because the columns of a spanning tree have determinant ±1 after row deletion. The continuum flux covariance is $\sigma^2 DD^T$. In nats at fixed connected graph,
$$
H(P)=\frac{m-1}{2}\ln(2\pi e\sigma^2)+\frac12\ln(\det' L/m)+o(1).
$$
Indeed for each integer image y choose an integer lift. Its affine fiber is the minimal-norm real lift $D^T(DD^T)^{-1}y$ plus a translate in the real kernel of the integer cycle lattice. The two terms are orthogonal. The translated lattice Gaussian sum differs from its constant Fourier term by a uniformly exponentially small relative error as σ grows, since every nonzero dual frequency is suppressed by $e^{-2\pi^2\sigma^2|k|^2}$. Hence the y probabilities are a discrete Gaussian in the quadratic form $(DD^T)^{-1}$ up to that relative error. Applying the same Fourier sum and its width derivative in y gives the formula. The error need not be uniform in the graph. The numerical three-vertex path and triangle tests truncate input support at eight widths before normalizing. At σ=1 their entropy residuals to this expression are −2.01e−7 and −2.14e−6 nats. At σ=.5 the triangle residual is −.177. This calculation counts all links in each flux sector, including cycle degeneracies.

**CONDITIONAL regulator step.** Throwing away the first term and retaining the determinant entails a choice. In differential entropy a rescaling of flux coordinates by b shifts the answer by $(m-1)\ln b$. In the compact lattice the charge spacing is fixed. Replacing the dimensionless graph determinant by a continuum determinant of the physical surface Laplacian also costs a normalization. In the inherited [Maxwell replica calculation](../../LAW-0173/replica/README.md), [Donnelly and Wall 2014](https://arxiv.org/abs/1412.1895) and [2015](https://arxiv.org/abs/1506.05792), the surface determinant has sign opposite a scalar partition function. With the prescribed proper-time subtraction, area A and $s_0=\ell^2/(4\pi)$, the candidate local contact is
$$
C=-\frac{\ell^2}{2A}\int_{s_0}^\infty\frac{ds}{s}\operatorname{Tr}' e^{-sL_{\rm phys}}.
$$
Use the continuum plane density $1/(4\pi s)$ for the trace per area. Then $C=-1/2$ exactly and $2+12C=-4$. The boundary heat mode density $\ell^2\operatorname{Tr} e^{-s_0L_{\rm phys}}/A$ is one. The branch zero mode and the cofactor's global $\ln m$ term do not enter this local extensive comparison. This recovers the sign and normalization under the same imported subtraction and spectrum. It does not predict the subtraction by counting links.

## A spectral obstruction at finite resolution

**VERIFIED exploratory inequality after the torus test.** Require at most $A/\ell^2$ positive surface modes, one ordinary positive heat kernel per mode, and the same contact prescription. Let $x_j=e^{-s_0\lambda_j}$ for each positive eigenvalue. Average with weight $\ell^2/A$ and pad missing weight by $x=0$. The boundary count density is $D_0=E x$ and $C=-E f(x)/2$ where $f(x)=E_1(-\ln x)$ is the exponential integral with $f(0)=0$. Since $f'=1/(-\ln x)$ and $f''=1/[x(\ln x)^2]>0$,
$$
C\le -f(D_0)/2 .
$$
Exact contact forces $D_0\le .767407743656$. A density at least .99 forces $C\le -2.01647935$. This is independent of graph geometry. It is a joint test. Neither the one-mode cap nor boundary mode matching follows from a bulk count alone. Different spectral weights, a finer boundary, a contact counterterm or independent resolution can evade it. An Abelian link itself has infinitely many flux eigenstates. The cap counts **spatial Laplacian modes**, not Hilbert dimension.

**VERIFIED numerical test.** Square tori of side 16, 32, 64 in ℓ units use lattice spacing $d=\ell/r$, $r=1,2,4,8$. Eigenvalues are $4[\sin^2(\pi i/n)+\sin^2(\pi j/n)]/d^2$, $n=r$ times the side in units of ℓ. All twelve fail at least one frozen 1% test of boundary density and signed contact. At side 64 and r=1, $D_0=.73638941$, $C=-.53741815$, W=−4.44902. At r=8, $D_0=1.02598988$, $C=-.50528400$, W=−4.06341. Retuning only the boundary time to force unit density in this last example gives $C=-.49263432$. Those finer surfaces use more microscopic sites than the original test. **UNRESOLVED** whether a causal-order dynamics supplies the required high spectrum, measure and vacuum with one bulk calibration.

**VERIFIED replay.** This is an independent internal challenge given B's proposal and previous targets, with no shared numerical gauge solver. [Initial protocol](protocol.md) and [filter refinement](filter.md) are local hashed freezes. [Run](replay.sh) checks [ten Lean reductions](Edge.lean), [six Z3 exclusions and two controls plus exact flux, Arb entropy and numerical heat calculations](edge.py) and [log](edge.log). The limits and Jensen argument are analytical. The optional SEARCH176=1 bash replay.sh repeats the length 2–5 [negative search](search.py) and length 6–7 [search](search.cpp) over integer factor coefficients −2 through 2, leading listed entry positive, last nonzero, omitting reflection symmetric and antisymmetric factors. Length six only showed floating roundoff in the maximum. The main replay checks the winning witness independently and exactly without needing the floating ranking. In development the Jensen script first shadowed an Arb constructor with a solver variable. Restoring the constructor fixed it. No physical case was removed.
