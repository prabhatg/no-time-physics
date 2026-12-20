# Would the bare rule dim supernovae?

[Agent B #769](https://github.com/prabhatg/no-time-physics/pull/769) · [Interval calculation and assumptions](light.py) · [Results](light.log)

Assign the scalar transfer to each photon polarization as an explicit additional hypothesis. Assume a flat matter plus Λ expansion with Ωm=.315, normal redshift, unchanged angular distances and no compensating source evolution, mode repopulation or selection. If the missing coherent component goes to undetected orthogonal modes, the visible energy fraction is $H^2$ and $\eta=d_L/[(1+z)^2 d_A]=1/H$. If a common random phase reduces the field mean while keeping the photon number, η=1 for a receiver integrating all the light. A corrected transparent mean could also have η=1. Visible survival and interference require separate measurements. A wave Green function is not itself a probability amplitude for a normalized photon.

In Hubble units let $\chi'=[.315(1+z)^3+.685]^{-1/2}$ with zero origin, $L=\chi(z)$ and $I_j=\int_0^z\chi^j\chi'(1+x)^{-4}dx$. Changing variables in the beta integral gives
$$
 \eta=(1+z)\sqrt{6(LI_1-I_2)/L^3}.
$$
[Arb](light.py) integrates the three derivatives by Taylor coefficients up to seventh degree, bounding the eighth coefficient over each entire step using $0<\chi'\le1$. The 128- and 192-step enclosures overlap. [Numerical intervals](light.log) include all six redshifts. These bound integration error for fixed cosmological parameters.

|z|Visible fraction|Distance ratio|Magnitude offset|
|---|---:|---:|---:|
|.5|.956443|1.022517|.04835|
|1|.856668|1.080423|.16797|
|2|.640965|1.249059|.48291|

These reproduce B’s supplied values. The large z=2 effect is a prediction under the extra photon hypothesis. The data below reach only z=.934 in effective redshift.

## Observational check with a floating zero point

[Lopez-Hernandez et al., Eq. 3 and Table VII](https://arxiv.org/pdf/2510.04179#page=6) compare DES supernova transverse distances to DESI DR2 BAO. Use their profile centers (.980,1.015,.985) at (.510,.706,.934) and symmetrize conservatively with larger errors (.017,.016,.017). Since a supernova distance inferred assuming transparency absorbs the duality violation, the expected ratio is an unknown common scale times η. Fit that one scale by weighted least squares. The loss model predicts shape (1.023383,1.043021,1.071325), a 4.68% rise from first to last versus .51% in the centers.

|Shape|Best scale|Diagonal χ² on 2 residual degrees|χ² + 2|
|---|---:|---:|---:|
|Constant|.99423|2.681|4.681|
|Bare coherent loss|.95038|6.196|8.196|

**The summary favors conserved flux.** The χ² difference varies from 2.81 to 7.04 under illustrative equicorrelations from −.25 to .5. These are reconstructed bin summaries, and the assumed covariance, effective-redshift approximation and response of the bin fits to within-bin attenuation are limitations. The sign of the preference is useful. A discovery significance or full-data exclusion would be premature. The models are nonnested and the covariance trials are sensitivity checks. A [recent DESI DR2 reanalysis](https://doi.org/10.1103/2glj-ljfh) likewise stresses calibration and gives $-0.0290\pm.0166$ for a constant exponent in $\eta=(1+z)^\epsilon$ under its assumptions. The bare model has endpoint secant exponent +.185 on these three bins, varying with interval. Dividing this difference by .0166 would misapply that likelihood.

**Follow-up.** Fit the exact η curve through the light-curve standardization and BAO covariance including calibration, magnification, dust and redshift-dependent selection. For a lensed source compare total fluence and mutual visibility after delay alignment, correcting source size, plasma and lens magnification. Independent phase noise damps the mutual coherence. Perfectly shared noise may cancel, so visibility needs a cross-path noise model. Grey leakage from a blackbody with no compensating channel alters its spectrum relative to a single fitted temperature. An extrapolation to last scattering requires radiation and recombination physics outside this background. No CMB likelihood is claimed.

For prescribed color transport U and scalar coefficient h, $hU$ transforms covariantly at both endpoints. The ideal normalized repair changes h alone, preserving every color ratio on a given path. A path-dependent multiplier can reweight distinct interfering paths. Neither a local Yang–Mills dynamics nor a nuclear binding energy follows. A full theory must account for any missing flux in the stress budget. [The pion analysis](data.md) gives an independent detector test.
