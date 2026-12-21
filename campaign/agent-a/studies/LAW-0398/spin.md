# Interacting ring · An identifiable fit can select the wrong density

At J₂/J₁=.20 the interval fit has a unique minimum in the stated operator basis. **Every optimum shifts the conventional local energy density.** The shifts transfer usefully to a longer interval. The conventional generator is only an approximation to the true entanglement Hamiltonian, so optimizing its local terms need not recover a microscopic coupling. A separate equal-loss adversary below matches all three scalar loss reports at N=20.

## Observable, family and cut

Keep the [LAW-0397](../LAW-0397/rings.md) antiferromagnetic spin-half ring. With Dᵢⱼ=Sᵢ·Sⱼ, set

    h_j = (D_{j−1,j}+D_{j,j+1})/2 + .20 D_{j−1,j+1}
    A_j = aL D_{j−1,j} + aR D_{j,j+1} + a2 D_{j−1,j+1} + aχ S_{j−1}·(S_j × S_{j+1})
    h′_j = h_j + A_j − A_{j−1}.

Total H is unchanged. The three-site A family is complete modulo scalars among translation-covariant, SU(2)-invariant Hermitian operators on that exact anchor. Three spin halves decompose into one spin-3/2 and two spin-1/2 copies. The commutant has Hermitian dimension 1²+2²=5. The displayed four terms and identity are independent by their distinct Pauli strings. More sites and symmetry-breaking operators are outside this claim.

For an interval of L sites at j=0,…,L−1 on N sites put α=π/N, w(x)=sin(αx) sin(α(L−x))/(α sin(αL)), w_j=w(j+1/2), zero outside. Expand the entire weighted sum into Pauli strings before discarding terms crossing the cut, which is the normalized trace over the exterior here. The change of the weighted sum is Σ_j (w_j−w_{j+1})A_j with the same truncation. In particular, if d_j=w_j−w_{j+1}, bond (i,i+1) gains aL d_{i+1}+aR d_i and bond (i,i+2) gains a2 d_{i+1}. Discarding a whole A_j just because its three-site envelope crosses the cut would change the observable.

The baseline θ₀ multiplies the site density. The midpoint control places each bond at its own geometric midpoint, as in 0397. The controls agree for affine weights away from the boundary. The rate includes the velocity in exchange and site units. There is no assumption that the interacting chain at positive J₂ has the Heisenberg velocity.

## Why the minimum is unique

Write O for the five truncated weighted operators, starting with the baseline and followed by the four difference columns. Use x=(θ,θaL,θaR,θa2,θaχ), θ>0, K=x·O, σ=exp(−K)/Z. The objective and gradient are

    D(ρ‖σ) = x·⟨O⟩ρ + ln Z − S(ρ)
    ∇D = ⟨O⟩ρ − ⟨O⟩σ.

The target ρ is the interval reduction of the full exact-diagonalization ground-state vector. The Gibbs Hessian is the Kubo–Mori covariance, strictly positive except along a scalar combination. The chirality column has exclusive imaginary strings. On second-neighbor bonds w_{i+1} and d_{i+1} are independent since the former is positive and the latter changes sign. On first-neighbor bonds d_i and d_{i+1} are independent since their central zeros differ. Hence there is no scalar direction. Complex conjugation leaves the real target and other operators invariant and reverses chirality, so aχ=0 at the unique optimum. This argument still tests chirality curvature.

Existence also needs an interior moment vector. If the ordinary real covariance of O in ρ is positive definite, every nonzero combination has expectation strictly above its lowest eigenvalue. By compactness on the unit sphere this difference has positive minimum. The objective therefore grows at least linearly at infinity, giving a unique unconstrained minimum. Numerically the smallest target variance eigenvalue exceeds .0106 throughout. Every fitted θ is positive and each gradient norm is below 10⁻⁹. This is a numerical check of the hypotheses, with analytic uniqueness conditional on them.

[spin.py](spin.py) uses seeded Lanczos (1000+N) in the full zero-magnetization sector, verifies ground residual below 10⁻¹⁰ and checks the second level. All integer-spin multiplets reach that sector. It diagonalizes interval magnetization blocks, doubling spin-flip partners. In the Gibbs eigenbasis the Hessian uses the logarithmic mean (p_i−p_j)/(ln p_i−ln p_j) with its continuous limit on degenerate pairs, followed by mean subtraction. A central gradient difference independently tests a real Hessian direction. Transform the Hessian at the optimum to (θ,a) and take the Schur complement of θ. This profiles the scale while perturbing the four density coefficients in the displayed coordinates.

## Population scores

All losses are in nats. The [numerical log](spin.log) gives individual parameters and all four curvature eigenvalues. Here D₀ and D* each use their own fitted θ, and κ is the smallest scale-profiled Hessian eigenvalue.

|N|L|D₀|D*|θ*|aL|aR|a2|κ|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|16|6|.004957|.000768|4.8521|.2170|−.0987|.0444|.1284|
|16|8|.006125|.001078|4.9127|.2028|−.1058|.0337|.1915|
|18|6|.004664|.000771|4.8525|.2171|−.0988|.0451|.1185|
|18|8|.005539|.001045|4.9096|.2031|−.1045|.0355|.1690|
|20|6|.004472|.000774|4.8531|.2172|−.0989|.0456|.1120|
|20|8|.005178|.001028|4.9082|.2033|−.1036|.0368|.1551|
|20|10|.006046|.001231|4.9393|.1966|−.1087|.0295|.1933|

At fixed N=20 the four empirical log slopes of sorted curvature eigenvalues against L are +1.071, +1.676, +.817 and +.888. Three cuts do not establish asymptotic scaling. At fixed L the weakest curvature instead decreases with N. The midpoint control gives .005777 at N=20, L=8, matching 0397. It does not recover the lower loss either.

**Held-out control.** Freeze all parameters, including θ, at L=6 on each ring. At L=8 the physical and improved losses are .006321 vs .001388 (N=16), .005678 vs .001300 (18), and .005288 vs .001251 (20). At L=10 on N=20 they are .006403 vs .001935. The midpoint baseline transfers to .006043 there. A single scale and density therefore improve every held-out comparison, yet retain measurable drift and finite error.

**Complexity.** The baseline fits one parameter, the unrestricted family five, including the symmetry-forced zero. No empirical Bayes factor follows from these population losses. To gauge the penalty, even if one credited the full N=20, L=8 gain .00415078 as independent log-score gain per copy, the four-extra-parameter BIC hurdle nΔD > 2 ln n first passes on the large-sample branch at about 4,000 copies. This is a model-selection scale, not a physical measurement budget. The no-refit comparisons above test transfer.

## A stricter challenge to density selection

**Exploratory equal-loss challenge.** A unique *best* fit does not imply that all other densities are distinguished by the three scalar reports D₀(L). Solve the three equal-loss equations numerically at N=20 for aL,aR,a2 with aχ=0, including stationarity of each fitted scale. Two attacks from initial (.4,−.2,.08) and scale 4.8 succeed:

* With a separately fitted rate on each cut, (.30928556,−.21607568,−.03733636) matches all three D₀ at L=6,8,10 to below 10⁻¹² using unrounded coefficients.
* With each model's own L=6 rate frozen, (.25493166,−.20128836,−.04964653) at θ=4.77687010 matches all three corresponding baseline scores to the same tolerance. Again the attack used all three losses to construct the rival. This is interpolation, not held-out prediction.

The failure criterion thus triggers on all lengths of one ring. The latter rival misses the frozen-rate L=8 baseline at N=16 and 18 by −.000874 and −.000333 respectively when recalibrating only at L=6 on those rings. No global exclusion of all other equal-loss solutions across sizes is claimed. Even where the scalar losses agree, D(σ_baseline‖σ_rival)=.011566 at N=20,L=8 for the second attack. It is the Bregman difference of the same log partition. Operator tomography could still distinguish these two models.

**Reflection control.** The three-site A anchor is asymmetric about a link. Requiring exact site reflection of h′_j *inside that restricted anchor* forces the outer-left support to vanish, then forces aR=0. Averaging the best density with its spatial reflection allows support j−2 through j+2, preserves H, and by convexity and target reflection cannot increase D. The improvement over the conventional site density can therefore persist with reflection symmetry in an enlarged class. Agreement of an effective modular generator alone cannot set the coupling of a real gravitational probe.
