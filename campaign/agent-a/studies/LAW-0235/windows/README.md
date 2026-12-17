# Two force windows and an unstable lunar orbit

[Protocol](plan.md) · [Transfer and statistics](windows.py) · [Log](windows.log) · [Orbital follow-up](extension.md) · [Arb check](orbit.py) · [Certificate](orbit.log) · [Agent B #504](https://github.com/prabhatg/no-time-physics/pull/504)

**The unscreened nucleosynthesis example fails even a circular-orbit test.** The recombination and later examples fail the short-distance light versus acceleration comparison if unscreened. Moving to a sufficiently short range can evade both local tests. A torsion-balance surrogate suggests a mass of order 13 meV or higher on that side. All statistical scores below condition on specified response functions. The screening profile in this challenge is a hypothetical competitor. Its use does not establish a nonlinear solution.

## Fixed normalization matters

The [flat propagators](../../LAW-0230/gravity.md) give two additive attractive Yukawa terms relative to the distant Newton potential. Write p=.0086543123993, r=1−2p, λ=ℏc/m. The strengths are 2/(3p) and 2r/(3p) at ranges λ and √r λ. Their sum α=152.73244 gives a **total** short-distance factor of 153.73244. The short-distance value of γ is (2+p)/(4−p)=.5032524. For a millielectronvolt mass the gravity laboratory's macroscopic calibration is on the long-distance side. For very light unscreened modes a common local acceleration enhancement can be absorbed into GM, but the predicted light delay at that GM still changes.

[Cassini](https://pubmed.ncbi.nlm.nih.gov/14508481/) measured γ−1=(2.1±2.3)×10⁻⁵. The Gaussian Fisher information for constant γ is 1.89036×10⁹. The unscreened light-mass offset would be over 21000 quoted errors from the measurement. Extrapolating a Gaussian that far only illustrates gross incompatibility. It does not give reliable odds in the tails. At millielectronvolt masses, solar grazing-ray separations from the source exceed the massive ranges and the massless pole gives γ=1.

## A calibration-insensitive lunar test

Let d be orbital separation and uᵢ=d/λᵢ. In the linear unscreened two-body law the force multiplier is F=1+Σ αᵢ Qᵢ(1+uᵢ) exp(−uᵢ). For separated spherical positive mass profiles Qᵢ is the product of two normalized mass averages of sinh(s/λᵢ)/(s/λᵢ), where s is internal radius. This follows by angular integration of the Yukawa kernel. Qᵢ≥1, with uniform sphere factor 3(z cosh z−sinh z)/z³ at z=radius/λᵢ. Differentiate Ω²=GM F/d³ at fixed masses. The radial epicyclic frequency obeys

    κ²/Ω² = 4 + d ln Ω²/d ln d
            = 1 − Σ αᵢ Qᵢ uᵢ² exp(−uᵢ) / F
            = [1 − Σ αᵢ Qᵢ (uᵢ²−uᵢ−1) exp(−uᵢ)] / F.

For d=3.844×10⁸ m and 2≤d/λ≤9 both arguments lie between 2 and 9.08. The numerator kernel increases up to 3 then decreases. Arb verifies that α times even its smaller endpoint exceeds 1.259. Hence κ²<0 throughout this band for every such pair of spherical profiles. The band extends from approximately 1.027×10⁻¹⁵ to 4.620×10⁻¹⁵ eV. At the parent example 4.23×10⁻¹⁵ eV the ratio is −.95751 for points or −.96042 for uniform spheres of Earth and Moon radii. The premise of a small extra precession already fails. This is a sign result on the force model, independent of mass calibration. It is not an ephemeris fit and presumes linear response, rigid spheres, no screening, a nearly circular isolated orbit and negligible tides. Neither all BBN mass choices nor the full interval between windows are tested by this one band.

For weak perturbations the relative apsidal rate is 1−κ/Ω. [Hofmann et al., pp. 2–3](https://ilrs.gsfc.nasa.gov/lw18/docs/papers/Session9/13-04-02-MuellerJM.pdf) report α=(−.6±1.8)×10⁻¹¹ at 380000 km in their joint geodetic fit. Treating the displayed width conservatively as one sensitivity unit gives Fαα≈3.09×10²¹ **at that range only**. The authors flag strong correlations and quote inflated formal errors. For the screening exercise instead use a zero-centered apsidal residual with σ_L=8×10⁻¹², half the older [95% benchmark](https://public.gettysburg.edu/~bcrawfor/physics/5thforce/annurev-adelberger-inverse-sqlawtests.pdf), and repeat at twice that width. The corresponding linear Yukawa Fisher at 380000 km is 5.41×10²⁰. Do not combine the two lunar summaries.

## Laboratory response and parameter volume

[Lee et al., Fig. 5](https://arxiv.org/pdf/2002.11761#page=4) measured separations down to 52 μm, reporting a 95% range ceiling of 38.6 μm for unit strength. The plotted crossing near strength 150 is broadly between 10 and 20 μm. The full patterned detector response and nuisance covariance are missing here. Use one **synthetic** null torque contrast with σ=.5 in units of the unit-strength 38.6 μm response. For λ in μm set

    t(λ)=(λ/38.6)^n exp[−52(1/λ−1/38.6)],
    t_eff=[t(λ)+r t(√r λ)]/(1+r).

The power n=2 models the force per area of thick parallel slabs, n=3 an energy per overlap area with fixed angular harmonic, n=4 a steeper sensitivity control. The model is local to the short window. A torsion balance actually fits multiple harmonics and geometries. A 2σ proxy crossing solves α t_eff=1. The numerical results are indicative scales, not revised published limits.

| n | λ at crossing in μm | m in meV | Fαα at 10 meV | Short prior fraction passing 2σ | Z_short/Z_Einstein |
|---:|---:|---:|---:|---:|---:|
| 2 | 12.63 | 15.62 | .01997 | .408 | .366 |
| 3 | 14.89 | 13.25 | .005175 | .480 | .440 |
| 4 | 16.98 | 11.62 | .001341 | .537 | .499 |

Fαα=4 t_eff² at fixed mass. Freeing the range makes the two-parameter matrix rank one from that contrast alone. The long window has no separately resolved laboratory range in this surrogate. The short window gives negligible lunar and solar mass dependence.

## A screened rival and what a prior buys

Assume for comparison rV=η(r_s λ²)^(1/3), using measured Schwarzschild radii 2953 m and .00887 m for Sun and Earth. Let f=(1 AU/rV_Sun)^h and x=(d/rV_Earth)^h/3. Grant an effective solar shift g f with g=.5032524−1, and lunar force multiplier 1+x relative to a screened calibration. Then the fractional lunar shift is L=1−√[1+h x/(1+x)]. Assume the whole solar calibration responds at 1 AU. This is a sensitivity design, not a line integral through a nonlinear solution. Larger h or larger η hides more of the deviation.

For parameters (g, ln rV_Sun), with fixed radius ratio, the whitened response Jacobian has rows (X,Y)=(f,−hgf)/σ_C and (0,Z), with Z=h²x/[2σ_L(1+x)²√(1+h x/(1+x))]. Fisher entries are X², XY, Y²+Z². Z3 verifies the determinant X²Z². Cassini alone leaves a null direction. At m=1.36×10⁻³² eV and h=1.5, η=1 the entries are 1.02×10⁻¹¹, 7.59×10⁻¹² and .06684. The radius information after profiling g is Z²=.06684 in log units. At 3.17×10⁻²⁸ eV the same screen gives a lunar residual −3.21×10⁻⁸, far too large. Free η and m cannot be separated by the radius response alone.

For log-uniform m on [.004,.04] eV or [10⁻³⁴,10⁻²⁷] eV, integrate the likelihood relative to Einstein by deterministic quadrature over ln m. The short integrand is exp(−2α² t_eff²). The long integrand is exp[(2δ g f−g²f²)/(2σ_C²)−L²/(2σ_L²)], δ=2.1×10⁻⁵ and σ_C=2.3×10⁻⁵. The mass-independent summaries cancel. Put equal prior probability in the two windows. This **conditional model comparison** assumes independent Gaussian summaries. It assigns no prior probability to the untested intervening mass space.

| h, η | Long 2σ upper m (eV) | Long fraction passing | Z_long/Z_Einstein | Einstein / mixture evidence at n=3 |
|---|---:|---:|---:|---:|
| 1.5, 1 | 1.58×10⁻³¹ | .457 | .417 | 2.33 |
| 2, 1 | 4.50×10⁻²⁹ | .808 | .778 | 1.64 |
| 1.5, .1 | 4.99×10⁻³³ | .243 | .203 | 3.11 |
| 1.5, 10 | 4.99×10⁻³⁰ | .671 | .632 | 1.87 |

The baseline Einstein to screened-long ratio alone is 2.40. Enlarging upper endpoints to .4 and 10⁻²⁴ eV changes the baseline mixture ratio to 1.98. Doubling σ_L at the original prior gives 2.22. If the actual star cannot realize the long branch, giving that half of the prior zero likelihood makes the ratio 4.55. Conditioning instead on the short branch alone gives 2.27. These are prior and response exercises. A data-based Bayes factor for the nonlinear theory requires actual stable branches, source profiles, G calibration, raw ranging, torque and propagation likelihoods and a justified prior over the full mass and coupling space.

## Could a relic survive?

For m=.015 eV and an illustrative standard-radiation H=.06–.5m, H=π√(106.75/90) T²/M with M=2.435×10²⁷ eV gives T≈800–2310 GeV. These are substituted benchmark clocks. The true relation involves the abundance and calibration on that leaf. At these masses the nominal (m²M√p)^(1/3)≈37 MeV is below the inferred plasma temperature, so a weak microscopic thermal calculation needs additional physics. A **massless** wave emitted at angular frequency 100H and redshifted with conserved standard entropy, T₀=.235 meV and g_s,0=3.91, would reach about 2–6 mHz. This is an illustrative relic channel as in [phase-transition studies](https://arxiv.org/abs/2403.03723). Massive waves cannot be extrapolated by the same redshift formula. The model supplies no transition, wave amplitude, baryon violation or out-of-equilibrium yield. A relic cannot be assumed or excluded from the epoch alone.

All time and length inputs here are metric or experimentally calibrated. A fundamental metric that gives identical records remains allowed. Run **bash replay.sh** using the study's pinned environment. Numerical estimates, exact algebra controls and endpoint enclosures are separated in the logs.
