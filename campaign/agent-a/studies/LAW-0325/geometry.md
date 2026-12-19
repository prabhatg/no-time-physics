# Quantum transfer and the cutoff

[Ring design](ring-plan.md) · [Normalization check](ring-check.md) · [B tests](B-plan.md) · [Calibration](followup.md) · [Rank test](rank-plan.md)

## Four readings of a single curved vacuum

Use the established connection between [inhomogeneous fermions and curved CFT](https://arxiv.org/abs/1606.04401) and [deformed-chain Casimir energies](https://arxiv.org/abs/2004.12456). The experiment tests a shared regulator. Use a static circle with unit optical period, proper coordinate y, dy=N(x)dx, and metric −N²dt²+dy², where N=1+A cos(4πx). Thus x is also a conformal coordinate. Place n sites at equal proper intervals h=1/n with antiperiodic boundary and midpoint-link hopping −N/(2h). Take the half-filled negative-energy state. The half-circle cuts at x=0 and .5 stay fixed in y. The proper cutoff is an input.

With c=1, compare four readings at the same A, without fitting any curvature coefficients.

* The difference between plus and minus amplitudes in half-circle entropy is log[(1+A)/(1−A)]/3. Diagonalize the restricted occupied projector.
* Subtract the local infinite-chain energy −ΣN/(πh). The finite benchmark is −π/6−∫(∂ₓ log N)²dx/(24π). The second term equals −(2π/3)[1/√(1−A²)−1]. Subtraction, spin structure and the energy zero matter. The bare flat term per site at n=1024 is −325.95.
* The connected coordinate energy correlator at equal time is π²/[4 sin⁴(πΔx)]. Evaluate the disjoint bond bilinears by Wick contraction after averaging three bonds with weights (1,2,1)/4 to suppress the alternating component. Test quarter and half-circle separations.
* A smooth number pointer α=.2 cos(2πx) costs ∫(α′)²dx/(2π)=.04π in the continuum for one unit-charge species. The [first output](original.log) accidentally divided by .02π. The integral was frozen before scoring. [Quadrature and the flat exact mode sum](active.log) verify its normalization. [Corrected output](ring.log) keeps the original sweeps.

| n | Paired entropy c at A=.6 | Max gap ratio error | Max finite energy residual | Max relative stress error | Max work error relative to .04π |
|---|---:|---:|---:|---:|---:|
| 512 | 1.000567 | .000054 | .000104 | .001525 | .000014 |
| 1024 | 1.000141 | .0000135 | .0000261 | .000381 | .0000255 |

The [raw data](corrected.dat) also cover A=0,±.2,±.4. The last three flat sizes give c=.999988. The gap test is the lightest absolute single-particle energy divided by π. Optical length estimated by Σ1/cᵢ divided by π has relative error below .000008 at the finest held-out case, with cᵢ the positive kinetic energy on the bond. The coordinate-cutoff rival keeps uniform x cells and hopping. It predicts the same null flight time but zero endpoint difference. A second independent neutral fermion doubles stress and entropy and leaves visible pointer work invariant. The work coefficient counts squared charges. Its unit agreement with c does not identify the two quantities.

## From ordered samples to a lattice

For static x=u−v modulo one, sample F=N² on the unit null square. The coordinate marginals are uniform. Retain the two ranks and estimate F up to scale by Fourier modes 1…4 of the rank differences, keeping sine and cosine, flooring at .02. Normalize mean N to one. Neither metric amplitude nor sign is passed to the estimator. The two axes, bandwidth, static ansatz and unit convention are supplied. Setting an unlabeled partial order equal to two measured null ranks would require an additional reconstruction argument.

[Transfer](transfer.log) uses 100 independent hosts per profile and size. For +.6 and 8192 events the target redshift ratio N(0)/N(.25) is 4, with mean absolute error .227. The adjacent proper lengths [0,1/8] and [1/8,1/4] have ratio 2.236 and mean absolute error .0508. The original adjacent-quarter control in [bins](bins.log) was nearly unity by symmetry, so the shorter intervals are a secondary discriminator. The corresponding entropy shift error is .00188 nats, rising to .01258 at −.6. Transferring the first 12 inferred profiles into independent 256-site diagonalizations gives mean shifts +.15599 and −.29960 against +.15667 and −.30543. The withheld mixed sine/cosine case gives .09914 against .10003. At +.6 the derivative energy prediction has mean absolute reconstruction error .0292. Sampling uncertainty and spectral discretization are distinct.

For a proposed one-mode gravitational degree of freedom minimize

$$3A^2-\frac{2\pi c}{3}\left((1-A^2)^{-1/2}-1\right)+\mu(1+A).$$

The source lowers the local lapse. [Numerical force residuals](active.log) check the derivative against diagonalization. For μ=.3 the weak minimum is A=−.07719 with one light species and −.19093 with two, giving redshift ratios .8567 and .6794. Moving the source by a quarter period reverses the solution. Local stability at zero requires 6>2πc/3. The extrema disappear beyond μ≈1.391 and .354 respectively. The potential is **unbounded below** near |A|=1 in this continuum prescription, where resolution also fails. This is an unstable global model with an imposed stiffness and a projected static mode. It cannot establish a gravitational coupling. It is separate from the count response in [records](records.md).

## Does the SJ entropy see a local change of density?

Apply an increasing piecewise linear transformation of u fixing the edges of the central subdiamond and compressing coordinates near .25 by k. It increases the density at one endpoint by k, with compensating changes nearby. All strict relations and region memberships are identical. Any deterministic bare-order spectral entropy on those inputs is therefore identical. This exact invariance cannot distinguish a change in physical cutoff from a sampling manipulation. The log(k)/12 target assumes that density tracks physical resolution.

Using the [parent double truncation](../LAW-0324/transfer.md), first multiply both thresholds by (k₁k₂)⁻¹ᐟ⁴. This is one threshold for each region, adjusted by its endpoint densities. It is not a pointwise change to the operator. The geometric trial overshoots. Calibrate a single exponent .0340366 from the flat k=2 response at 800, and average over log-threshold offsets −.02,0,.02. The exponent uses the assumed c=1 at calibration. Rerun on independent samples.

| Shift at n=1600 | Target | Geometric trial | Calibrated trial ± SE |
|---|---:|---:|---:|
| k=1.5 | .03379 | .24096 | .03211 ± .00249 |
| k=2 | .05776 | .43458 | .05317 ± .00465 |
| k=4 | .11552 | 1.03103 | .11324 ± .00466 |
| Curved pair | .07631 | .48208 | .06837 ± .01585 |

[Raw](cutoff.log) · [Calibrated](smooth.log). Curved profiles have F=1+.9 sin²(πu)sin²(πv)cos(6π(u±v)). The paired endpoints have F=1±.225. At 400,800,1600 the calibrated shifts were .01752, .07693, .06837 with 12,12,8 independent pairs. The smallest size misses the .04 tolerance. The 1600 estimate uses supplied local density.

In the [rank-only follow-up](ranktest.log), estimate endpoint densities from a separate 32-order bank using both null ranks and frequencies −4…4 in both directions. On 16 new 800-event pairs, with the region also defined by ranks, the bare shift was −.01860 ± .01532, same-sample .04108 ± .02098, independent bank .03786 ± .01550 and supplied density .04049 ± .01529. The pooled result passes the .04 absolute tolerance narrowly while remaining low. Errors are conditional on the bank. An unlabeled order without measured axes and a calibrated resolution has not selected a unique cutoff.

Finally, the [central spacelike test](detectors.log) restricts pair midpoints to [.42,.58]² and rapidity to .25 in magnitude. As in LAW-0324, integrate the split-sample product of real SJ correlations against 12π²y³dy up to y=mr=2. At mL=2 and n=800 the center gives .341±.016 vs .740 sampled continuum, close to the parent's broad .311 vs .746. At mL=4 it overshoots to 1.028±.045 vs .740. The result depends strongly on domain size in Compton units. Increasing n at fixed mL has not repaired it. A true boundary limit requires raising both mL and n at controlled mass resolution.
