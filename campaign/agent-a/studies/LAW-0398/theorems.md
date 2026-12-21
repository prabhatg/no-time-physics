# Theorem ledger · LAW-0398

## What curvature sees

For forward shift T and D=T−1, write W(w,a) for the sum of $w_i a_i$ from i=0 through n−1. Extend all arrays to include the needed end values. Real components suffice by projection onto any Hermitian basis. The [Lean file](Work.lean) proves the following finite identities.

$$
 W(w,Da)=w_na_n-w_0a_0-W(Dw,Ta)
$$

$$
 W(w,D^2b)=w_n(Db)_n-w_0(Db)_0-(Dw)_n b_{n+1}+(Dw)_0 b_1+W(D^2w,T^2 b).
$$

For the backward divergence in the question take $a_i=A_{i-1}$. The first identity follows by telescoping the product increment. Iteration gives the second. There is no commutativity assumption about the density operators.

* **A requested implication is false.** Linear w with slope s leaves $-s\sum_i a_{i+1}$ in the first formula. Take n=3, $w_i=i$ and $a_i=1$ only at i=1. The weighted divergence is −1 with zero endpoint contribution. Likewise a nonzero second difference of w alone does not guarantee a signal. A compact third difference has zero pairing with a quadratic in the interior.
* **Correct hypotheses.** For a second divergence any affine w leaves only end terms. This covers the prior smoothed density because $T^2+T^{-2}-2=(T-1)^2(1+T^{-1})^2$. A nonzero curvature component detects an independent translate if a linear functional can isolate it. Constant nonzero curvature suffices when the paired sum is nonzero. For a signal genuinely outside an end algebra the functional must also kill that algebra. For example use the trace pairing against a Pauli string wholly in the interior with a unique nonzero coefficient.
* **Even a family of curved weights can have blind directions.** Away from endpoints all the ring weights at fixed N are linear combinations of 1 and the two harmonics at $k=2\pi/N$. The self-adjoint filter $(2-T-T^{-1})(T+T^{-1}-2\cos k)$ kills the three sequences. It is itself a local divergence. Applying it to a translated bond changes no bulk reading for these intervals, although the zero extension creates detectable endpoints. This example uses extra support beyond the fitted anchor. For the specific smoothed filter the multiplier is $1-\sin^2(q)/2$. Only 0 and π pass unchanged. This explains why the two 0397 channels missed it.

## Verification boundary

|Claim|Method and scope|
|---|---|
|One and two summations by parts|Lean parts, twice, linearEnds. Corrected unrestricted corollary via linearCounter.|
|When curvature suffices or cancels|Lean curvedBulk, dualProbe, zeroMean under explicit projection hypotheses.|
|Scalar coefficient and Newton translation|Lean scalarBall takes separated-point constraint as premise. dictionary and species are finite arithmetic. Continuum derivation in [scalar audit](scalar-audit.md).|
|Local cancellations and species sign|[Z3](checks.py) real arithmetic. SAT at opposite translates and at the minimal plus residual representation. UNSAT for nonzero constant-curvature pairing at zero sum, an extra exact pass mode of smoothing, or nonnegative W at conformal Higgs coupling. [Results](checks.log).|
|Boundary and calibration|Rational harmonic check, SymPy integrals, Arb radii below 10⁻³² before decimal display. No interval claim on eigensystems.|
|Unique exponential-family projection|Strict convexity modulo identity. See [spin](spin.md) and [ball](ball.md). Numerical roots and transfer, finite basis and stated cutoff only. Equal scalar losses do not imply equal models.|
|Dimer cone and current|[Exact integer congruences](dimer.md) and current Gram at 12 sites. Joint boundary criterion analytical, sampled eigenvalues, triplet and power numerical. No thermodynamic extrapolation.|
|Fluorescence and entropy|[Union bound and random-unitary witness](readout.md) for named channels. Sampling errors and the actual D9 estimator are outside the population theorem.|
|Identifiability|At fixed flat metric, arbitrary curvature coupling gives identical observations for all instruments restricted to the same flat algebra and operations. The likelihood ratio is one even at infinite sample size.|

The ten [Lean declarations](Work.log) use standard mathlib axioms with no sorry. The CFT result and matrix convexity are established physics and mathematics. The campaign additions are the finite challenges, numerical comparisons, data checks and explicit resource budgets. No new universal gravity theorem is claimed.
