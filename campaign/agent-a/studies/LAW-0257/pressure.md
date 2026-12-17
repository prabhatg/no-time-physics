# A finite causal hierarchy for nonlinear stress

[Protocol](plan.md) · [Lean](Cone.lean) · [Finite and interval checks](check.log) · [Wave solver](wave.cpp) · [Cluster library](library.py) · [Longer windows](windows.log)

## What information is given?

Use the [late action](card.md) on a flat periodic patch in three spatial dimensions, depending on one direction only. Write z=mI t_J, x=mI x_J, p=∂z y, y=φ/v₀. In G⁴ units

    y_zz = y_xx + f(y),     f(y) = y³(1−y⁴)/4,
    K=16p², D=16 y_x², U=(1−y⁴)²,
    E=K+D+U, P=K−D/3−U, Θ=E−3P=2E+2U−4K, N=y⁸.

P is the average of three principal stresses. Ratios use spatial averages. Here set drag, gauge and expansion to zero. The coupled [gauge challenge](gauge/README.md) reinstates a dynamical gauge field. The estimator receives equation, horizon, periodic pitch d, radius .9, amplitude A and directed counts of occupied subsets up to specified order. No site labels. With y initially zero, p is the sum of pulses A b((x−di)/.9), b(s)=exp(1−1/(1−s²)) inside |s|<1 and zero elsewhere. Use X={0,1,4,6} and Y={0,1,3,7} on 12 slots with a uniformly random global translation.

All directed pair counts, including lag zero, equal (4,1,1,1,1,1,2,1,1,1,1,1). At any fractional offset, a finite jet at one point is a blank plus a function of at most one bit. The joint distribution at two arbitrary points follows from two bits and their marginals. Integrating over the common offset preserves equality. This includes **every** separation, nonlinear functions of the jets and the conditional Laplacian variance. It excludes a labeled map, which would give the answer away. Triple offsets (0,1,3) count zero in X and one in Y. Z3 exhausts the 12-bit pair class and finds only the two dihedral orbits. Adding the reflection-independent sum with (0,2,3) therefore supplies one sufficient bit for parity-even mean observables on this class, even at later times if the full Cauchy problem is solved. A nonzero gap makes zero bits insufficient.

## From causal support to a pressure forecast

For each subset S let F(S) be a local reading after evolving just those pulses with the same background. Define C(S)=Σ_{T⊆S}(−1)^(|S|−|T|) F(T). Expanding every insertion as identity plus its finite difference yields F(S)=Σ_{T⊆S} C(T). Lean proves recursive reconstruction, commuting differences given permutation symmetry and the zero-response step. If any one pulse lies outside the observation's past cone, pairing terms with and without that pulse gives zero. This uses finite propagation for smooth semilinear waves. It is exact for local outputs including a retarded local field with the same limiting speed and fixed initial data. A spatial constraint solved nonlocally on initial data could violate this premise.

Integrate over the box. Translation invariance leaves only the counts of shapes fitting in an arc of length 2(z+.9), multiplied by integrated connected responses per box length. For our horizons this arc is shorter than half the smallest circumference. Thus at most floor(2(z+.9)/d)+1 occupied sites matter, fewer for sparse patterns. At endpoint contact smooth compact pulses contribute zero. This is a sufficiency bound on information, with exponential worst-case cost. A pretabulation of all shapes anchored on the left and spanning up to five gaps requires 32 pulse solutions plus the blank. Subtract each proper nonempty subset contribution, with multiplicity. For the [short trial](held.log) divide by site count after scaling the 12-site library means by 12. Reconstruct E and Θ separately before dividing. Using the same solver to evaluate templates and targets tests the decomposition. It cannot independently validate the PDE.

## Strict continuum separation with no trajectory fit

At d=3 all means of local readings agree through z=3.6. Before 5.1 the only contributing triple in either word has centers 0,3,9 in Y. At A=.10 give each of these pulses its own weight λᵢ∈[0,1]. For that isolated triple use the positive 1D wave integral

    y(z,x) = ½ ∫_[x−z,x+z] p(0,r) dr
             + ½ ∫₀ᶻ ds ∫_[x−z+s,x+z−s] f(y(s,r)) dr.

The bump integral lies between 1.2064 and 1.2074 by Arb monotone sums. Up to 4.8 a first-exit estimate gives |y| ≤ 3(.9)(.1)(1.21)/2 + 4.8²(.2)³/8 < .2. Picard iteration from zero stays nonnegative and in the same bound. The Volterra iterates converge there by bounded derivative and iterated time integration. Smooth parameter dependence also follows by differentiating the bounded Volterra problem. On this interval f and its first three derivatives are nonnegative. Each mixed derivative through order three solves a positive linear Volterra equation with nonnegative source by induction. The same signs hold for p by the endpoint form of the time derivative. Thus ∂₁₂₃K≥0, ∂₁₂₃N≥0, and ∂₁₂₃(−U)≥0 since −U′=32f. The unit-cube integral of each derivative is its connected difference.

For 4.7≤z≤4.8 and 4.4≤x≤4.6 the linear kernel contains [0,.3], [3,3.3] and [8.7,9]. Hence yᵢ≥.015 exp(−1/8)>b₀=.013 and y≥b₀Σλᵢ. Since f″≥y, ∂₁₂₃(−U)≥32 y b₀³. Integrate the λ cube to get ≥48 b₀⁴. Likewise ∂₁₂₃N≥336 y⁵ b₀³ gives ≥56 b₀⁸ using just λ₁. This interval occupies 1/180 of the box. Mean energy cancels by conservation and disjoint initial supports. Therefore, with Δ denoting Y minus X,

    ΔΘ ≤ −96 b₀⁴/180,   ΔP ≥ 32 b₀⁴/180 > 5.07×10⁻⁹,
    ΔN ≥ 56 b₀⁸/180 > 2.53×10⁻¹⁶,
    ΔV(4.8) = −∫[0,4.8] ΔΘ dz ≥ 96 b₀⁴/1800 > 1.52×10⁻⁹.

The impulse uses nonpositivity at earlier times. A frozen positive cosine kernel with minimum .99 retains at least .99 of the lower bound. The sign argument is analytical under smoothness and finite propagation. [Lean](Cone.log) proves the stated algebraic steps. [Arb](check.py) encloses constants. Neither certifies the finite-amplitude mesh history.

## Frozen predictions and attacks

- [Direct trajectories](cases.log), L=80 sites per unit. At .1 and 4.8, ΔΘ=−.0001229832, ΔN=2.8505×10⁻⁹, Δw=.00004036, ΔV=.00003464. At .4 the largest |Δw| through 7.8 is .05287. At 8 the pair approximation gives −.41864 for both while X and Y reach −.32270 and −.35180. These are instantaneous anisotropic tests. The sign split cannot establish cosmological exit.
- [Held trains](future.log). All six at .4 pass the two 10⁻⁴ absolute gates through 4.8, max trace error <5×10⁻¹⁴ at L=80. The four-adjacent control misses by .00813. At 8 the sixth target misses by .12071. X and Y have no quadruple yet. Sign reversal preserves the answers. Free propagation with the nonlinear energy diagnostic incurs 17.59 drift and fails as a conserved alternative.
- [New window test](extension.md), d=9 and A=.22. From 5 to 25 the means for X,Y are −.828136 and −.847772. Even an oracle allowed their midpoint misses one by at least .009818 up to rounding. Triples distinguish this pair. Across all eight, maximum absolute errors for orders 1 through 6 are .16469, .13001, .01031, .01636, below printing precision and below printing precision. Truncation can get worse before it improves. Order five is the smallest passing this library test. The maximum change on doubling L from 20 to 40 is 1.36×10⁻⁶. Across the six fresh preparations sample scatter is .02304. Across all eight it is .02106, or .01688 and .04214 on [0,25] and [15,25].
- [Synthetic evidence](evidence.log). Independent Gaussian reading errors of .01 on the eight 5–25 means, no fitted parameters, point hypotheses, natural log evidence relative to summing isolated excesses. Pair, triple, fourth and fifth/sixth give 622.90, 763.06, 763.46 and 764.81. At .05 these become 24.92, 30.52, 30.54 and 30.59. These reward specific predictors on noiseless simulations. No empirical evidence, uncertainty over dynamics or independence of overlapping windows is implied. Adding variance at a point or any other equal record cannot improve the X/Y split. There is no unique Bayes factor for a statistic without a predictive law.
- [Exploratory ensemble adversary](parity.log). Populate k neighboring slots uniformly subject to even or odd parity, blank elsewhere. Flipping any unseen bit pairs indistinguishable records through order k−1. Z3 checks the involution property relevant to each missing coordinate. Compare mean pressure divided by common ensemble mean initial energy. For k=6 all five-point data agree but the 5–25 gap is −.00016432, changing by <7×10⁻⁹ on refinement. Thus even fifth order appears insufficient for exact general ensemble prediction. Half this gap is below the .0001 error gate. At k=5 the gap is −.002064. These reuse isolated solutions and rely on numerical dynamics. [Independent 24-slot rival](deck/README.md) gives an analytical obstruction to triples via bounded small-amplitude remainder and an independent larger numerical example.
- [Plane attack](phase/README.md). Preserving the realized two-field power matrix and reversing phases moves 100-unit averaged crossings by 80 and 40. An equal-energy extension gives 880 in both. The phase reversal preserves the ensemble law. A power-spectrum forecast of a statistical mean remains possible. None of these short intervals resolve a Hubble duration.
