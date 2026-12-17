# Two responses on one cone

[Primary forecast](plan.md) · [Lean](Measure.lean) · [Z3 and exact algebra](algebra.py) · [Spectral optimization](cuts.py) · [Independent bound](rival/allocation.py) · [Metric vertex](response.py) · [Density challenge](identity.md)

## Action and assumptions

Try a restricted unification principle. Local exchanges share one Lorentzian metric cone. The spin-one and spin-two amplitudes see different matrix elements of the **same retained charged states**. The invariant cut variable t is timelike mass squared. With row threshold a=4m² and β=√(1−a/t), the two dimensionless densities above threshold are

    T = [S β⁵ + D β³(5−2β²)]/30
    J = [S β³ + 2D β(3−β²)]/3.

They vanish below threshold. The free four-dimensional [stress](../LAW-0204/spectral.md) and [current](../LAW-0204/photon/README.md) reductions supply these shapes. The masses squared (1/2,1,2,4,8), complex scalar counts (64,0,84,0,2), Dirac counts (0,64,0,11,0), improvements and charge magnitudes one are inherited. ℏ=c=1, momenta in units of the second mass. Use the same retention fraction 0≤fᵢ(t)≤1 in both cuts of each row. No time or spacelike momentum component is singled out.

**Assumed effective dynamics.** In Euclidean notation for a spacelike probe Q=k², use a continuum of Gaussian fields. The sum over rows is implicit in dν₂=fT dt, dν₁=fJ dt/t. In units absorbing the respective 8π² and 16π², each physical transverse traceless polarization H has quadratic cost

    ½ B∞ Q |H|² + ½ ∫dν₂ [Q|h_t|² + t|h_t−H|²].

For the electromagnetic channel on an external metric, integrate the following density with √g d⁴x,

    z∞ F(A)²/4 + ∫dν₁ [F(C_t)²/4 + t |C_t−A|²/2].

Here F=dA or dC, respectively, with contractions by the metric. A and all C transform by the same exact one-form. This is equivalent to kinetic mixing after C_t→C_t+A. Both local principal parts use the same metric. In Lorentzian signature the dynamical auxiliary modes have the same front velocity, with different massive tails. Nonnegative bare coefficients are required. At saturation there is an algebraic field combination and the propagator can have a constant contact. A strictly decaying propagator requires the corresponding strict budget or a separate limit.

This representation is quadratic, exact for finite positive sums followed by the indicated continuum limit. It is a proposed action for linear response. It does not derive the retained spectrum from the path integral of the five masses. The spin-two term describes physical projections only. A nonlinear theory including longitudinal gravitational constraints, self-stress, ghost freedom on curved backgrounds and causal order production is missing. Quantizing the auxiliary fields as additional independent matter would change the earlier vacuum calculation. We have not silently added their vacuum energy to the tower.

**Derived with certified quadratic identities.** Stationarity gives h_t=tH/(t+Q) and the analogous transverse solution C_t=tA/(t+Q). Use the inherited soft measurements B=8 log(2)/3=2π M_P² and z₀=Σ(S+4D)E₁(m²/16)/3=316.018149876… from the heat prescription at Λ=4. M_P is unreduced. The inverse kinetic terms are BQX and Qz, where

    B∞=B−∫dν₂,               z∞=z₀−∫dν₁,
    X(Q)=1−(Q/B)∫dν₂/(t+Q),  z(Q)=z₀−Q∫dν₁/(t+Q).

The spectral integrals determine the slopes. A physical propagator interpretation is possible in these transverse sectors. For a finite positive mixture, QX has derivative B∞/B+∫t²dν₂/[B(t+Q)²] between its negative poles. Its reciprocal has real interlacing simple poles with positive residues by monotonicity and degree counting. The same argument applies to Qz. A negative bare part gives a positive-Q zero by continuity. These statements do not require positivity of a gauge-fixed longitudinal potential. X and z are different functions. The Einstein soft normalization and external calibration of electric charge remain inputs.

## How much electromagnetism can the same states induce?

**Proved algebra and certified optimal bound.** To induce the whole electric coefficient with no bare Maxwell term one needs ∫fJ/t=z₀. For every multiplier g≥0 positivity of the spin-two kinetic cost implies

    ∫ f J/t ≤ g B + ∫ max(J/t−gT,0).

This uses a row-specific filter, a more permissive class than one universal f(t). The [Lean budget inequality](Measure.lean) handles finite scaled sums, [Z3](algebra.log) covers real pointwise inequalities. The integral and optimality argument are analytical. The right side is attained by keeping rows while J/(tT)>g until the stress budget is saturated. The scalar ratio is 10/(t−a). The fermion ratio is 20(2t+a)/[(t−a)(3t+2a)]. Both strictly decrease from infinity to zero. Hence g fixes each upper endpoint uniquely. The total filled stress is strictly decreasing from infinity to zero as g grows.

| Calibration | Induced z | Fraction of z₀ | Minimum remaining z∞ |
|---|---:|---:|---:|
| No retained states | 0 | 0 | 316.01815 |
| Common sharp cutoff | 17.709366 | 5.60391% | 298.30878 |
| Optimal independent row cutoffs | 20.864926 | **6.60245%** | 295.15322 |

The multiplier is 6.3671642214, with endpoints 3.570558, 5.931715, 9.570558, 17.898588, 33.570558. At the optimum the missing fraction exceeds 93.39%. The [independent rational certificate](rival/README.md) encloses the optimal fraction in [.06602445542,.06602445543]. The 1% joint-induction gate fails. This is a bound on the **coefficient** of the soft inverse electromagnetic field in a fixed charge convention, not a percentage of the observed electromagnetic force.

**Ways around the bound.** An independent Maxwell coefficient works and is used below. Multiplying all charge magnitudes relative to a held unit probe by 3.891774 or more could also supply the coefficient at the optimum. If every charge including the probe is rescaled, this is just a change of normalization with no new prediction for ratios. A new light charged channel, an independent electric contact, enhanced spectral weights, decoupled filters or an effective theory restricted to a finite band changes the question. The [shifted determinant](vacuum/README.md) explores enhancement with real subtraction coefficients and fails another gate. The Λ=4 reference is a model calibration. Its dependence on the cutoff is essential.

**Interval method.** With t=a/(1−β²), integrate even powers β^(2j) divided by (1−β²)^m. At j=0 the m=1,2 primitives are atanh β and (β/(1−β²)+atanh β)/2. For j>0 subtract the moment at (j−1,m−1) from (j−1,m). [cuts.py](cuts.py) uses this recurrence, interval bisection and direct complex-ball quadrature with a positive-real branch check. The separate [reviewer](rival/allocation.py) uses rational threshold brackets and tails. In [cuts.log](cuts.log) and [response.log](response.log) unlabelled real outputs are lower ticks of size 10⁻¹⁰. Printed precision is conditional on the reductions.

## A price in gravitational curvature

Set a **single** cutoff T*=5.388619717… from ∫₂^T* T dt=B, hold the remainder of the Maxwell coefficient fixed by z₀. The sharp cutoff maximizes p(k)=X(4Q)−4X(Q)+3 for every k, among all admitted filters. Indeed its positive kernel 12Q²/[B(t+Q)(t+4Q)] decreases with t, so moving any retained weight from a larger available t to a smaller one cannot lower it. Subtract the kernel value at T* and compare the two integrands pointwise. Lean exchange and real-arithmetic checks establish the algebra. The same ordering minimizes ∫t dν₂ at equality. A model with less total retained weight has no such rate floor.

| k in tower units | X at Q=k² | z/z₀ | p(k) |
|---|---:|---:|---:|
| .125 | .996553 | .999804 | .000145 |
| .25 | .986359 | .999223 | .002204 |
| .5 | .947641 | .997021 | .028985 |
| 1 | .819548 | .989758 | .255373 |

At k=.5 the original tower p=.443923313482 exceeds even the maximum .02898536. This is a **second** obstruction under the stated positivity and channel cap. The maximal p implies the earliest possible paired minimax 1% boundary in this class is k=1.08002941 M_P, if separately allowed the old free-slope convention. The actual action has a fixed slope. Its X falls 1% at .39390118 M_P, and z/z₀ at 1.81688259 M_P. These are inverse coefficients. A propagator rise of 1% would instead require the inverse to reach 1/1.01. The five-wave signed difference at the old L=.5 is +.02179417. The original .526011501 M_P prediction for the unattenuated paired shear, the joint .52585202 and continuous 1.01774415 tests retain their original assumptions. The new TT action has no separate mixed-response prediction.

## A quantitative stress insertion

**Analytical metric variation with certified contractions.** Use parallel unit polarization along y and plane wave momenta k,p in its orthogonal subspace. Set Q=k²,R=p²,q=k−p. For a metric variation with indices a,b transverse to y, the vector action reduces to a scalar derivative and a mass term. Vary √g, the inverse metric contracting derivatives and the mixing term. The exterior derivative's two connection variations cancel by symmetry. Changes of the stationary C_t multiply its own equations of motion. The proper invariant mass measure dν₁ is kept fixed in local units. A strain-dependent intensity would supply an extra vertex.

    Γ_ab = C(k_a p_b + p_a k_b − δ_ab k·p) − δ_ab H
    C=z∞+∫ t² dν₁/[(t+Q)(t+R)]
    H=∫ t QR dν₁/[(t+Q)(t+R)].

Then QC+H=Qz(Q), RC+H=Rz(R), giving q·Γ=Qz(Q)p−Rz(R)k. At equal waves C is the derivative of Qz. At unequal waves the two readings determine C,H uniquely **in this tensor ansatz**. [Lean](lean.log) and Z3 check the implications. For orthogonal k,p choose n parallel to Rk+Qp and a unit l orthogonal to k,p,y. The q-transverse traceless contraction (nn−ll)·Γ=2QR C/(Q+R). At Q=.25,R=1 the prediction is 124.80657650, 1.26629% below its constant Maxwell value. Omitting H misses the first contraction by .97126%, rising to 2.16934% at Q=1,R=4. At Q=0 it vanishes.

**Rival.** A transverse addition proportional to (q²δ_ac−q_a q_c)(q²δ_bd−q_b q_d) times the symmetric momentum tensor leaves the contractions unchanged and modifies the projected signal. For example, the variation of an operator coupling Ricci curvature to the Maxwell stress with additional Laplacians can change a transverse traceless amplitude at nonzero q while vanishing in flat two-point measurements. The minimal coupling is an assumption. This calculation is a transverse sector of a Gaussian model, not the full fermion triangle or trace anomaly. Compare [Giannotti and Mottola](https://arxiv.org/abs/0812.0351) and [Corianò and Maglio](https://arxiv.org/abs/1802.07675).
