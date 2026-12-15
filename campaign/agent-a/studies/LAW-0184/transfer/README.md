# Which transfer is physically positive?

**Coordinate transfer works under the specified Wilson and face actions. Flat body-diagonal transfer fails even in a free example.** A conjugating spatial seam by itself cannot support one original unit of compact charge. A half-unit link variable repairs Gauss's law, at the price of specifying a different global charge lattice.

This independent physical audit uses the parent's mass and action, [its own design](design.md), and a [later diagonal challenge](diagonal.md) requested after [Agent B's review](https://github.com/prabhatg/no-time-physics/pull/402). No Monte Carlo histories enter. The production seam uses the half-unit choice below. Our algebra and numerical evaluator were developed independently of the production Pfaffian code.

## One axis of the reconstructed complex

Use finite spatial volume, normalized Haar measure and no chemical potential. Let the compact link variable be $U=e^{iφ}$ and write

$$
a=8\operatorname{asinh}(x/2),\qquad
W_x(φ)=\frac{1}{2(\cosh a-\cos φ)}
=\frac{1}{2\sinh a}\sum_{j\in\mathbb Z}e^{-a|j|} e^{ijφ}.
$$

Summing two geometric series gives this identity. In temporal gauge, every temporal face compares one spatial bond between neighboring slices. This remains true across a spatial charge-conjugating seam since the conjugate of a unit time link is one. Thus the electric kernel S is a product of convolutions with strictly positive Fourier eigenvalues at x>0. It is injective even though eigenvalues accumulate at zero. Spatial faces enter as a positive, bounded, invertible multiplication by the square root of their weight on each side. We adapt the factorization in [Lüscher, DESY 76/54, Eqs. 13 and 17–23](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf). That paper treats Wilson SU(N). The seam and this logarithmic face need the checks given here.

### One Dirac field, including the spatial C* seam

Use the two real color components of the Dirac field, the sum and the difference divided by i of the field and its charge conjugate, with factors $1/\sqrt 2$. A link acts by a two-dimensional rotation through $qφ$, composed at a seam with the reflection diag(1,−1) exchanging the original and conjugate charges. In this basis the spatial forward transporters $R_i$ including translations are real orthogonal. Choose temporal spin matrix diag(I,−I), off-diagonal spatial spin blocks $s_i=I,iσ_1,iσ_3$ above and their adjoints below, and charge conjugation matrix $C=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)$. The Majorana form is $ξ^T CDξ/2$. Keep both real colors in this single Pfaffian, with the orientation normalized at zero hopping. They do not represent two independent Dirac species.

Set $κ=1/[2(4+m)]=5/41$ for m=.1. At each slice define

$$
B=I-κ\sum_i(R_i+R_i^T),\qquad
W=κ\sum_i s_i\otimes(R_i-R_i^T).
$$

The identity on spin in B is implicit. Orthogonality gives $B\ge(1-6κ)I=11 I/41$, and $W^T=-W$. Here W is a fermion matrix, distinct from the face weight. In temporal gauge D has slice blocks $\left(\begin{smallmatrix}B&W\\-W^†&B\end{smallmatrix}\right)$ and hops −2κ on the lower forward and upper backward components. With $ξ=(χ,-\bar χ)$ the action includes $\barχ_t^T B_t χ_t-2κ\barχ_{t+1}^Tχ_t$ and the two pairing terms $-(χ_t^T W_t^† χ_t+\barχ_t^T W_t \barχ_t)/2$. Antiperiodic temporal closure gives the ordinary thermal trace.

Apply $B^{-1/2}$ to both Grassmann variables. The Jacobian is det B. Define $F=\sqrt{2κ} B^{-1/2}$, $A=B^{-1/2} W B^{-1/2}$, $Y=\exp(\sum_{i<j} A_{ij}c_i^†c_j^†)$ and $Γ$ the exterior-algebra lift. The coherent-state kernel between consecutive slices is

$$
M(U') M(U)^†,\qquad M(U)=\sqrt{\det B}\ YΓ(F).
$$

Indeed the creation and annihilation exponentials supply the two pairing factors and $Γ(F' F)$ supplies the cross-slice exponential. The coherent-state measure supplies the identity term. All three factors in M are bounded and invertible on a fixed finite lattice. Including the positive spatial multiplier G, the full transfer has the form $(GM)(S\otimes I)(GM)^†$. Its quadratic form is strictly positive on any nonzero vector. The pairing and exterior lifts transform covariantly under time-independent site rotations. With C* the endpoint rotation is conjugated across the seam. Integrating time links imposes the Haar projector on the invariant Hilbert space, which preserves strict positivity on that space. No strictly positive lower spectral gap is implied.

The Pfaffian sign is a separate issue. The Hermitian part of the full Wilson matrix on the real color representation is bounded below by $1-8κ=1/41$ from the four orthogonal shifts, including any gauge holonomy. Gamma-five Hermiticity pairs nonreal eigenvalues. The determinant stays positive continuously from zero hopping. The normalized Pfaffian squared equals this determinant, hence its sign is fixed. A standalone determinant test cannot prove transfer positivity.

[Direct numerical check](check.log) on one spatial cell, time lengths 1 through 4 and nonconstant link histories compares the normalized skew Pfaffian against a 16-state Fock trace to absolute error below $10^{-10}$ in all eight periodic and C* cases. It also checks positivity of sampled block kernels. This tests signs, ordering and square roots. The general finite-volume argument above supplies the extension.

One can perform this construction along **any chosen coordinate**, rotating boundary conditions and spin structures with it. A fixed C* spatial seam or thermal preparation distinguishes axes. Interpreting a former spatial seam as a temporal twist would insert a conjugation in the trace. The bulk statement does not assert positivity of that twisted density matrix.

### Counterexample to a sampling argument

Swap the face factor for its reciprocal. Its first normalized Fourier coefficient is $-1/(2\cosh a)$ despite positive values of the function. On a periodic spatial circle of three links a gauge-invariant closed unit flux line has negative eigenvalue for S, −.09598 at .10652. Invertible, gauge-covariant factors cannot remove the negative direction, by applying their inverse adjoints to this physical state. A symmetric two-state Markov chain with diagonal probability 1/4 and off-diagonal 3/4 also satisfies detailed balance and has eigenvalue −1/2. Neither detailed balance of a sampler nor positivity of the sampled weight suffices.

A positive self-adjoint one-step operator gives nonnegative reflected norms for time-local physical insertions by cutting a trace into two adjoint halves. This is the relevant reflection-positivity statement. Writing $H=-\log(T/\|T\|)/a_t$ then gives a reversible unitary evolution for real durations. Monte Carlo transitions, microscopic time-reversal symmetry and the establishment of a record arrow are separate questions.

## Body-diagonal challenge

In the earlier four-chain order take flat slices $n=\sum x_i$. Use slice coordinates $(x_1,x_2,x_3)$ and momenta $q=(q_1,q_2,q_3)$. For a nearest-neighbor scalar at zero background choose $p_i=s+q_i$ for i=1,2,3 and $p_4=s$. The inverse covariance is $M-2\Re(e^{is}h)$ with $M=8+m^2$ and $h=1+\sum e^{iq_i}$. Fourier integration gives the positive-lag moments in this chart,

$$
C_n(q)=\frac{e^{-n E-in\arg h}}{\sqrt{M^2-4|h|^2}},\qquad
\cosh E=M/(2|h|).
$$

Work away from the massless zero mode and $h=0$. Advancing by the pure body stride $(1,1,1,1)$ also shifts the first three coordinates by one. The correct ratio is $z=e^{-4E}\exp[i(\sum q_i-4\arg h)]$. Dropping the Bloch phase for the shift would test a different direction.

For $q=(π,0,0)$, $m=0$, $z=-(2-\sqrt3)^4=-.005154776$. It is still negative at m=.1. For $q=(π/2,0,0)$ the phase is $(24+7i)/25$. An integer tangential shift can multiply this only by a fourth root of unity and cannot make it real. A momentum-dependent phase can remove $\arg h$ in the free scalar. This redefinition cannot be a translation, since the required compensator at $π/2$ squared differs from the one at π. It does not compose as a character on products of fields. Even blocking a fixed number of strides fails in the infinite grid because the residual phase varies continuously near zero with nonzero cubic term.

**Gauge-invariant test.** Use the linearized Maxwell field. For $d_{ij}=e_i-e_j$ take a two-link leg from x along i and back along j. Take the difference between the paths $d_{14},d_{23}$ and $d_{23},d_{14}$ to form a closed eight-link current spanning slices n and n+1. Its Fourier components are $(1-u,w-1,-(w-1)u,-(1-u)w)$ with $w=e^{i(p_1-p_4)}$, $u=e^{i(p_2-p_3)}$. Its contraction with the forward gradient vanishes. For $q=(q_1,0,0)$ its squared magnitude is $2|e^{iq_1}-1|^2$, independent of s. The free projected loop thus has the same negative ratio at π, confirmed in three gauges by [direct sums](diagonal.log).

The finite thickness of this loop is immaterial. Even a cross correlation between finite-norm source and sink states with positive contraction transfer would have a finite signed or complex moment measure supported on [0,1]. A nonzero geometric sequence with ratio $z<0$ cannot have one. Pairing the measure with $(1-λ)^N$ would give an exponentially growing result proportional to $(1-z)^N$ despite the polynomial being bounded by one on the support. One may start at separated strides to remove contact terms. This argument assumes that the insertions are propagated by the proposed stride operator, without an additional momentum-dependent unitary at each step.

**Scope.** The residual phase is $q_1^3/16+O(q_1^5)$ for this ray. The free massless decay rate per unit Euclidean diagonal distance is $2E$, with $2E/(\sqrt3|q_1|/2)\to1$. The leading free continuum dispersion can therefore agree with the coordinate reading while the exact lattice transfer fails. Neither the complex reflected kernel nor the leading Euclidean slope implements a tetrahedral causal cone. This counterexample concerns the free lattice and Gaussian photon. It refutes a symmetry-only inference, without deciding diagonal positivity at each nonzero coupling.

## Which charge fits in a closed box?

On an ordinary periodic spatial lattice the sum of all Gauss equations gives zero total charge. With C* in one direction an oriented seam flux j contributes j at both ends. Thus $Q=2\sum_{\rm seam}j$ in integer link units. A single original charge one is still excluded. For Q=2 use a line of unit flux winding from a site to its conjugate image. Its two equal endpoint contributions supply the charge. For a point source the sum of flux over each parallel transverse cut is one after positioning the source at the origin. At least L odd links are needed for a winding in a side-L box.

In the half-unit completion, the physical carrier couples to $U^2$. The conjugating winding line transforms with two units at its base, so its inverse can dress a carrier. The physical unit has become Q=2 in link units. Global charge conjugation distinguishes channels and mixes charge signs. Total charge modulo two in **physical units** is the surviving label when only even link charges occur and seam crossing reverses one physical charge. Finite-size and momentum sectors must be matched with care. See [Lucini et al., Sec. 6](https://arxiv.org/pdf/1509.01636#page=20) for the compact charge normalization. Here the face kernel and its bare matching differ from their Wilson plaquette.

Define $β_x=1/(\cosh(8\operatorname{asinh}(x/2))-1)$. With physical plaquette angle $θ=2φ$, choose $β_y=4β_x$ in the half-link kernel $W_y(φ)$. This gives y=.053542115 and .03346975 for the two input x values. It matches the weak Hessian only. The superficially simpler $W_x(2φ)$ by itself has no odd Fourier coefficients. Its electric propagation kills the proposed line.

### A competing completion

Consider the following pair of positive weights, with $0<δ\le1/4$,

$$
W_z(2φ) [1+u\cos φ+v\cos3φ],\qquad
β_z=β_x-δ/4,
$$

taking either $u=δ/(1-δ),v=0$ or $u=0,v=δ/(9-δ)$. The added physical curvature is $(u+9v)/[4(1+u+v)]=δ/4$. The two choices have identical Hessians and identical normalized even temporal characters $λ_{2j}=r^{|j|}$ with $r=\exp[-8\operatorname{asinh}(z/2)]$. Every odd coefficient is positive by convolution. At δ=1/4, $λ_1=(1+r)/6$ or $(r+r^2)/70$. These competitors share the weak calibration with the production kernel. They share all even characters **with each other**.

| x | Half-unit kernel | cos φ choice | cos 3φ choice |
|---|---:|---:|---:|
| .10652 | .85657 | 5.15811 | 16.69342 |
| .0668 | .53549 | 4.89369 | 15.79043 |

Values are $-4\log λ_1$, the prepared four-link unit winding suppression in the bare electric step. They are neither pole masses nor energies of the full dressed transfer. For example the third harmonic can be less suppressed than the first. The discriminator is a winding-sensitive probe in addition to neutral force calibration.

For a neutral observable built exclusively from even link powers, average over independent link sign flips. The Wilson sea using $U^2$ and the even base face are unchanged. In the product expansion only subsets of odd plaquette factors meeting every bond an even number of times survive. These are closed surfaces modulo two also across the conjugating seam. On a periodic hypercubic grid with sides at least four the smallest nonempty such set has six faces. A selected square requires at least four distinct neighbors, one on each edge. Opposite-edge neighbors share no bond, so five faces cannot exhaust even one neighbor's other three edges. The boundary of an elementary cube attains six. In finite volume, differences between the two completions on these even probes can therefore begin only at order $δ^6$ or higher. This is a local expansion near zero with no uniform error claim for growing volumes. A line along a noncontractible cycle has a different parity test.

## Records and scope

A uniformly selected axis costs $\ln4=1.386294$ nats to store losslessly on average, or $\ln8=2.079442$ if a sign is also retained. For a degenerate memory reset in a cyclic isothermal apparatus with no accessible correlated copy, entropy balance requires at least this much bath entropy in units of the Boltzmann constant. The minimum heat is that number times $k_B T_{bath}$. It applies per independent choice. Fixing the axis once entails no such repeated cost. With a retained classical side record use conditional entropy and account for that memory separately. A symmetric transfer supplies no ready reservoir, free preparation or irreversible arrow.

Coordinate time uses a chosen direction and $a_t$. Diagonal rank counts increase monotonically in the four-chain order but do not realize the required one-step quantum dynamics. Length uses reconstructed links plus a conversion scale and, for the tilted comparison, an explicit Euclidean reference. A fundamental metric with these same statistics remains possible.

Run `bash replay.sh` with the parent dependencies and Lean 4.19. [Lean](Positive.lean) checks abstract pairing and projection implications in an integer-valued example class, charge parity for arbitrary signed edge lists, the Wilson margin, curvature identity and reduced counterexamples. [Z3](algebra.log) checks 31 exclusions and 10 witnesses. The first direct L=4 odd-link minimization timed out. The final version supplies separately proved cut and parity lemmas, and a straight-line construction at the attainable bound. Two additional [Z3 checks](diagonal.log) reject the shift repairs. Numerical checks use synthetic small systems. The operator construction, continuum limits and entropy argument are outside the formal proofs.
