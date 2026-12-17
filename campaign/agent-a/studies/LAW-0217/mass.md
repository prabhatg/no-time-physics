# The next gravitational coefficient and the quantum spectrum

[Mass plan](mass-plan.md) · [Scale extension](scale-plan.md) · [Energy test](spectrum-plan.md) · [Lean integrals](Massive.lean) · [Lean envelope](Envelope.lean) · [Lean spectral limit](Spectrum.lean)

## Does the normalization fit the matter?

**Hypotheses for every gravity interpretation.** As in [LAW-0216](../LAW-0216/positive.md) use one prescribed scalar and transverse traceless inverse in flat four-dimensional spacetime. Take B=8 ln(2)/3, M_P²=B/(2π), t in [0,1], μ=dS/B the compact positive stress measure, M_j=∫tʲ dμ. For squared Laplace frequency Q require

    H(Q) = M₁ − J(Q),      J(Q) = ∫ t²/(Q+t) dμ.

These conventions, the spin identification and inverse action are supplied. The probability law of the sites is a separate choice. The previous Poisson Benincasa–Dowker multiplier .0652038379215 is operator-specific and is not used on a correlated process. The unweighted spatial count in a fixed four-volume is not a vacuum energy calculation.

The [91 groups](../LAW-0213/species/README.md) are unchanged. For each β=√(1−a/t) row with top U and coefficient j, integrate j tᵏ β³ using the boundary U^(k+1)β(U)³/(k+1) minus (3a/2)/(k+1) times ∫t^(k−1)β. The code evaluates these integrals by parts from J₀=Uβ−a atanh β, with the separate flat photon contribution. [Arb](constants.log) gives M₁≈.14716010421, M₂≈.06504655897, M₃≈.045556987482. Thus the positive J null weight on a saturated unit chart is .013679175774. With coordinate scale ℓ multiply this weight by ℓ². This fits the leading two-frequency difference M₂/2.

| Rate hypothesis | Chart length ℓ | Minimum nonzero timelike depth h | Test Q=(32/h)² | Necessary absolute envelope for half the deficit |
|---|---:|---:|---:|---:|
| n=B M₁ | 1.566426 | 1.107630 | 834.661 | >948666 |
| n=2B M₁ | 1.317202 | .931402 | 1180.389 | >474499 |

[Arb](intensity.log) solves n=1.63766026526…/ℓ⁴. At unit chart the intensity is 6.020596639 times the reference stress rate. Calibrating the chart this way changes the predicted threshold. Neither hypothesis follows from an action. Atmospheric, cosmological or terrestrial rate measurements were not used.

## An exclusion after fitting every lightlike contribution

**Analytical with proved limits.** Let the entire invariant causal mean of a linear response be supported on actual site displacements on the hard chart, with a free contact, locally finite total variation and absolute damping at some k₀>0. Allow signed weights and any number of internal transmissions. The contact is fixed by the limit and the full null coefficient by the [cone theorem](../LAW-0216/positive.md). After fitting, the null part of J is M₂/Q. The remaining measure is at time depth ≥h=ℓ/√2 by integer pairing. Write A₀ for its absolute variation integrated with exp(−k₀ time). Then

    |J_order − M₂/Q| ≤ A₀ exp(−h(√Q−k₀))       for √Q≥k₀,
    Q(M₂−Q J_target) = ∫ t³ Q/(Q+t) dμ → M₃ ≥ M₂²/M₁ > 0.

[Massive.residual and lower](Massive.lean) prove the integral limit by dominated convergence and the moment bound. The general lower bound is .02875137155 for these first two moments. Setting x=h√Q, the order residual is bounded above by A₀ exp(hk₀) x⁴ exp(−x)/h⁴. [Envelope.obstruction](Envelope.lean) proves the contradiction. The result covers any nontrivial positive spectrum with these finite moments. It is not a statement about low-energy accuracy or a continuum limit.

For the table require damping at k₀=1/h. At the tabulated Q the deficit M₂/Q−J_target is at least M₃/[Q(Q+1)]. To supply even half that much after exact leading calibration requires A₀≥exp(31) M₃/[2Q(Q+1)], by [Envelope.envelope](Envelope.lean). The huge cost is relative to a small difference. The deficit bounds are only 6.53×10⁻⁸ and 3.27×10⁻⁸ in the two examples. This comparison uses the mathematical extrapolation of the benchmark beyond its cutoff, with no claim of experimental access.

**Constructive removal.** Superpose an independent Poisson population of intensity m and the chart of intensity n. For chart receivers only, multiply the calibrated null coefficient by (n+m)/n, and give each timelike Poisson predecessor weight −(n+m) f(r)/(mn) in J, using the [smooth Bessel part](../LAW-0215/shells.md). Give Poisson receivers zero off-diagonal response. Averaging at a typical combined site restores the whole one-step J by independence, with finite local row variance since f is locally bounded. The charge of each transfer can be parallel transported. A second step via a Poisson middle site now vanishes. In particular the smooth part on **both** steps cannot be obtained, and Poisson receivers identify the two populations. This sacrifices universality, positivity of every weight and the single-lattice premise.

## A positive-energy obstruction even without the hard cut

**Analytical with Lean dominated limit.** Consider a raw stationary scalar two-point displacement measure with a finite nonzero onsite second moment per volume a, no other atom at zero, and offsite total variation integrable against some inverse polynomial weight. For example a simple point sample of a field with a finite nonzero onsite expectation of φ†φ has exactly this diagonal if the offsite moments define such a measure. No independence of site amplitudes is required. A forward-cone spectral condition would force pairing with every Schwartz function whose Fourier transform is supported strictly at spacelike momenta to vanish.

Choose a smooth compactly supported spacelike Fourier bump normalized so its inverse transform g has g(0)=1. The functions g((j+1)x) have the same support property in momentum space. They tend to zero away from the origin and admit a uniform bound by a multiple of the integrable inverse polynomial. Against the offsite variation include the complex polar factor in the test. [Spectrum.contact and excludes](Spectrum.lean) show that the pairing tends to a≠0 and cannot vanish for every j. Thus such raw point samples cannot themselves be an exact positive-energy continuum two-point function. This also applies to the hybrid. Contact subtraction alone does not prove a successful completion. Smearing, a different observable algebra, renormalized distributions or a continuum limit need their own tests. The previous nonforward loop and unstable poles have not been recalculated for a new interacting theory.

## Gauge and detector control

Take an actual diamond with endpoint lift product −1 and midpoints of product +1, all four other products zero. [Exact Gram check](review.log) gives primitive lifts in a unimodular span. Equal heights 3/2, endpoints separated by rest time √2/(3/2) and opposite intermediate points at half depth realize the same Gram matrix. The [extension argument](turn/README.md) gives positive probability to neighborhoods, preserving null edges. External switches isolate the two arms. Multiplication of edge phases transforms each arm only by the endpoint frames, so their ratio is gauge invariant. Changing a phase after splitting can affect recombination but cannot affect the already registered input count.

For externally matched linear modes, real arm amplitudes r,t and relative phase φ the probabilities per launch are (r²+t²±2rt cos φ)/4. Loss ports must carry 1−(r²+t²)/2, checked algebraically in [review.py](review.py) for the summed outputs. With unit amplitudes and stable zero phase the dark yield is zero. The [previous attenuation model](../LAW-0216/interference.md) gives .00229563 dark yield while common attenuation with fluctuating phase can imitate that mean. Products of simultaneous arm transmissions distinguish the two specified rivals (.03416555 versus .0625). A constant calibrated link is not a normalized photon state. The splitter, external phase, work supply, detector model and overlap are assumed. No new derivation of the Maxwell term, backreaction, detector energetics or Ward-consistent loop follows.
