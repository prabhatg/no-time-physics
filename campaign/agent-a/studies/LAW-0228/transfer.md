# Can one matter response predict how a null ray bends?

[Protocol](plan.md) · [Follow-up](followup.md) · [Lean](Transfer.lean) · [Numerics](spectra.py) · [Results](spectra.log) · [Clock comparison](clock.md)

## What is supplied

Work in units c=ℏ=1 with external mass unit μ. Use dimensionless momenta in μ and lengths in 1/μ throughout. Take Gμ²=2π/B, B=8 log(2)/3 from the [parent](../LAW-0227/response.md). These are model parameters. No physical conversion or gravitational measurement establishes them. Set Q=k² in the Euclidean response. Write

    X = 1 + c₁Q + Q²∫dν(s)/[s(s+Q)],   s>0,   dν≥0.
    p(k) = X(4Q)−4X(Q)+3.
    P=p(.5)=.443923313481635, H=p(.25)=.0296930900839314,
    J=p(.125)=.00189014247736816.

These finite decimals are synthetic targets. The five-mass case uses dν/ds=Σᵢ[Sᵢvᵢ⁵+Dᵢvᵢ³(5−2vᵢ²)]/(30 B), vᵢ=√max(0,1−4xᵢ/s). Squared masses x=(.5,1,2,4,8), complex scalars S=(64,0,84,0,2), Dirac D=(0,64,0,11,0). In particular the density is at most 12.5/B. Neither an arbitrary higher contact Q² nor an unknown spatial smearing is innocuous for p. Both must be fixed before using this test.

## A candidate exchange law and its price

Propose **the same positive weight dν** in the gravitational response to conserved traceless sources. With an ultraviolet cutoff,

    Dg=(2−X)/Q = 1/Q + ∫dν/(s+Q) − c₁ − M,     M=∫dν/s.

This is a new matching postulate. It fixes how the source couples to each intermediate state. The opposite assignment X/Q gives negative massive residues. For the five-mass spectrum M diverges logarithmically. Keep the subtracted expression, or take the limit only at separated points. For any fixed finite slope, X tends to +∞ as Q grows in this continuum, so the displayed Dg cannot be an everywhere positive unsubtracted propagator. A contact-free positive finite tower is possible with c₁=−M. A gapped tower alone has no massless pole. Long-range gravity is still put in.

This expression also occurs in a first order expansion of 1/(QX). That rationale fails as a uniform precision argument. The relative error is (X−1)² wherever the inverse exists. The triangle inequality on P forces at least one error ≥(P/5)²=.0078827163 at k=.5 or 1, for every slope. At a zero of X the inverse itself fails. For the single fitted pole at c₁=−M this happens at k≈.342. The new exchange is an independent linear model. The [earlier inverse obstruction](../LAW-0227/extreme/README.md) remains.

**Existence and identifiability.** For a finite quadrature with dνᵢ=sᵢwᵢ introduce free positive transverse modes with kinetic operators Q+sᵢ, and a separate massless mode. Couple a record source f to Σ√wᵢ Qhᵢ and a traceless gravitational source to h₀+Σ√(sᵢwᵢ)hᵢ. Gaussian exchange plus the specified local contacts gives the two responses. In real time each massive mode obeys a driven oscillator equation with squared frequency k²+sᵢ and retarded boundary condition. This models the projected linear channel. Nonlinear constraints, interactions and universal coupling to traceful matter remain open.

For a single mode the residue matrix has rank one. At Q=−s the mixed residue divided by the record residue is −1/√s in the displayed orientation. Reverse the coupling to reverse its sign. For the fitted s=13.29103908, weight 114.54140036, the [parent pulse](../LAW-0227/response.log) at k=.5, duration 2, read at 3, gives 155.6807759 in the record. The mixed tail must have magnitude **42.7027181** with this calibration. Splitting a degenerate pair and rotating the source vector leaves each diagonal unchanged while giving any mixed value between the two signs, including zero. This requires coherent linear measurements with source phases fixed. A small extra mass coupled to gravity alone leaves every matter test unchanged and removes the force ceiling. A finite real polynomial dressing of the record mode would need its square to equal s at Q=−s over a continuum. Polynomial identity extended to s<0 forbids this. This excludes only that scalar local dressing.

## The exterior prediction

For an impulsive source of positive energy E, let F denote the integrated metric profile divided by 8GE. Choose the decaying massive Green functions, no added harmonic tides and a common logarithmic reference radius. In two transverse dimensions the massless Green function is −log b/(2π) and the massive one K₀(√s b)/(2π). In the sign convention of [the phase test](clock.md), outside the point source

    F(b)=log b − ∫K₀(√s b)dν,        z=√s b,   k₁(z)=z K₁(z),
    A=b F′=1+∫k₁(z)dν,              ΔF=A′/b=−∫s K₀(z)dν.

A is inward kick divided by its massless value. The Laplacian gives the trace of the tidal response, with integrated Ricci component 4GE ΔF. Positive exchange strengthens deflection while giving a **negative exterior trace**. One transverse component alone does not measure this sign. If the metric is universal this differs from ordinary Einstein vacuum outside the source and would require negative exterior null stress in the ordinary Einstein equation. It does not imply a negative source energy in the modified exchange law. Local contact terms drop out only off the support.

## A sharp two-reading bound

Define f(s)=3/[(1+s)(1+4s)] and L(s)=(1+s)(1+4s)(1+16s). Direct substitution gives P=∫f(s)dν, H=∫f(4s)dν and J=∫f(16s)dν. The cancellation 16H−P=45∫dν/L(s) is exact.

For d≥10, k₁(d√s)≤1/L(s). Here is the analytical step behind the [formal integral comparison](Transfer.lean). Use the [Bessel integral](https://dlmf.nist.gov/10.32.E9) and [recurrences](https://dlmf.nist.gov/10.29). Integration by parts with (cosh t−1)/sinh t=tanh(t/2) gives

    K₁−K₀=∫₀^∞ sech²(t/2) exp(−z cosh t) dt/(2z) ≤ K₀/(2z).
    (log k₁)′=−K₀/K₁ ≤ −z/(z+1/2).

For each a=1,2,4 the log derivative of 1+a²z²/d² is at most z/(z+1/2) times (a/d+a²/d²), by 2azd≤d²+a²z². These coefficients sum to ≤.91. The product k₁(z)L(z²/d²) decreases from 1. Integrate, then rescale s by four for the second pair.

| Closest gap d | Bound on extra fraction | Central | Independent ±1% worst case |
|---|---|---:|---:|
| ≥10 | (16H−P)/45 | .00069258062 | .00089680568 |
| ≥20 | (16J−H)/45 | .00001220422 | .00002552319 |

Each row maximizes its own combination. The worst H has opposite directions in the two rows. A common multiplicative calibration scales each cap directly. These are deterministic ranges, without an observational confidence interpretation.

For a positive source within radius R, d=b−R. The outward derivative of each logarithm is positive at b>R, and its massive correction is exactly that derivative times k₁ at the true separation. This proves the same relative bound pointwise against the actual massless profile and for the angular mean against 1. A radial phase difference integrates the bound over the path. More generally use the two endpoint distances for each source point, bounding the correction by the cap times their absolute log ratio. The angular mean of K₀ picks up I₀(√s |X|) per source point by the [addition theorem](https://dlmf.nist.gov/10.44). A uniform disk gives 2I₁(√s R)/(√s R). [Numerical checks](spectra.log) include disks and off-axis profiles.

**Sharpness with just P,H.** Put atoms at x=10⁻ʲ,y=10ʲ. Interpolate H/P between r(x),r(y), where r=f(4s)/f(s)=(1+s)/(1+16s). Assign the two resulting fractions of P divided by their f values as weights. The light weight tends to (16H−P)/45, the heavy one grows as y² but its kick dies exponentially at each fixed d. This proves a supremum. The sequence spends unbounded M and fails J, approaching .00380370 instead of .00189014 at central inputs. One cannot call the first row sharp with all three observations.

If M≤10, the representation k₁(z)=∫₀^∞ exp(−t−z²/(4t))dt gives k₁≤4/(e z²)<2/z², hence an independent bound 20/d². For support s≥2, monotonicity of the product above improves the first cap by a factor ≤891 k₁(√2 d)≤1782 exp(−d), using t/2+z²/(4t)≥z/√2. At d=10¹² the base-10 logarithm of the excess is below −4.34×10¹¹. These stronger assumptions remove the light-pole loophole.

![Extra fractional kick at fixed impact parameter](figure.svg)

At b=10 the five-mass integral gives 1.91×10⁻⁸ and the fitted single pole 1.29×10⁻¹³. The lines connect numerical evaluations. Near the source large ratios can also invalidate a small-perturbation interpretation. No strong-field solution follows from these numbers.
