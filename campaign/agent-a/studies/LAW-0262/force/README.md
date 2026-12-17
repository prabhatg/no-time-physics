# A force-class test and an independent photon discriminator

**A 25–54 μm search at strength 1/3 misses part of the proposed class.** A common phase coupling to one or two equal QCD susceptibilities and no other light field predicts one range. At the central stellar threshold, covering both sectors, the susceptibility box and both contour conventions takes about **24.15–57 μm**. A hidden dynamical angle can split the pole without changing the static response. Force and solar photon data offer a joint test that eliminates f.

[Original plan](plan.md) · [Data](knots.py) · [Windows](windows.log) · [Profiles](profile.log) · [Two-pole test](mix.log) · [Photon extension](photon.md) · [Photon results](photon.log) · [Lean](Shape.lean)

## Which measurements enter?

* [Lee et al.](https://arxiv.org/abs/2002.11761) measure a rotating attractor torque. The apparatus reached a 52 μm minimum separation. Force **range** is a template parameter, distinct from the gap. Reuse [Lee Table 11.4](https://hdl.handle.net/1773/45542) from LAW-0261, checking its 12 rows from 18 to 63 μm against the [text transcription](https://www.scribd.com/document/990433504/Lee-Washington-0250E-21241). The institutional PDF was inaccessible on this check. Log-log interpolate the absolute 95% normal interval endpoint or the positive Δχ²=6.17 contour separately. They use the same measurements. The unit-strength absolute crossing near 38.6 μm checks the convention.
* For free-streaming KSVZ-like emission [Eq. 1.1](https://arxiv.org/pdf/2410.10945#page=5) estimates a lower f of 1.0 with +.5 and −.2 theoretical variation in billion GeV. Treat S=.8, 1, 1.5 as separate scenarios on **f**, with no inferred probability weights. This assumes the same nucleon current and stellar environment. Applying a limit on the one-sector axion mass to a two-sector mass would use the wrong correspondence.
* Use [QCD matching](https://arxiv.org/abs/1511.02867) for u=χ^(1/4)=75.5±.5 MeV and the photon subtraction C=1.92±.04. The error boxes are sensitivity tests. [Arb](windows.py) propagates them by monotonicity or interval operations. Neither the interpolation nor the plasma model has a rigorous physical error band.

## Free-f class

Set f₉=f/(10⁹ GeV), h=197.32698 meV μm, K=√n u²/1000 and λ=h f₉/K. For a single pole with strength 1/3, n equal susceptibilities and no explicit mass, the allowed strip has S≤f₉≤K L/h, h S/K≤λ≤L. The upper range L is 54.03390 μm absolute or 56.97633 μm positive. Shifting all relevant ordinates by ±.0005 as a design stress gives 54.006–54.062 and 56.945–57.007 μm. This stress presumes trailing zeros. If only monotonicity is trusted, the crossings lie in 50–56 and 56–63 μm respectively.

| S | n | Minimum λ at central χ (μm) | Minimum over χ (μm) | Uniform gain over χ, absolute / positive |
|---|---|---:|---:|---:|
|.8|1|27.694|27.331|12.56 / 15.26|
|.8|2|19.582|19.326|77.20 / 96.88|
|1|1|34.617|34.163|4.80 / 5.87|
|1|2|24.478|24.157|22.93 / 28.35|
|1.5|1|51.926|51.245|1.17 / 1.38|
|1.5|2|36.717|36.236|3.82 / 4.65|

Gains are rounded up. A uniform reduction in the reported strength limits by more than three times the current value at the shortest admissible range would suffice for a null exclusion, since the limits decrease. This calculation does not assume a particular upgrade can achieve that gain. For S=.8 the target must extend below 19.33 μm. The original positive-limit guesses 28 and 80 failed.

At fixed f²=M mₚ, n=1,2 the central absolute gaps are only 1.0994× and 3.5290×. With f free, the upper limits in billion GeV for n=1 are 1.540–1.582 (absolute) and 1.624–1.668 (positive) over χ, multiplied by √2 for two sectors. The central single-sector log width under the absolute convention is .03979 for S=1.5 but .44526 for S=1. A narrow interval conditional on one stellar prescription does not derive f²=M mₚ. A different f requires a fresh cosmological calculation.

## Can the profile rank one and two sectors?

Use a common no-force likelihood. At a given λ, log-interpolate the printed best fit μ and error σ. Quadratic profiling gives

    ln L(α)/L(0) = (α μ − α²/2)/σ²,     α=1/3.

This eliminates the small drift of the rounded zero-strength fit statistic between knots. Each f contributes **one** profile value. At the reference f the values are −.258 and +.850 for n=1 and 2. For the [conditional comparison](profile.py), integrate the likelihood ratio times 1[f₉≥S] against the indicated normalized measure for each n. Never apply a second torsion contour cut. For common f priors use [.8,1.75] so both models stay within the knots even at the box extremes. This truncates the high end of the paired model. For a matched range prior use log-uniform λ on [19,63] μm and transform separately to f₉.

| S | Z₂/Z₁ log f | Flat f | Log range | Log range if preconditioned on passing S |
|---|---:|---:|---:|---:|
|.8|1.022|1.171|1.324|.932|
|1|1.180|1.336|1.613|1.022|
|1.5|7.570|7.819|15.075|5.398|

These are synthetic prior choices applied to a reconstruction of empirical profiles and a stellar indicator. Adaptive quadrature and 1,500 Arb rectangle enclosures agree for the central log-f cases. The script also varies χ. Without the stellar condition the likelihood integrals for the same range distribution coincide exactly by f₂=√2 f₁. The likelihood knows only f/√n at fixed χ. To prefer a theory one would need the torque and neutrino event likelihoods, correlated nuisance parameters, explicit priors including carrier and hidden-sector parameters, and the costs of the cosmological assumptions. This table supplies no posterior odds.

## A rival action with the same static response

Let θ couple to QCD and matter as in the card. Give a second neutral angle φ canonical scale F and add κ[1−cos(θ+φ)] to the potential. This is exploratory model building. It preserves the static visible curvature after minimizing over φ. For one visible susceptibility with c=(ℏc_light f)²/χ in squared length units, the inverse canonical mass matrix in these units is

    (ℏc_light)² (mass²)⁻¹ = c [[1,−r],[−r,r²(1+χ/κ)]],    r=F/f.

For desired squared ranges a<c<b choose r²=(c−a)(b−c)/c² and κ/χ=(c−a)(b−c)/(ab). The trace and determinant give eigenvalues a,b. The squared projection w onto the longer-range eigenmode obeys (1−w)a+w b=c. Thus strengths sum to 1/3 and the static inverse mass moment is unchanged. The extra phase costs two couplings and a new dynamical initial state. At production energies far above both masses, the sum of squared visible couplings is unchanged if there are no additional currents. A cosmological or supernova refit could still disfavor this rival.

For 40 and 63 μm, f²=M mₚ and central χ, [Arb](mix.py) gives F/f=.43230, κ/χ=.22059, w=.48032. A second witness uses 18 and 56 μm with w=.85842. Assume a common linear torque model with Gaussian errors and identical linear nuisance projection. Write Xᵢ=αᵢ/σᵢ and zᵢ=μᵢ/σᵢ. Relative to the null, Δχ²=Σ(Xᵢ²−2Xᵢzᵢ)+2ρX₁X₂. Any normalized template correlation has |ρ|≤1. Even the upper bounds .862 and 1.019 pass the provisional 6.17 screen relative to the null. This is a consistency test of a reconstructed linear model. It cannot substitute for a joint fit with the actual template covariance or a calibrated confidence region.

A synthetic shape measurement can distinguish the two poles. Measure the normalized point potential U=−rV/(Gm₁m₂) on a uniform radial grid starting at 52 μm. For steps Δr let dⱼ=Uⱼ−Uⱼ₊₁. The Newtonian constant cancels. One Yukawa gives zero determinant. Two give

    d₀d₂−d₁² = xy(p−q)² > 0,
    p=exp(−Δr/√a),   x=α₁ exp(−52/√a)(1−p),

and similarly q,y for b. For Δr=52 μm the 40/63 μm example gives 3.709×10⁻⁵, about 5.23% of d₁². If each potential has bounded absolute error e, two rival fits to the same record have differences dⱼ within 4e. Their determinants then differ by at most 4e(d₀+2d₁+d₂)+32e². Errors below 6.73×10⁻⁵ per reading distinguish this example in the ideal setup. This concerns a point potential. A rotating torus torque or force gradient needs its own transfer calculation. An unknown additive *potential* zero contributes a linear term to U and must be calibrated or differenced once more.

## A photon and gravity measurement independent of f

[Post-score calculation](photon.py) · [Intervals](photon.log). Suppose the trace, QCD and visible photon current point in the same canonical direction and any hidden stiffness relaxes as above. Write wᵢ=3αᵢ for resolved force poles. The solar Primakoff amplitude and the conversion amplitude each carry the projection √wᵢ. Assume propagation phases average out, no hidden contribution to the visible photon vertex, and essentially equal ultrarelativistic solar spectra. In a vacuum helioscope the [conversion probability](https://arxiv.org/abs/2406.16840) contains the finite-length factor sinc²(mᵢ²L/(4E)), with sinc x=sin x/x. In one energy bin define g_eff from the rate using unit coherence in the reference rate,

    H = Σ wᵢ² sinc²(mᵢ²L/(4E)),    g_eff⁴ = H g₀⁴,
    g₀ = α_em |E/N−C|/(2πf),
    I = [g_eff/(10⁻¹² GeV⁻¹)] √[Σ wᵢ (λᵢ/μm)²] / H^(1/4).

For broad bins average H using the spectral response. In the 40/63 μm example at 20 m and 4 keV the factor g_eff/g₀=.8402. Across a 1% solar energy bin the relative vacuum phase varies by over 10⁷ radians. Replacing the finite coherence by one can fail near a zero, as in the 18 μm component at 1 keV.

The product is independent of f by the static moment. It measures 1000 α_em |E/N−C| h/(2πK) with the unit conversions above. Arb gives the following outward bounds at α_em=1/137.036.

| n | E/N | I, central | Enclosure |
|---|---|---:|---:|
|1|2/3|50.390|48.099–52.699|
|1|8/3|30.020|27.996–32.054|
|2|2/3|35.631|34.011–37.264|
|2|8/3|21.227|19.796–22.666|

Allowing ±2.9% error on the **combined quantity** still separates these four boxes. A 4% goal fails for the nearest two cases. This is a requirement after discovery. CAST's published limit 5.8×10⁻¹¹ GeV⁻¹ is about 60 times the 2/3 unsplit benchmark. The four choices are illustrative, not exhaustive. The sibling multiplet test in `rival/` explores additional anomaly ratios that require fresh bands. An independent φ photon amplitude t spoils alignment. With orthogonal mixing the two coherent couplings in units of g₀ become √(1−w)+t√w and √w−t√(1−w). The summed fourth power crosses unity between t=0 and 1 for both examples. A single total count then fails to identify the spectral split.

The determinant and product are dimensionless records after apparatus matching. The duration of an observing run and the calibrated gap, magnet length and energy scale still enter. Independent time and length rescalings with converted calibration constants preserve these records. A fundamental metric with identical records is allowed.

## Replay

Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent environment. [Lean](Shape.lean) proves 16 finite identities and implications. Z3 checks eight exclusions and three witnesses. A first Z3 trace attempt gave a counterexample because the parameter d=r²χ/κ was multiplied by r² twice in the determinant constraint. Correcting it to dc²=ab fixes the trace. Arb certifies specified input functions and profiled integral enclosures. The physical interpretation, detector feasibility and the applicability of the hidden action remain open.
