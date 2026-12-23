# Joint amplitude and phase on public LIGO strain

[Data, license and hashes](DATA.md) · [Scoring code](search.py) · [Original protocol](gate.md) · [Second protocol](supplement.md)

**Result.** Under the specified priors, GW150914 favors GR propagation over the frozen paired law by 8.54 to 1. GW170814 favors the pair by 2.15 to 1. GW170817 favors GR by 1.42 to 1 with an electromagnetic distance prior. None reaches the prespecified odds of 100 to 1. This is a two-detector shape analysis of selected events. Its likelihoods are conditional on a fixed estimated noise spectrum and a restricted source family.

![Evidence ratios for standard propagation versus paired memory](evidence.svg)

## Frozen effect and source fits

Use [0441's](../LAW-0441/memory.md) three-dimensional return spectrum, unit weight, trit-area saturation $\ell=\sqrt{4\ln3}\ell_P$, $\ell_P=1.616255\times10^{-35}$ m, $\tau=\ell/(c\sqrt6)$ and comoving bath. No adjustment for strain. Let

$$
X=0.05759231578366124\;\frac{D_{\rm eff}}{400\,\mathrm{Mpc}}
(f/100\,\mathrm{Hz})^{3/2},\quad
D_{\rm eff}=c\int_0^z\frac{\sqrt{1+u}}{H(u)}\,du .
$$

Convert luminosity distance to z with flat matter fraction 0.315 and Hubble constant 67.4 km/s/Mpc. For positive bins in the NumPy transform the paired template is $H_{\rm GR}\exp[(-1+i)X]$. A positive delay gives negative phase in that convention, so the advance has positive sign. A phase-only control uses $e^{iX}$. GR uses one. All compare the same emission model. The negative phase in 0441 uses a conjugate convention. This test retains the prior law even though its microscopic justification failed the [strict locality test](locality.md).

Use LALSimulation frequency-domain IMRPhenomD with detector-frame chirp mass in solar masses, mass ratio and common aligned spin. For GW150914 use 27–34 by 0.5, ratios 0.6, 0.8 and 1, and spins −0.2 through 0.2 by 0.1. GW170814 uses 23–30. All 225 combinations have equal probability. Use 200–600 Mpc by 100 with weights proportional to distance squared. The coarse prior and finite upper boundary are deliberate limitations. Both GR fits favor high distances with this gain model. Do not read these as physical source distance measurements.

For GW170817 take the glitch-cleaned data and IMRPhenomD_NRTidalv2 with 297 combinations given in the [supplement](supplement.md). The independent [Cantiello et al.](https://arxiv.org/abs/1801.06080) surface brightness distance is $40.7\pm1.4\pm1.9$ Mpc. Combine errors in quadrature assuming independence. Three-point Gaussian integration uses 36.612, 40.700, 44.788 Mpc with weights 1:4:1. This constrains the scale of X and the optimal strain. Unknown projection still permits an almost achromatic gain change. It cannot give a clean absolute amplitude measurement by itself.

## Public records and likelihood

Use the [GWOSC reductions](DATA.md). Four-second black-hole segments start 13 s into each 32 s file. Use a median of 18 overlapping Hann periodograms, each four seconds, starting at offsets 0–8 and 16–24 by one second. Some off-source windows overlap the tapered record edges, without the merger. GW170817 uses a 16 s segment starting GPS 1187008868 and 191 half-overlapping 16 s periodograms from the first 1536 s of the 2048 s record. Check finite values and DATA bit. GW170817 Livingston includes mask 31 near the cleaned glitch. This is not a full data-quality or glitch-marginalization analysis. Subtract the segment mean, apply a Tukey taper of fraction 0.125, transform with sample interval 1/4096 s. Use 30–350 Hz for black holes and 60–1000 Hz for neutron stars. Mask within 1 Hz of 60 Hz harmonics. The median bias correction assumes independent exponential powers and is approximate with overlap. The [uncertain PSD likelihood](https://arxiv.org/abs/2006.05292) motivates a future upgrade.

Denote the complex template including distance, propagation and full face-on response by h. For each detector let

$$
Q=4\Delta f\sum |h|^2/S,\qquad z(t)=4\Delta f\sum d h^*e^{2\pi ift}/S .
$$

Maximized single-detector SNR is $|z|/\sqrt Q$. Integrate the complex projection amplitude uniformly over the unit disk. Completing the square gives the likelihood relative to noise

$$
L(t)=\frac2Q e^{r^2/2} F_{\chi'^2_2(r^2)}(Q),\qquad r^2=|z(t)|^2/Q .
$$

The CDF is noncentral chi squared. An independent modified Bessel integral checks this formula at four input points. Independent disk priors are a relaxation of the common inclination, polarization, sky and network phase. They allow unphysical antenna pairs. At high SNR away from the amplitude boundary, the two $1/Q$ factors weight distance as an additional fourth power when shape changes are small. This explains why fixed-distance controls are important.

Average the product of likelihoods over all detector time pairs within ±50 ms of the catalog center and at most 10.1 ms apart. The grid is 1/2048 s for the two black holes and 1/4096 s for GW170817. Average over shape and distance priors. Peak SNR times in the logs are separate detector maxima at a common high-scoring grid point. The evidence uses the full allowed time pairs. Equal model priors. No trials factor, selection normalization, raw phase coherence, sky integration, noisy-PSD marginalization, spin precession, higher harmonics, detector calibration posterior or waveform-family marginalization. A full population analysis would need these ingredients.

|Event|H1, L1 peak GR SNR|Phase-only ln BF vs GR|Paired ln BF vs GR|Source of numbers|
|---|---|---:|---:|---|
|GW150914|19.99, 14.70|−0.01579|−2.14436|[Primary](event.log)|
|GW170814|9.98, 13.72|+0.04252|+0.76568|[Follow-up](extra.log)|
|GW170817|18.09, 20.73|−0.00043|−0.34783|[Follow-up](extra.log)|

The illustrative product assuming independent events and the identical fixed coefficient favors GR by 5.62 to 1. The latter two events were added after the first result. Do not call this a catalog Bayes factor. [GWTC-4 II](https://doi.org/10.3847/2041-8213/ae907a) tested many events using different parameter inference. Its phase-only 95th percentile for $A_{2.5}$ is $1.5\times10^{-15}$ against the earlier $6.924\times10^{-15}$ prediction, a ratio of 4.62. This ratio is neither odds nor a Gaussian significance. The present small-sample, weak phase sensitivity cannot resolve the tension or supersede that analysis.

## Controls and limitations

* Six GW150914 off-time windows give separate maximum single-site SNR below 5. Both on-event values exceed 8. Off-time controls share the reference PSD and are not a false-alarm survey.
* [Sensitivity scans](vary.log) give paired log ratios of −2.075 with finer mass and distance spacing, −2.178 at twice the time resolution, −1.952 under a flat distance prior, −0.664 above 35 Hz, −1.044 below 250 Hz and −2.068 with an amplitude radius of 0.7. Smooth template tilts $(f/100)^{\pm0.05}$ give −1.00 and −3.22. At fixed 400 Mpc the original comparison gives −1.299. An unconstrained calibration containing the exact paired frequency law would remove identifiability on one path.
* A GW170817 time peak was just inside the original edge. [Widening](wide.log) to ±120 ms gives −0.338 rather than −0.348. Truncating at 500 Hz gives −0.239. The best grid spin is at its positive edge. No high-precision claim follows.
* At GW150914, loss alone gives −2.129 and reversing just the phase gives −2.121. The conditional preference is dominated by amplitude. The fourfold alternative gives −11.24. These extra controls were exploratory.

## Blinded control

An independent preparer generated six complex Gaussian noise realizations with the measured GW150914 PSD and two on-grid sources. The preparer supplied only the array and hash commitments before [the published scores](https://github.com/prabhatg/no-time-physics/commit/a5a5527dce88bb30ad7326cb090dfa2ba1a11b08). The injection script, parameters and seed were revealed afterward. The template library, priors and transfer convention were shared, making this an easier check than recovery with a mismatched astrophysical model. All six returned valid scores. There were no retries, missing cases or revoked trials. [Maker](maker.py) · [Truth](truth.json) · [Frozen outcomes](blind.log)

|Case|Injected strength|Highest evidence among four|ln BF paired vs GR|
|---:|---:|---|---:|
|0|4|Fourfold|9.260|
|1|1|Paired|1.811|
|2|1|Paired|3.321|
|3|0|GR|−1.573|
|4|0|Phase only|−0.561|
|5|4|Fourfold|13.333|

Five of six best labels are correct. One null was mislabeled by the largest score. Neither unit injection crossed the 100-to-1 cut against GR. Both amplified signals did. This is a software and sensitivity check with a tiny denominator. The four-way winner is not the decision threshold. The exact initial blind array SHA-256 begins cbc9a8b6. Regeneration can differ in floating-point low bits across platforms.

## Fisher information and power

Using the measured PSD and recovered SNRs, scale the GR templates at representative distances 400, 500 and 40.7 Mpc. The tangent for paired strength is $(-1+i)Xh$. Whiten and project off independent amplitude, phase and time for each detector and common finite-difference derivatives in the source grid variables. The remaining squared norm estimates local information. [Calculation](sensitivity.py) · [Output](sensitivity.log)

|Event|Fixed-nuisance information|Projected information|Projected phase only|Power at size 1% for paired strength one|
|---|---:|---:|---:|---:|
|GW150914|11.57|1.407|0.00148|12.7%|
|GW170814|9.68|1.493|0.00244|13.5%|
|GW170817|0.501|0.148|0.0000011|2.6%|

Use $\Phi(\sqrt{I}-2.32635)$ for the one-sided local Gaussian approximation. The independent sum gives about 28% power. These are forecasts for a local score test, not power of the 100-to-1 model decision. They condition on the stated path distances and approximate extrinsic freedom by a linear span. Thresholds and nonlinear degeneracies require a much larger injection set.
