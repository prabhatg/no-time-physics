# A finite-strength exception and the cost of filling space

In [bulk QED](../bulk/README.md) both velocities run. In this alternative the photon has a bulk Maxwell term and matter moves on a plane. Can a finite long-range interaction survive as their velocities meet? At zero mass and infinite scale separation, the **single-plane answer is yes within the following flow**. Repeating that plane at finite density spoils the argument. This is a change of microscopic content. Widening a Wilson film also adds normal hopping and does not implement this restriction automatically.

## Law and approximation

In units of the vacuum photon speed, take bulk Euclidean K F²/4, and on each plane one parity-paired four-component Dirac action with operator γ₀D₀+vγᵢDᵢ+m, i=1,2. Unit charge, no interplane hopping, no explicit current contact term. Use G=4πK, with 54.93 borrowed from the compact twist and 53.55 and 137.036 as checks. The cutoff is one. These choices test a mechanism. A physical calibration would require matching at a common momentum including local counterterms.

Take bulk photon momentum parallel to the sheet of Euclidean magnitude Q and write t=q₀/Q, d=t²+v²(1−t²). For a massless sheet the current polarization is transverse. Rescale the spatial loop momenta by v, include the two velocity vertices and the Jacobian v⁻². The unit-speed four-component loop is (Q/π) times the integral of √[x(1−x)] from 0 to 1 multiplying the transverse projector, after gauge-invariant subtraction. The two eigenvalues are Q√d/8 and Q/(8√d) for spatial-transverse and complementary transverse polarizations. At static momentum the second gives the density response. For finite mass the massless calculation is stopped at ℓ=ln(1/m), a sharp decoupling approximation. The massive low-momentum kernel is different.

For separation H, Fourier transform exp(−QH|j|)/(2KQ) in the plane index j. The result is sinh(QH)/(2KQ[cosh(QH)−cos θ]). Add the polarization to its inverse and average back over θ. Using the mean of 1/(a−cos θ) for a>1 gives the same-plane propagator

$$
D(z)=\frac{1}{2KQ\sqrt{1+2\kappa C z+\kappa^2 z^2}},
\quad \kappa=1/(16K),\quad C=\coth(QH),\quad z=\sqrt d\;\text{or}\;1/\sqrt d.
$$

The isolated plane has C=1. Retain this bubble sum in a single exchange shell, using the same running v on every sheet. This is a specified truncation, motivated by a large-flavor organization but evaluated at one species. Vertex corrections and feedback of other operators could matter. In particular, the vacuum speed sets units and remains the exterior characteristic for a single plane. For an infinite stack it is only the microscopic Maxwell reference. A collective branch of the material can have a different speed.

## Project the exchange diagram

With x=(t,v√(1−t²),0), polarization vertex a=(e₀,ve₁,ve₂), the Dirac numerator differentiated along the external momentum gives the diagonal of

$$
(2aa^T-a^2 I)(I/d-2xx^T/d^2).
$$

Take the first entry minus the mean of the two spatial entries. For e=(0,0,1) and e=(√(1−t²),−t,0) this gives v²/d² times t²−2v²(1−t²) and 1 respectively. The gauge direction a=x cancels. The shell measure with the factor 1/(2KQ) gives 1/(4π²K). Substituting u=t/√d, z=v/√[1+(v²−1)u²] gives

$$
\frac{d\ln v}{d\ell}=\frac{1}{\pi G}\int_0^1
[F(1/z)+(3u^2-2)F(z)]\,du,
\qquad F(z)=z(1+2\kappa C z+\kappa^2 z^2)^{-1/2},\quad Q=e^{-\ell}.
$$

[Two quadratures and tensor checks](flow.py) compare the contraction and transformed integral. The independent color reviewer also derived the polarization weights by projecting the vertices in the fermion frame. The superluminal side is a Euclidean sign check only. Radiation into bulk modes may invalidate a stable charged excitation there.

## Sign and total amount of attraction

Split the integrand into F(1/z)−F(z) and (3u²−1)F(z). The integral of the latter equals the integral of (u−u³)F′(z)z′(u). The derivative F′ has positive numerator 1+κCz and denominator (1+2κCz+κ²z²) to the power 3/2. For v<1 the first difference is positive and z increases. Both signs reverse for v>1. The linear coefficient around unity is −8F′(1)/(5πG).

* **One plane.** C=1 gives an autonomous flow. Monotonicity and the unique zero force convergence in the massless limit. The static inverse strength in the convention of a 1/r potential is 4π(K+1/(16v)), finite even at equality. At equality the projected transverse response is a branch cut, with Euclidean kernel 1/[(2K+1/8)√(s²+q²)] and causal inverse J₀(qt)/(2K+1/8) for t>0. This follows by the Laplace transform, checked numerically in [static.log](static.log). Positive weight above q follows also from the integral over normal momenta. This projection has no isolated photon residue.
* **Infinite array.** On the closed interval between the initial and vacuum speeds, all z and reciprocals are bounded away from zero. F′≤1/√(2κCz). Both |1/z−z| and |z′| are bounded by constants times |v−1| there. Thus the fractional decay rate of |v−1| is bounded by a constant times √tanh(QH), integrable in ℓ for any fixed finite H. Integration of the logarithm gives a strictly positive residual for every initial split. Static D on a plane crosses to a q^(−1/2) singularity and the long-range 1/r coefficient vanishes. This does not exclude a shared *medium* dispersion or apply to a finite number of layers. The infrared and dilution limits are nonuniform.

[Results](flow.log) at initial v=1/1.24, treating the earlier spectral ratio as a hypothetical bare speed. A decade of running corresponds to m=.1. The tenfold criterion is 1/v−1=.024.

| G | Single plane v after one decade | Single plane ℓ for tenfold | Stack H=8 v at ℓ=100 | H=32 |
|---|---:|---:|---:|---:|
|53.55|.81016|237.44|.81621|.81835|
|54.93|.81007|243.38|.81601|.81810|
|137.036|.80794|597.01|.81094|.81181|

## A boundary rival that static work cannot distinguish

Remove the conductors. As a Gaussian charge-conjugating control impose A(x+W)=−A(x) in the normal direction, with an opposite image of the sheet current. For in-plane lattice momentum d=4Σ sin²(kᵢ/2), set λ=2 asinh(√d/2). Summing the alternating images gives tanh(Wλ/2)/(2 sinh λ), with limit W/4 at d=0. This equals the grounded Dirichlet inverse at the exact center of a film of width W. The twist removes the normal zero mode. The equality applies to centered static sources only. The compact theory would require a consistent charge-conjugating fermion seam, allowed charge sectors and dressing. We have not simulated that theory.

In the infinite-normal limit drop the tanh. At parallel side 1024 the unit lattice static drops times 4πr(r+1) are 1.053, 1.011, 1.003 and 1.001 at r=4,8,16,32. W=8 gives .848, .398, .046, .00025. [Numerical checks](static.py) include side 512, discrete twisted sums and independent Dirichlet solves. The parallel zero mode cancels from differences. To distinguish the boundaries use an off-center probe, which changes the wall kernel and leaves the translation-invariant twisted self kernel fixed. These wall-free results are Gaussian controls.

## Which symmetry would suffice?

Four identical chains with the product order have four chains of join-irreducible elements. An automorphism can only permute them, and their joins determine every element. Even a homogeneous, permutation-invariant count therefore permits a scalar kinetic term Σpᵢ²+λΣᵢ<ⱼ(pᵢ−pⱼ)². A positive λ weights differences between sibling records of one event. The eigenvalues are 1 on the body diagonal and 1+4λ on orthogonal directions. Different species can choose different λ. This positive form challenges the order argument, without asserting a positive transfer along a coordinate axis.

**A conditional repair.** Require a stationary reversible transfer along just one coordinate, on the complete set of real scalar probes, with the other three coordinates held fixed under reflection. Detailed balance swaps the probes and stationarity relates that swap to reversing the lag. The two-point function is even in this coordinate alone. Permutations conjugate this flip into all four flips. An analytic scalar inverse with unbroken symmetries then has one quadratic coefficient. Covariant spin and gauge extensions require corresponding reflection actions and a state preserving them. With such a common signed-permutation law and a scalar Dirac kinetic multiplet, the leading Maxwell and Dirac terms share a speed, independent of their normalizations. Neither the order nor an arbitrary arrow of records supplies detailed balance. Plate selection breaks the permutation hypothesis. Measure the odd cross-axis correlator after reversing one axis, using each species and the same boundary.

[Lean](Bridge.lean) checks the reversibility implication, conjugation, sibling identity, mixed-term exclusion, cleared rational identities, finite-step positivity and separated response bands. [Z3](guards.py) checks polynomial signs and rivals. The finite-step lemma alone gives no uniform lower bound at infinite depth. The continuum limits, spectral assumptions and integrations use the arguments above. External benchmarks include [Giuliani, Mastropietro and Porta](https://arxiv.org/abs/1107.4741), [Teber](https://arxiv.org/abs/1204.5664) and [Dudal et al.](https://arxiv.org/abs/1808.04709). Our array, approximations and numerical cutoffs have their own scope.
