# Electric vacuum decay as a loop-weight probe

[Agent B challenge](https://github.com/prabhatg/no-time-physics/pull/477) · [Forecast](plan.md) · [Sum-rule extension](moment.md) · [Lean](Poles.lean) · [Checks](check.py) · [Results](check.log) · [Replay](replay.sh)

**Conditional result.** The vacuum decay exponent separates both replica rivals even though identical source and receiver couplings preserve the full open response. An inverse moment of that exponent fixes the weak magnetic stress trace under the same scalar assumptions. These are continuum predictions. A retarded propagator by itself supplies no in-out vacuum prescription.

## From the determinant to the poles

**A/P.** Use flat 3+1 dimensions, c=ℏ=1, signature +−−−. Prescribe an eternal uniform electric field e=|qE|, with the common charge magnitude of the [current comparison](../current/README.md). Use the [LAW-0220 magnetic determinant](../../LAW-0220/stress/README.md) for independent complex scalars with squared masses t∈(0,1]. At static magnetic field the Minkowski effective Lagrangian is minus that vacuum energy density. Rotate its magnetic eigenvalue b toward −ie through Re b>0. This is an assumed in-out continuation, with positive-frequency vacuum selection. In the proper-time factor bs/sinh(bs), poles −inπ/b approach the positive axis from below. On a finite proper-time interval use the equivalent contour C passing **above** each pole and let each semicircle radius decrease to zero. For one channel the subtracted expression becomes

    L(e,t) = ∫_C exp(−ts) [es/sin(es) − 1 − (es)²/6] ds/(16π²s³).

The two real local subtractions cancel the ultraviolet terms through order s². The remaining integrand is O(s) at zero. End each regulated interval halfway between successive poles. The straight real pieces contribute only to a real principal value. A clockwise upper semicircle contributes −iπ times the residue, since dz/(z−sₙ)=i dθ from θ=π to 0. With sₙ=nπ/e the residue is (−1)ⁿ exp(−tsₙ)/(16π²sₙ²). [Poles.sign, residue and factor](Poles.lean) prove the alternating sine coefficient by its derivative limit and reduce the prefactor. The extension from a real derivative limit to a complex residue uses the analytic sine expansion.

Let dν be the prescribed replica measure. The imaginary parts have an absolutely convergent majorant proportional to ∑1/n² times the total weight. Thus their cutoff limit commutes with mass integration. The vacuum decay exponent per four-volume is

    w(e) = 2 Im L = e²/(8π³) ∫ F(πt/e) dν(t),
    F(x) = Σ_{n≥1} (−1)^(n+1) exp(−nx)/n² = −Li₂(−exp(−x)).

In this normalization the survival probability is exp(−V₄ w) in the homogeneous volume approximation. The imaginary part alone is w/2. This exponent describes vacuum persistence against pair production and differs from the expectation of a pair number. The first term overestimates w. For y=exp(−x) the alternating series lies between y−y²/4≥3y/4 and y. Reversing the contour gives the opposite sign and violates the probability bound. Reversing E or q leaves e unchanged. The zero-field exponent vanishes. At high field F tends to π²/12 by the alternating reciprocal-square sum, giving w/e²→M₂/(96π).

## Three indistinguishable open probes

**A/P/C.** The base measure dν=t²dμ uses the inherited 91 groups. The tilt multiplies it by a=1+t−M₃/M₂. The [two-window rival](../current/README.md) adds the flat μ density on [.8,.9] and removes 217/271 of that density on (.9,1]. Both preserve M₂. For either positive density ratio a use identical emission and reception coupling g=1/√a. Then a g R g=R for every scalar channel kernel R by [Poles.paired](Poles.lean). A vacuum loop has no such terminal couplings. Thus even a reciprocal probe leaves loop weights free. The decreasing F gives the predicted ordering because the tilt shifts weight upward in t and the window perturbation shifts weight downward.

| e | Base w | Tilt w | Two-window w | First pole excess on base |
|---:|---:|---:|---:|---:|
| 1 | .00003992909 | .00002981491 | .00004087852 | 8.354% |
| 40 | .329440598 | .328009594 | .329874770 | 20.566% |
| 240 | 12.32735157 | 12.31853204 | 12.33007097 | 21.411% |

Rounded [Arb results](check.log). All three predictions separate at each field with independent ±1 ppm relative errors. The smallest relative difference from the base still exceeds 220 ppm. The equal leading high-field limits do not give a uniform gap at arbitrarily large e.

For c=π/e, the second t derivative of F(ct) is c²/(1+exp(ct)). On the complex disk |t−1/2|≤.8 the imaginary part of ct is at most .8π in magnitude. Minimizing |1+r exp(iθ)| over r≥0 gives a lower bound sin(.8π)>1/2 throughout this angle range. Hence the second derivative has modulus below 20. Use 80 Taylor coefficients for it about t=1/2, then integrate twice with the value and slope there from Arb. The Cauchy coefficient bound on real [0,1] gives uniform error at most 5(5/8)⁸⁰/(1−5/8)<6.25×10⁻¹⁶, also bounding the direct Taylor remainder (π/2)⁸⁰/80! for the first pole. Apply the [mass moments](../../LAW-0218/spectrum/README.md) after re-expanding into powers of t. The tilt calculation factors out its common constant to reduce interval dependence.

## Three probes of the same inverse moment

**A/P/C, exploratory.** Integrate w(e)/e⁵ over all positive e. With x=nπt/e the radial integral of exp(−nπt/e)/e³ becomes ∫₀^∞ x exp(−x) dx/(nπt)². [Poles.reciprocalIntegral](Poles.lean) proves the finite integral and its limit is one by exponential decay. Absolute interchange follows from ∑1/n⁴ and ∫dν/t² finite. The alternating fourth-power sum is (1−2/16)π⁴/90=7π⁴/720. For example Parseval applied to x² on [−π,π] with cosine coefficients 4(−1)ⁿ/n² and mean π²/3 gives π⁴/5=π⁴/9+8∑1/n⁴. Combining with [the current integral](../current/README.md) yields

    lim_{b→0} Θ(b)/b⁴ = (4/π) ∫₀^∞ w(e) de/e⁵
                        = 49/(72π²) ∫₀^∞ R(S) dS/S³.

Here R(S) is normalized absorptive current response. [Poles.trace](Poles.lean) verifies the prefactor. The base electric integral is .0003868349311 and predicts magnetic coefficient .0004925335316. These integrated identities require the specified scalar determinant, real subtractions, common charge and absence of independent quartic field terms. Three electric settings alone do not measure either full integral.

**Boundary.** Eight Lean theorems and four Z3 checks cover local reductions. The contour choice, determinant interpretation, interchanges, Taylor majorants and open-channel physics are analytical outside Lean. During compilation the inverse power simplification and integral syntax needed explicit rewrites. No source depletion, finite-pulse correction, plasma feedback, observed decay, dynamical geometry or order-level quantum vacuum is inferred. Duration and length enter as background four-volume, proper-time parameter and field calibration. A fundamental metric remains allowed.
