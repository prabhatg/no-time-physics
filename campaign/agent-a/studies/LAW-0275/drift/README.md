# What the six pairs say about acceleration

**The largest local discrepancy is real in the printed data, but this particular combined test gives only 1.64 one-sided Gaussian standard deviations.** This is a weaker null than the causal-past result elsewhere in this LAW. Here we allow every flat expanding history with q≥0 throughout, including exact coasting.

[Protocol](plan.md) · [Darboux proof](Bound.lean) · [Lean log](Bound.log) · [Test](angular.py) · [Arb output](angular.log) · [Distances](../sky/pairs.dat)

## Kinematics

Let u=ln(1+z), H>0 and assume flat FLRW. The identity d ln H/du=1+q makes q≥0 equivalent for smooth histories to H/(1+z) nondecreasing. This immediately implies redshift drift ż=(1+z)H₀−H(z)≤0, with equality for coasting. Assume comoving sources, no peculiar accelerations, and a calibrated reference clock for drift. A positive cosmological drift would independently contradict this family.

Let m=DM/r_d and h=DH/r_d with common scale C=c/r_d>0. Since h=C/H and m=∫₀ᶻ C/H(t) dt,

    m/h ≥ (1+z)∫₀ᶻ dt/(1+t) = (1+z) ln(1+z).

The proof only requires the past history up to the bin. Both inequalities saturate at H=H₀(1+z). Positive spatial curvature can violate the distance result even at coasting because the transverse distance becomes R sin(χ/R) instead of the radial comoving distance χ. The bound still holds in negative spatial curvature where R sinh(χ/R)≥χ. A shared ruler cancels in the ratio. The interpretation still presumes standard redshift and transverse and radial geometry.

Lean proves the inequality over real numbers. Bound.Lower generates all finite lower sums by appending arbitrary closed subintervals with lower bounds. Bound.Integral defines their least upper bound. Bound.transfer scales any such partition and Bound.integral_ge passes to the supremum. Bound.ap takes nondecreasing H/(1+z), supplied distance integrals and the reciprocal integral definition of the logarithm to prove the ratio inequality. Bound.drift proves the sign. The smooth kinematic identity, existence of the integrals and equality to other definitions of log are analytic inputs. No Lean calculus extension or numerical log axiom is used.

## Look at the direction of departure

Use the six anisotropic pairs of [DESI DR2 II, Table 1](https://arxiv.org/html/2503.14738v2) with LRG3+ELG1 once, as in LAW-0274. Treat bins as independent with Gaussian errors and the printed correlation r within each pair. For k=(1+z)ln(1+z), take

    Z=(kh−m)/√(σₘ²+k²σₕ²−2krσₘσₕ).

This linear statistic is Gaussian under those assumptions even if the ratio itself is skewed. Positive Z means the measurement falls below the bound.

| z | m/h | Bound | Ratio deficit / propagated error | Linear Z |
|---|---:|---:|---:|---:|
| .510 | .62151 | .62229 | .046 | .046 |
| .706 | .89185 | .91126 | .944 | .930 |
| .934 | 1.22306 | 1.27565 | 2.814 | 2.737 |
| 1.321 | 1.94702 | 1.95428 | .162 | .161 |
| 1.484 | 2.38059 | 2.26012 | −.889 | −.919 |
| 2.330 | 4.51668 | 4.00590 | −5.274 | −5.551 |

The propagated column uses the measured ratio in place of k inside the variance formula and reproduces the two local numbers in [Agent B’s review](https://github.com/prabhatg/no-time-physics/pull/589). No extra bins were selected to maximize deviation.

For D=Σ max(0,Zᵢ)², the least favorable null is zero mean in every contrast, achieved by one coasting history. This follows by coupling each observation to a standard Gaussian plus a nonpositive shift and using monotonicity. Conditional on j positive signs, D then has a χ² distribution with j degrees of freedom, counting j=0 as a point mass at zero. The mixture weights are binomial(n,j)/2ⁿ. Arb evaluates the tails by incomplete gamma recurrence starting with erfc, and inverts the one-sided Gaussian tail by monotone bisection.

* Six pairs give D=8.38678, p=.0504114 and 1.64088σ. This is a combined test of necessary inequalities. It does not use the full constraints linking all bins of a smooth history.
* The first five give the same D but p=.0338932 and 1.82642σ. The reserved pair gives D=0 and p=1. It satisfies the coasting inequality comfortably. All six measurements were already public and used in LAW-0274.
* A separate shape diagnostic follows from concavity of m(u). Its slope (1+z)h and average slope m/u must both be nonincreasing. From the first to third bin the equal-weight average increases by 1.247σ, p=.1062. A Bonferroni adjustment over all 15 endpoint choices gives p=1 for this pair. These statistics reuse the same data. Do not multiply their probabilities.

These calculations assume the quoted block covariance and no additional redshift or calibration systematics. Arb certifies arithmetic under these assumptions. A survey likelihood with other covariances or a different prespecified joint test can give a different significance. The stronger q≥1/2 bound for the specific causal-past fluid must be kept separate.
