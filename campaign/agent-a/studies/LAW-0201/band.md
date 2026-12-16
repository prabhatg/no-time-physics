# The massless pole alone prices a charged signal

**Proved finite implication, certified inequalities under a path expansion.** This extension of the [independent recoil audit](transfer/README.md) removes its need for a positive contact at infinite frequency on the isotropic lattice. It changes the interpretation of the contact–gravity bound. The absolute charge failure can occur in ordinary Gaussian Maxwell theory, so it is crucial to measure a difference that removes the reference cost before treating this as evidence against a specific gravitational mechanism.

[Forecast](band-plan.md) · [Mass extension](mass-plan.md) · [Lean](Joint.lean) · [Z3 and Arb](band.py) · [Results](band.log)

## Test and normalization

Work on the four-dimensional infinite Euclidean lattice at equal pitch a in units of the physical mass inverse. Use compact parallel transport of unit charge, noncompact Gaussian field, no feedback from the two quenched tags, and nearest-neighbor scalar walks with nonnegative mass squared. Read a propagator closed by a fixed Wilson return contour independent of the path, or the averaged squared propagator of the two tags before neutral resummation. E is an energy visible with positive weight in that record, including the entire reference, without a perimeter or mass subtraction. No claim about an isolated charged mass follows.

For conserved loops assume transverse covariance D(X)≥q/X with q=e²>0, X=Σ 4sin²(akᵢ/2)/a². This holds for a massless pole of residue q plus a nonnegative remainder. Alternatively it follows from 0<Z(X)≤Z(0)=1/q, D=1/(XZ), including constant Maxwell stiffness. The covariance includes all copies. A zero-mode prescription as in the transfer calculation is required. At nonzero lattice momenta

    X≤16/a²,     D(X)≥q a²/16.

A scalar inverse Z=(1+X)/q defeats this premise at the upper edge. It gives D=q/X−q/(X+1) with a negative massive residue. Z3 checks the counterexample. The bound also need not apply to non-Gaussian fields with the same two-point function. It uses their entire loop characteristic function.

## Switching test

For integer closed link current J, the Gaussian factor is ≤exp(−q Σ J²/32) by Parseval. The [two-step path proof](transfer/README.md) marks independent turns in blocks separated by four levels on an axis. A turn occurs in 48/64 cases and at most one of two equal-length alternatives can avoid net current on a marked edge. The freely summed walk suffix has weight ≤1 by the four-dimensional massless bound. Thus at displacement n the normalized kernel is bounded by θ^floor(‖n‖∞/4), where

    θ=1−3[1−exp(−q/32)]/8.
    aE ≥ −log(θ)/4 ≥ 3q/[32(32+q)].

Momentum projection costs at most a polynomial in temporal extent. Positive spectral weight at a lower energy would violate this exponential envelope. Consequently

    (3−32aE) q ≤ 1024aE.     In particular q ≤ 1024aE if 16aE≤1.

[Joint.band](Joint.lean) proves the second implication on a cleared rational grid and [Z3](band.py) checks the first over reals. The analytic inequalities are −log(1−x)≥x and 1−exp(−x)≥x/(1+x). Lean [Hops](transfer/Hops.lean) covers the finite switching steps. The stochastic path expansion is an analytic reduction.

**Certified.** At q=1/8 the lower bound −log θ/(4a) is in [.7490847711,.7490847712] at a=2⁻¹¹ and [1.4981695423,1.4981695424] at 2⁻¹². These are bounds, so the second excludes unit energy while the first is inconclusive. The [calibrated positive vertex](positive/README.md) gives the same dyadic crossing. Target, vertex, pole and atom endpoints in band.log use 10⁻¹⁰ ticks.

## A mobile composite can survive this exclusion

**Exploratory calculation after the bound.** For q≥1/8 the same θ is below exp(−4/3000). Also impose axis exchange and reflection symmetry, unit bare tag mass, the path weights of the transfer audit, and an adjustable inverse neutral contact in the averaged bubble. Then V(n)≤2 exp(−‖n‖∞/3000) uniformly as a decreases. Opposite coincident paths have exactly zero net current. All path averages are nonnegative. Consequently the common dimensionless second moment satisfies M₂≥2/9⁴ from one hop in each time direction. For P≤2 and E≤3, put α=1/6000, Uⱼ=160 exp(α)(j+3)!/α^(j+4). When 4a≤α, the shell sum gives

    B(P,E)=M₀+a²M₂(E²−P²)/2+R,    |R|, |∂_E R|≤R₄=(4a)⁴ U₄/24.

Tune the inverse neutral cost to B(0,m). For E<m the absolute cosine bound excludes a crossing. Near E=√(m²+P²) the derivative is positive and the interval |E²−m²−P²|≤4R₄/(a² M₂) brackets a root by opposite weak signs, once the interval lies inside (m,3) and R₄<a² M₂/2. [Arb](band.log) bounds this squared-shell error by 2×10⁻¹² for a≤2⁻⁸⁸, m=1.50 and 1.99, P=1 and 2. The tuned relative offset from M₀ is below 10⁻¹⁸. This very fine sufficient pitch reflects a conservative bound. It is no estimate of a physical cutoff. At every fixed finite q>0 the same limiting argument works with a q-dependent exponent.

The speed comes from equality of the four input pitches and the isotropic moment. The resummation changes the observable. It need not contain two visible constituents with a measurable dressed threshold. A pole fitted this way cannot certify a moving binding energy.

## How gravity entered, and why it was unnecessary for the stronger bound

**Certified under the stress dispersion hypotheses.** Consider an arbitrary positive mixture of the [physical on-shell prescription](positive/README.md), at masses 1≤t≤u with common form factor within each balanced component. Write dμ(u,t) for the positive combined cut, M=∫dμ, J=∫dμ/u, T=∫(t/u)dμ/J. Here t is mass squared. With no bare photon term C=2π²/(NM), q=8π²/(NJ). The stress moment fraction is

    v=∫(1−t/u)dμ/M = 1−4CT/q.
    2πG v ≤ 3C.

The inequality uses nonnegative tensor inverse at high momentum with the twice-subtracted stress dispersion and no extra higher-derivative terms. It allows stronger Einstein stiffness than saturation. The contact version of switching gives C(3−32aE)≤64a³E. For 16aE≤1 set r=64a³E. Then C≤r and either G≤r or q<8Tr. Indeed q≥8TC implies v≥1/2 and G≤3C/π. [Lean](Joint.lean) proves the T=1 grid implication and [Z3](band.py) checks the extension. Fixed G and q would require v→0 and a diverging charge-weighted mean squared mass.

**Control.** A single positive spectral atom per copy with N=1, C=a³, u=1/(32C), t=u(1−C), M=2π²/C gives q=1/8 and G=3/(2π) at saturation. It exploits precisely that heavy-mass loophole in the contact argument. It abandons the unit threshold. At a≤2⁻⁸ on the tested grid its four running changes are below 1% of the unit-mass reference values. This is a spectral countermodel, with no scattering construction. Even this atom obeys the finite-band exclusion above if used for the same Gaussian probe.
