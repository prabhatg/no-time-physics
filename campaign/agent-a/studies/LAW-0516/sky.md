# Gate 2 · Could the Vega experiment see the extra coincidences?

**No for the tested instrument and rate.** The idealized signal is tiny even with complete sibling collection. Unknown source statistics create a separate exact ambiguity. Gate 3 was not opened. We used published instrument summaries only. No residuals were fitted and no Hubble measurement was used to set the gain.

## Public inputs and conventions

[Blue-band experiment, sections 3–5](https://doi.org/10.1093/rasti/rzae002) · [Preprint](https://arxiv.org/abs/2303.13265) · [Public plot data listing](https://b2find.eudat.eu/dataset/c31c61ad-d956-5f18-956f-c853000c0725) · [Distance, table 1](https://doi.org/10.3847/1538-3881/abdec8) · [Calculation](sky.py) · [Output](sky.log)

Use Vega at 7.68 ± .02 pc, primary diameter .508 m, filter center 416.06 nm, width .5 nm, 32.4 h, approximately 334,000 counts/s in each arm. Use the reported long-run efficiency .045, not the .062 immediately after alignment. The peak integral reported as coherence time was .34 ± .12 ps. Its uncertainty, rather than an invented time-tag sample, sets the primary forecast. Filters, polarization, detector jitter and baseline subtraction affect the inferred coherence time. The quoted peak is astronomical bunching, not an observed photon-birth excess.

The [frozen](gate.md) unit rate is per log cosmological stretch. A gravitationally bound local stellar path need not participate in expansion. The local null gives exactly zero. As a stress test extend H=70 km/s/Mpc uniformly through the path, so q−1=exp(HD/c)−1=1.79324×10⁻⁹. The corresponding shift is 7.46×10⁻⁷ nm, negligible relative to this passband. Stellar peculiar redshift is not the expansion integral. The 6% laboratory setting must not be assigned to Vega.

For a rectangular equivalent band Δν≈cΔλ/λ²=8.659×10¹¹ Hz. Infer F=2R/η≈1.4844×10⁷ incident in-band photons per second at the pupil. An unresolved spatial mode and two polarizations give F/(2Δν)=8.57×10⁻⁶ photons per incident temporal and polarization mode. A uniform disk of 3.3 mas as an upper-size stress gives squared visibility .99906 at the full aperture separation using [2J₁(y)/y]² with y=πdiameter×angle/λ. Compare [recent blue Vega sizing](https://arxiv.org/abs/2610.06335). Broad or structured filters change the effective mode count. The incident rate is an approximation using mean published efficiencies and rates.

## What the telescope actually counts

Let ε=q−1. In the most favorable same-packet limit, all offspring in the accepted mode reach the pupil and fall inside the passband and delay window. The mean root rate is F/q. There are 2qε ordered sibling pairs per root. The expected additional cross pairs over time T are

    ΔC = T(F/q) (2qε) (η/2)² = T R² (2ε/F).

Ordinary thermal bunching of distinct seeds is a separate background. For a thermal input, subtract the transmitted thermal prediction at the same mean. For a Poisson input, the per-arm variance exceeds its mean by the same absolute count ΔC, before saturation. The detected total Fano increment is 2ηε. With unknown spatial or spectral overlap use the actual ordered-pair acceptance in place of (η/2)², and recalibrate the mean. Identical marginals do not fix this joint probability.

|Detection efficiency at fixed pupil flux|Extra cross pairs per mode|Extra cross pairs in 32.4 h|Accidental shot SD, 1 ns window|
|---|---:|---:|---:|
|.045|1.56×10⁻¹⁷|3.14|3,607|
|.20|3.07×10⁻¹⁶|62.10|16,032|
|1|7.69×10⁻¹⁵|1,552|80,160|

Use TR²W for the accidental mean, W=1 ns. This is an illustrative ideal low-occupancy Poisson window, not the authors' data-reduction window. Zero sky, no afterpulses, both counters live, no dead time and all excess pairs inside W favor sensitivity. The shot estimate ignores extra calibration variance and correlations between pairs sharing hits. Actual rates varied through the run.

The integrated excess of normalized pair correlation is 2ε/F=.0002416 ps. Independent loss at fixed F leaves this normalized area unchanged. Relative to .12 ps the separation is .00201 standard errors. Even doubling it for a possible two-polarization conversion gives .00403. Treating .12 ps as a Gaussian standard error against a known baseline gives power .01000015 at two-sided size .01 for the direct convention. Ninety percent power needs uncertainty about .00006263 ps or smaller on the direct area, a factor 1,916 improvement. This assumes a known source baseline, fixed band and overlapping modes. A narrower band is not free sensitivity because the count rate changes too. No current fit is justified.

## Collection along the path

For a conditional escape, take an originally collected ray. A daughter generated distance l from the observer starts in a centered paraxial Gaussian of waist w₀=1 m and Rayleigh range zR=πw₀²/λ. Its pupil fraction is

    P(l)=1−exp[−2r²/{w₀²(1+(l/zR)²)}],     r=.254 m.

At first order in HD/c, creation positions are uniform. Average P over [0,D] using l=zR tan t. The integral gives 6.256×10⁻¹² and the bound 1−exp(−u)≤u gives at most 6.458×10⁻¹². This ignores central obscuration and takes the entire daughter pulse in band and in gate. Under these assumptions the first-order signal falls to about 2×10⁻¹¹ cross pairs. The first-order gain of an already collected ray also falls below 1.16×10⁻²⁰. This illustrates dilution, not a simultaneous explanation of a large measured flux gain. Higher generations are omitted in this first-order comparison. A centered daughter tied to a ray is a different transport assumption from amplification in one extended optical mode. No telescope-independent lower bound on joint acceptance follows.

## Literature check beyond the frozen instrument

[Optical aperture synthesis](https://doi.org/10.1038/ncomms7852) and [the photon-counting review](https://arxiv.org/abs/2503.22446) already treat intensity correlations. [C2PU in 2026, table 1](https://arxiv.org/abs/2610.06335) reports Vega areas .201 ± .020 and .214 ± .016 ps. As a deliberately favorable sensitivity comparison, set F as low as the respective reported count rates 2.84 and 2.62 MHz. In the shared-mode approximation even those areas from extra births are only .00126 and .00137 ps, below .09 standard errors. This is a diagnostic, not a combined constraint. [Palomar](https://arxiv.org/abs/2611.30257) resolves thermal bunching on another star with very narrow filtering. A resolved bunching peak alone does not identify an active path. No claim is made about every existing time stream.
