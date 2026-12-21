# Can the order generate both the band and its source?

[Prediction](protocol.md) · [Previous field](../LAW-0388/cone.md) · [Exact and numerical tests](source.py) · [Output](source.log) · [Formal scope](theorems.md)

## 1. A concrete record mechanism

Use comparable events to transmit a real vector field at every site of a finite internal graph. For a source J and the same unit coupling vector c at each end, let
$$ U=D_\rho(cJ-MU/L^2),\quad \phi=c^\dagger U.$$
Here $D_\rho$ is the retarded empty-interval matrix with entry $1/(2\pi\sqrt{6\rho})$ on links, including the integration weight, as in [Johnston](https://arxiv.org/abs/0806.3083). A conjugate scalar normalization below restores unit infrared residue. A common causal link law transports every component. Independent record labels, phases and a consistent identification of graph sites at different events are additional resources. The [0388 proof](../LAW-0388/cone.md) applies to bounded M on a fixed diamond with two smeared probes. Exact conditional deletion at fixed base was given up. Nothing here restores it.

**Construction from mergers.** Require a history of balanced b-way merging records of depth D. A fresh terminal record at the leaves is level 0. The oldest common root is level D. The order on this tree determines the index by graph distance from the leaf layer and b by child multiplicity. Take equal inertias and identical springs on all edges. Divide the graph Laplacian by b, an overall normalization absorbable in L. Let $N_j=b^{D-j}$ and use a common amplitude $f_j$ per record at a given level. The normalized amplitude is $v_j=\sqrt{N_j}f_j$. Then
$$ \frac1b\sum_{\rm edges}|f_p-f_c|^2
 =\sum_{j=0}^{D-1} \frac{N_j}b|f_{j+1}-f_j|^2
 =\sum_{j=0}^{D-1}|v_{j+1}-v_j/\sqrt b|^2 .$$
Equal-level vectors form an invariant subspace because every vertex of the same generation has the same incident multiplicities. A leaf-uniform drive and conjugate leaf-uniform readout excite this subspace exactly. This derives the Jacobi matrix $M=Q^\dagger Q$, $(Qv)_j=v_{j+1}-a v_j$, **conditional on** $a=b^{-1/2}$ from the merger tree. The energy is nonnegative and $v_j=a^j$ is the free-end zero mode. The discrete calculation verifies the full incidence action for b=2,3,4,5, without enforcing radial evolution by hand.

For b=4 the old ratio is recovered. The multiplicity has replaced the numerical ratio. Neither conservation nor a four-dimensional spacetime forces four children. A binary tree gives $a=1/\sqrt2$ and continuum weight one. A ternary tree gives weight 1/2. They use exactly the same transport and normalized massless exchange. Reversing the orientation and driving a single root changes the geometric zero-mode normalization. One must take finite trees with the leaf port before the large-depth limit. For context see [balanced-tree spectral theory](https://www.sciencedirect.com/science/article/pii/S0024379505000509) and [clockwork](https://arxiv.org/abs/1610.07962). The contribution here is a source-cost and identifiability test for the specific causal response.

**What a Poisson order can supply.** Within a prepared sequence of exchangeable pairs of independent equal-volume intervals, compare predecessor counts and discard ties. Independence and exchangeability give independent fair signs conditional on success. Two successive bits are 00 with probability 1/4. Count consecutive successes before the first failure to generate $P(j)=(3/4)4^{-j}$. More generally k bits give $a^2=2^{-k}$. This demonstrates an encoding using order counts, conditional on the preparation. An equal-law pairing procedure, blocking convention, boundary and storage are rules imposed on the counts. A tie costs a further preparation. The same records admit k=1 or 3. Counts of levels are classical frequencies and do not by themselves supply coherent fields.

Equivalently use a reversible nearest-neighbor walk with upward rate u, downward rate d and reflection at zero. Detailed balance gives $\pi_{j+1}/\pi_j=u/d<1$. Conjugate its positive Dirichlet form $\sum\pi_j u|f_{j+1}-f_j|^2$ by $v_j=\sqrt{\pi_j} f_j$ and divide by d. This gives precisely Q above with $a=\sqrt{u/d}$. The invariant probability current vanishes for every such choice. Promoting this form to a relativistic mass operator is another assumption. It does not follow from stochastic detailed balance. Arbitrary order-only algorithms can encode constants. The defensible conclusion is nonselection by these constraints, not an impossibility for every possible law.

## 2. Two sharp lower bounds on the extra record

**Boundary support.** On a connected equal-inertia tree with N vertices, the zero eigenvector is constant. A port c with nonzero overlap has total spectral weight after unit-residue normalization
$$ S=\frac{N\|c\|^2}{|\sum_i c_i|^2}\ge\frac{N}{m} $$
if supported on m vertices. Equality requires identical complex amplitudes on the support. For the desired free truncation $S_D=N/b^D$. Consequently at least $b^D$ sites must be addressed. If confined to leaves, every leaf must participate with the same phase and strength. A single leaf gives S=N. Uniform coupling to **all** vertices gives S=1 and zero massive signal. In particular, universal coupling to a conserved equal sum of the internal coordinates cannot generate the target. A source must distinguish boundary from bulk, for example by a leaf predicate computed from a given tree. Equal charge per macroscopic mass at that boundary is a further assumption. There is no automatic scalar coupling to gravity.

**Dimension of a linear realization.** For a frequency-independent Hermitian M and unit port $e_0$ write $\mu_k=\langle e_0,M^k e_0\rangle$. The n by n matrix $H_{ij}=\mu_{i+j}$, $0\le i,j<n$, is the Gram matrix of the Krylov vectors. Their jth column first reaches row j with coefficient $(-a)^j$. Thus
$$ \det H_n=a^{n(n-1)}>0.$$
The unit-IR convention multiplies this by $(1-a^2)^{-n}$. No realization of dimension below n can reproduce those moments through degree $2n-2$. The n-site free chain saturates the raw moment bound since a changed terminal diagonal first contributes after $2n-1$ steps. Its infrared residue differs before renormalization. An exact band needs unbounded cyclic state dimension or an effective memory kernel carrying that information. This is a sharp linear-state bound, not a bound in classical bits for general nonlinear dynamics.

For n=D+1 the nonzero eigenvalues are $s_k=1+a^2-2a\cos(k\pi/n)$, $1\le k<n$, by diagonalizing the Toeplitz matrix $QQ^\dagger$. Project its normalized sine vectors back with $Q^\dagger/\sqrt{s_k}$. The raw leaf weights are $2a^2\sin^2(k\pi/n)/(ns_k)$ and the zero weight is $(1-a^2)/(1-a^{2n})$. Divide all by the latter. The limit is [the 0388 band](../LAW-0388/cone.md) with total massive weight $1/(b-1)$. At n=8, b=4 the potential error at R=6 is about $4.91\times10^{-6}$ but the impulse error at time 40 is .1243. That port requires 16,384 leaves in this realization. A 24-site chain approximates that impulse very well at time 40 and still beats at sufficiently late times. Static accuracy cannot establish a continuum.

## 3. Conserved emission, absorption and recoil

In the continuum take canonical real multiplet fields with quadratic mass energy $U^\dagger M U/(2L^2)$ and two complex matter fields $\psi_e,\psi_g$ of masses E and G (E>G) and equal charge. Use the Hermitian interaction
$$ {\cal L}_{\rm int}=-g\,\phi(\psi_g^\dagger\psi_e+\psi_e^\dagger\psi_g),\qquad \phi=c^\dagger U $$
for a real normalized port. Both endpoints use this same operator. The diagonal phase symmetry conserves $j^\mu=i\sum_{i=e,g}\psi_i^\dagger\overleftrightarrow{\partial^\mu}\psi_i$ for neutral U. The real cross terms cancel in its divergence. Translation symmetry conserves total stress including interactions. The transition bilinear is a scalar source, not itself the conserved charge. Each normal mode couples by the same overlap on emission and its conjugate on absorption. These are conservation laws of a supplied action in the limit. A generic fixed random order has no continuous translation symmetry. A positive measured kernel alone does not provide a microscopic recoil law.

In units with c=1 an excited particle at rest emitting a mode of mass m has
$$ \omega_e=(E^2-G^2+m^2)/(2E),\quad k=\sqrt{\omega_e^2-m^2},\quad
T_{\rm recoil}=E-\omega_e-G.$$
The emitter finishes at momentum −k. A ground-state receiver initially at −k absorbs exactly, reaching excited rest. Initial total energy $E+\sqrt{G^2+k^2}$ equals final total energy with the two states exchanged. Two initially stationary identical ends instead have an energy mismatch
$$ \omega_a-\omega_e={(E+G)((E-G)^2-m^2)\over2EG}>0,\quad
\omega_a=(E^2-G^2-m^2)/(2G).$$
Equality at threshold has zero momentum. With E=12,G=10,m=1 the emitted energy is 1.875, recoil .125 and detuning .275. Preparing the exact reverse receiver for an unknown mass would supply the answer. A real receiver needs a measured momentum distribution, linewidth or support that takes recoil. Absolute rates need occupations, flux and g. The field kinematics do not select a.

## 4. Finite random orders and the cubic

At fixed size a strictly triangular update with finite polynomial values and no instantaneous feedback has a unique retarded result by forward substitution. It need not have uniform norm bounds. With $d=\|D_\rho\|_\infty$, $K=\|M/L^2\|_\infty$, a scalar quadratic feedback coefficient g at the boundary and drive bounded by J, the radius-B ball is invariant if $d(J+KB+|g|B^2)\le B$. If $d(K+2|g|B)<1$ it is a contraction. This is realization dependent.

**Stronger failure.** In a total order only consecutive events link. For fixed link multiplier h the unsaturated update after a boundary impulse is $U_{i+1}=-h(MU_i/L^2+g e_0 U_{i0}^2)$. Let $x=|U_{i0}|$. If $\|U_i\|_\infty\le2x$, $|g|x\ge6K$ and $h|g|x\ge3$, then the next boundary magnitude is at least $2h|g|x^2/3\ge2x$. The remaining components are at most $2hKx$. Induction gives double-exponential growth. [A finite witness](source.log) uses h=1, g=4, K≤2.25 and initial x=4.

For any nonzero prescribed fixed-sign drive on an early open patch, with a later drive-free interval, choose a finite number P of mutually spacelike small launch balls there, all preceding one receiver. Require one point in each, one in the receiver and one in each of n later ordered balls of radius proportional to 1/n, no other points in the bounded diamond. The first receiver sees at least $hP J_{\min}$ with a fixed sign, enough to reach threshold for fixed P. The Poisson cost is at worst $\exp[-C n\log n]$ for large n, overwhelmed by the growth. Thus all positive moments of the maximum diverge for this explicit driven feedback ensemble at fixed density, even though each finite evaluation terminates. This counterexample assumes unrestricted external preparation energy, a cubic with no bounding potential and no source depletion. It does not extend automatically to the two-body action. A saturating or finite-energy evolution is a concrete next requirement.

For a separate perturbative boundary self-cubic the two-body cut is positive and has a measurable opening below the rival poles. See [measurement test](measurements.md). A positive perturbative cut does not imply the nonlinear bound just tested.
