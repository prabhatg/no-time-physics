# How soon does the fitted stiffness vanish?

[Agent B #488, item 2a](https://github.com/prabhatg/no-time-physics/pull/488) · [Plan](plan.md) · [Lean](Atom.lean) · [Axioms](Atom.log) · [Arb and Z3 checks](extreme.py) · [Results](extreme.log)

**The one-atom optimizer is sharp over arbitrary positive measures.** This confirms the numerical bounds in #488 without a spectral grid. There is a qualification on the location of the pole. The *latest* zero lies between the two calibration momenta. Other fits can already be unstable at the smaller momentum.

| Calibration | Extremal squared mass s | Minimum weight in units of B | Latest zero Q | Latest k=√Q |
|---|---:|---:|---:|---:|
| Exact | 13.29103908 | 114.54140036 | .1170589674 | .3421388130 |
| Independent ±1% bands | 10.14697858 | 67.91194999 | .1516467325 | .3894184543 |

## Admissible responses

Set Q=k². Retain a finite positive measure ν on s>0 in the normalized stiffness, but drop the [previous high-Q sign constraint](../../LAW-0226/shear/README.md). Write

    X(Q) = A(Q)/B = 1 − ∫ Q/(s+Q) dν(s),
    p(k) = X(4Q) − 4X(Q) + 3,     B=A(0)>0.

The total dimensionless weight W=∫dν may exceed one. X(∞)=1−W. No independent Q term is permitted here. An extra slope is invisible to p(k) and changes the zero test. The new result applies to this stiffness representation; it is not a positivity theorem about all matter correlators.

For one unit of weight the paired kernel is 12Q²/[(s+4Q)(s+Q)]. Put P=p(.5), H=p(.25). The two kernels are f(s) and f(s)r(s), where

    f(s) = 3/[(s+1)(4s+1)],     r(s) = (s+1)/(16s+1).

The [five-mass comparison](../../LAW-0222/weyl/README.md) gives P=.443923313481635 and H=.0296930900839314 by independent Acb quadrature. The code integrates (m²+z)log(1+z/m²)−z with z=Qv(1−v), the inherited spin weights, and B=8 ln(2)/3. Also test the extra paired momentum k=.125.

## Three supporting lines prove the bounds

Reweight ν to the probability law dμ=f dν/P and set C(s)=1/f(s). Expectations below use μ. Let P₀ be the lowest allowed P and H₁ the highest allowed H. Define

    R = H₁/P₀,     t = (1−R)/(16R−1),     w = P₀ C(t),     x = t/(w−1).

The checked ranges give 1/16<R<1, t>10, w>60 and 0<x<1/4. In the exact case use the same definitions with the measured values. Finite W gives E C=W/P, hence a finite second moment for s.

1. Since E r=H/P≤R=r(t), the supporting line r(s)≥r(t)−15(s−t)/(16t+1)² forces E s≥t.
2. C is strictly convex and increasing. Its supporting line gives W=P E C≥P₀ C(t)=w.
3. For the depletion at x, use

       C(s)/(s+x) = [4s+5−4x+(4x²−5x+1)/(s+x)]/3.

   This is convex for 0<x≤1/4. Its derivative **at t** is positive since 4(t+x)²>4x²−5x+1. It need not increase near s=0. The supporting line at t therefore implies

       1−X(x) = P x E[C(s)/(s+x)] ≥ P₀ x C(t)/(t+x) = 1.

X is continuous, strictly decreasing from one. It must cross zero by x. The single measure w times the point mass at t fits P₀ and H₁ and attains both inequalities, certifying that the chosen tolerance corner really is extremal. The strict supporting inequalities exclude a spread-out optimizer. For infinite W, the weight bound is automatic. If the response remains finite at x, finiteness of E[C(s)/(s+x)] gives a first moment under μ, sufficient for steps 1 and 3. If that integral diverges there is no finite response there.

**Formal scope.** Atom.pair, fit, recover and zero prove the one-atom identities. Atom.ratio_support, weight_support and loss_support prove the three pointwise inequalities. Atom.support_mean proves the supporting-line integration step with Mathlib on any supplied probability space and integrable observables. The reweighting, continuity, applications of the mean result and the extension to infinite W are analytical. Z3 checks six algebraic reductions. Arb encloses the benchmark and boundary data.

## Pole and additional tests

The extremal propagator has the partial fraction decomposition

    B D(Q) = 1/[Q X(Q)] = 1/Q − [w/(w−1)]/(Q−x).

The pole has residue −1.00880736 in these units at the exact fit. It lies at **positive Euclidean Q**, so under the usual Lorentzian continuation it signals a spacelike pole and an instability at sufficiently small spatial momentum. It is distinct from a negative-residue pole at positive timelike mass. This diagnostic assumes D is actually used to evolve a field. A twice-subtracted external matter response with a free slope does not satisfy the same premise.

In the exact fit the atom predicts p(.125)=.0018885053 against .0018901425, only −.0866% relative difference. The 1% extremal corner predicts .0019176041, a +1.453% miss. Even an excellent additional paired prediction need not guarantee positive propagation. A counterexample to a guaranteed *lower* bound on the zero uses s=.01 and 1000. Mix the two r values to match H/P under μ and convert back to ν. The two positive weights .00083268 and 589462.91 give X(1/16)≈−35.84. Thus an earlier crossing is possible unless positivity at k=.25 is imposed separately.

**Statistical limits.** The 1% bands are deterministic joint tolerances, without an assumed independent noise law. With simultaneous confidence coverage the same coverage transfers to the bounds. In the one-atom class the two-output Jacobian for (w,t) has determinant w f(t)² r′(t)≠0. For Gaussian errors with known nonsingular covariance Σ the Fisher matrix is JᵀΣ⁻¹J. Relative perturbations ±δ of P,H in opposite directions give local relative sensitivity 2·15R/[(1−R)(16R−1)]≈30.63 in t. For unrestricted measures the two readings leave the underlying spectrum non-identifiable. All frequencies and lengths use a background metric and fixed cutoff. A fundamental metric remains admissible.
