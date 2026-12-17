# A rapid color instability encounters a particle-number problem

**In the reversible shell model, even an empty-bath source plus a growth eigenvalue of 1865 H transfers less than 5×10⁻²⁰ of the active energy in 160/mσ.** On longer intervals the single-momentum approximation encounters screening while the visible fraction is still tiny. Allowing arbitrary momenta leaves a different constraint. If 95% of the initial angular energy is in weakly resolved color, over 99.5% of the initial particle count must remain outside color or disappear. This distinguishes thermalization from the onset of a reaction.

[Design](design.md) · [Spectrum extension](screen.md) · [Arb and Z3](screen.py) · [Certificates](screen.log) · [Kinetic test](shell.py) · [Numbers](shell.log). Run `bash replay.sh`. The moment and rate arguments are analytical. Arb evaluates their constants. Z3 checks four reduced exclusions and a number-budget witness. ODE tests are numerical. No pre-existing heat bath is assumed.

## Screening without specifying a cascade

Use the [earlier gas stress](../../LAW-0268/visible/README.md), with p=4529.66 GeV, ρ=.5 G⁴, G=1555848.307 GeV and initial angular share h. The active energy density and number at launch are hρ and hρ/p. Take fixed αₛ=.06 and gₛ²=4παₛ. For a massless isotropic parton model use the electric screening diagnostic

    m_D² = (gₛ²/4) Σᵢ Cᵢ ∫ d³k/(2π)³ fᵢ(k)/k,

summing over color, polarization, species and antiparticle states, C_g=3, C_q=4/3. This is twice the gluon asymptotic mass squared in [Kurkela and Mazeliauskas, Eq. 3](https://arxiv.org/pdf/1811.03068#page=3), with the [pure-glue convention, Eq. A8](https://doi.org/10.1140/epjc/s10052-025-15040-w). For six equilibrium flavors it gives 2gₛ²T². These are leading weak-coupling expressions. Use the diagnostic as a self-consistency check on a particle calculation and stop trusting that calculation when the hierarchy fails. It is not a bound on confining or strongly occupied QCD.

For the color sector Cauchy gives (∫f)²≤(∫kf)(∫f/k) and thus

    m_D² ≥ gₛ² n_c²/(3ρ_c).
    m_D ≤ η ρ_c/n_c  implies  n_c ≤ (3η²/gₛ²)^(1/4) ρ_c^(3/4).

η=1 is permissive. The .3 stress requests more separation. The mean momentum test can miss softer populations. Let r be the fraction of the active energy in color and y the corresponding fraction of the initial number, comparing comoving radiation and comoving counts. For massless redshifting distributions the expansion cancels,

    y ≤ b r^(3/4),     b=[3η²p⁴/(gₛ²hρ)]^(1/4).

At h=η=1, b=.004890. If each converted quantum carries p, so y=r, then r≤5.72×10⁻¹⁰. Even without that assumption r=.95 forces y≤.004706 and mean color momentum ≥914.5 TeV, quoted after undoing expansion. If only angular and color particles participate and only 2↔2 reactions operate, the surviving angular mean is at most 227.6 GeV. A cascade carrying energy to high momenta must also soften the majority by number. These thresholds change with h. At h=.01 and η=1 the color mean still has to exceed 289 TeV for r=.95 of that component alone.

For h=1 suppose the 95% color share then fully thermalizes into g visible states and all remaining angular particles decouple, with neither extra entropy nor later number change. The visible temperature in initial momentum units is [30rρ/(π²g)]^(1/4). The angular yield is at least .995 ρ/p divided by (2π²/45)gT³. Using the [earlier 3.72875 meV and .44 eV benchmarks](../../LAW-0268/visible/README.md), even the rest mass alone represents at least .780 or .678 of the dark matter reference, rounded, for g=106.75 or 187.25. A mean momentum redshifted below the mass does not guarantee a cold distribution for every particle. The prior .151% share would require retaining only .00193 or .00222 of the original number. Inelastic production and absorption, massive states, other sectors taking the excess particles or late entropy could invalidate this inference. Relic erasure needs a kinetic explanation even if the energy requirement is met.

## A conserving competition on one energy shell

Assume a radiation background with all momenta represented by p exp(−n), n=ln(a/a₀). The remaining fraction 1−h is inert radiation. Normalize angular, gluon and total quark plus antiquark counts x,y,z to hρ/p at launch. Counts are comoving, so x+y+z=1 also conserves comoving energy in this approximation. Take equal occupancies within each group, with one effective cell volume w(2p)³/(6π²) per internal state, w=1 or .1. This is a finite resolution choice. Define

    Z=6π²hρ/[w p (2p)³],   f_a=Zx,   X=f_g=Zy/16,   F=f_q=Zz/72.

Start with x=1. The [inherited angular pair source and two secondary processes](../../LAW-0268/visible/README.md) have dimensionless prefactors S=6.909×10⁻¹², A=954.16, B=920.59 at h=1 and n=0. Add a g↔g g in the hard angular interval v=−t/s between 1/4 and 3/4. For d=αₛ/(2πf), [Graf and Steffen, Table I](https://arxiv.org/pdf/1008.4528#page=2) with crossing, initial spin and color averaging, and identical final gluons gives

    σ=3αₛd²/8 ∫ (1−v+v²)²/[v(1−v)] dv = 3αₛd²/8 [2 ln 3−1+11/96].

This adds D=ρσ/(pH₀)=1877.51, H₀²=ρ/(3M²). With the coefficients below understood to scale as h exp(−n) except S scaling as h exp(−3n), take net forward currents per e-fold

    J₀ = S (x−y/16)(x+y/16+2xX),
    J₁ = A [x y (1−F)² − 16(z/72)²(1+Zx)(1+X)],
    J₂ = B z (1−F)(x−y/16),
    J₃ = D y (1+X)(x−y/16).
    y′=J₀−J₁+J₂+J₃,     z′=2J₁,     x′=−y′−z′.

J₀ counts both final gluons. The identical initial pair factor cancels the factor two. For example its occupation difference before cancellation is x²(1+X)²−(y/16)²(1+Zx)². The same reverse-reaction construction yields the remaining terms. All currents vanish at Zx=X with F=X/(1+2X). The physical simplex including 0≤F≤1 is invariant by boundary signs. The kinetic model enforces exchange and backreaction on the angular count. It omits real momentum redistribution and coherent scalar dynamics. In the limit of negligible S and visible occupations the positive eigenvalue of the y,z system increases from 931.60 to 1865.21 in H units at h=1 on admitting J₃. A collinear pure angular beam has no pair seed as shown in the parent and remains dark in the homogeneous zero-source model.

### Exclusions within this closure

* Drop J₃ as in the earlier two-process feedback and set Y=y+z/2. Then Y′=J₀+J₂ regardless of the pair turnover J₁. Since z(1−F)≤18/Z, one has Y′≤S(1+ZY/8)+18B/Z. Integrating the decaying prefactors to infinity gives y+z≤exp(hS₀Z/24)(hS₀/3+18hB₀/Z)+36/Z, where subscript zero denotes h=1 launch values. At w=h=1 this is 3.272×10⁻⁷. The all-time formal comparison fails as a physical extrapolation if the spectrum or rates change. The added gluon channel explicitly breaks the quark bottleneck. An initial arithmetic estimate 3.4×10⁻⁸ for the ceiling was too small and corrected after the Arb run.
* Include all channels. Let R=y+z and test up to R=10⁻¹⁰. Then R′≤S₀+L R with L=S₀Z/8+A₀+D₀(1+Z×10⁻¹⁰/16), using B₀≤A₀+D₀ and h≤1. For w≥.1, Z≤5.152×10¹¹. Over Δt=160/mσ, Δn≤H₀Δt=7.168×10⁻⁹. The exponential comparison stays below 4.953×10⁻²⁰ from empty or 1.000064×10⁻¹² from a 10⁻¹² seed and thus closes the assumed ceiling. Arbitrary internal color exchange preserving R leaves this argument intact. These are bounds on the specified channels and rates. The direct doublet source, additional charged operators and soft channels were not bounded.

## When to stop the numerical evolution

For each shell approximate m_D²/p_phys² by gₛ²hρ(3y/4+z/3)/p⁴. Cases 0 and 1 omit and include J₃. Case 2 also imposes infinitely fast g g↔q qbar equilibration via F=X/(1+2X), evolving R by its original sum equation. A suppression stress multiplies every net rate by [1+m_D²/p_phys²]⁻². This preserves balance and mimics a screened propagator, without claiming the correct plasma kernel. [Outputs](shell.log) stop at the selected ratio or six e-folds. Tightening solve tolerances by 100 checks convergence.

| h, w | Model | n at m_D/p=.3 | R there |
|---|---|---:|---:|
| 1, 1 | Original | .009187 | 3.64×10⁻¹¹ |
| 1, 1 | With multiplication | .004693 | 3.16×10⁻¹¹ |
| 1, 1 | Also suppressed | .004790 | 3.16×10⁻¹¹ |
| 1, 1 | Also fast equilibration | .007228 | 4.16×10⁻¹¹ |
| 1, .1 | With multiplication, suppressed | .004633 | 3.09×10⁻¹¹ |
| .01, 1 | With multiplication, suppressed | 1.311 | 3.16×10⁻⁹ |

The estimated onset is conditional on deconfined hard particles even at tiny density. Confinement, hadronization and a large initial angular occupation make that assumption doubtful. The high-energy tail needed for efficient conversion can cross charged thresholds and invalidate the local anomaly vertex. A useful next observable is the joint evolution of the energy density, comoving number and inverse momentum moment, with hard splittings and inverse merging evaluated on the measured distributions. Neither an exponential in particle counts nor a pressure near one third fixes visible entropy. This test uses supplied expansion, an external mass for the time interval and physical momenta for lengths. A record-equivalent fundamental metric remains allowed.
