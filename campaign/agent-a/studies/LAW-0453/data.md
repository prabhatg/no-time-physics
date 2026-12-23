# Existing observations and fair comparisons

Compare four different claims.

1. The real positive rotation rule fails to produce Lorentzian signature and the observed exterior. It has no calibrated waveform or orbital likelihood.
2. Allow signed complex roots, ordinary minimally coupled matter, the measured $G$ and the same source and detector model as GR. This is the **Einstein control**. Its likelihood ratio and Bayes factor against GR are exactly 1 for every row at identical priors. The score follows from the equations. No evidence for a microscopic origin results.
3. Put back the proposed curvature mass. It fails the [bound-orbit gate](mass.md) even after calibration. It is meaningless to fit a small precession residual to a satellite that cannot orbit in that prescription.
4. A rule fixing every vacuum loop by *only* local enclosed stress, with no independent tidal field, removes vacuum waves. In a simply connected empty neighborhood at zero cosmological constant it would give zero infinitesimal tidal rotation. It cannot reproduce the observed radiation. A no-radiation template conditional on an otherwise known binary is only a diagnostic of this failure.

## Numerical summary checks

[Code](mass.py) · [Logs](mass.log). Published summaries, no new raw-data fit. All precessions are magnitudes. Use one Gaussian per row with mean $a r$ and quoted or approximated SD $\sigma$, where $r$ is the GR reference. Tabulate the residual $(y-r)/\sigma$ and natural log Bayes factors for $a=1$ against $a=0$ and against an independent uniform $a\in[-2,2]$. The latter uses the normalized truncated Gaussian integral. The zero control is a template comparison, not a complete alternative cosmology. Equal model priors. Do not combine these rows.

|Record|Observation|Reference|Residual in SD|ln BF vs zero|ln BF vs flexible|
|---|---:|---:|---:|---:|---:|
|GP-B geodetic, mas/yr|6601.8 ± 18.3|6606.1|−.235|65,072|6.33|
|GP-B frame dragging, mas/yr|37.2 ± 7.2|39.2|−.278|13.31|2.12|
|Double Pulsar B spin, deg/yr|4.77 ± .655|5.0734|−.463|26.41|2.41|
|LARES/LAGEOS dragging multiplier|.994 ± .05004|1|−.120|197.28|3.46|
|Double Pulsar radiation decay ratio|.999963 ± .000063|1|−.587|1.26 × 10⁸|9.97|
|Cassini γ|1.000021 ± .000023|1|+.913|9.45 × 10⁸|10.73|

[Everitt et al.](https://pubmed.ncbi.nlm.nih.gov/21702590/) give the GP-B values. [Breton et al.](https://arxiv.org/abs/0807.2644) infer spin from eclipse modeling. Symmetrize +.66/−.65 and include .0007 reference uncertainty in quadrature. [Ciufolini et al.](https://arxiv.org/abs/1603.09674) give .002 formal and .05 estimated systematic for the LARES and two LAGEOS satellites. Treating both as independent Gaussian errors is illustrative. The Earth models and calibrations are shared. [Kramer et al., Eq. 48](https://arxiv.org/abs/2112.06795) include model-dependent masses and corrections to orbital decay. [Bertotti et al.](https://doi.org/10.1038/nature01997) measure $\gamma-1$. The table multiplies the entire $\gamma$, so zero corresponds to a specified delay control retaining the Newtonian contribution. Remote Gaussian tails are scales of discrepancy, not calibrated discovery significances.

## Gravitational waves

* [GW150914](https://doi.org/10.1103/PhysRevLett.116.061102) establishes a traveling gravitational signal. A local enclosed-energy-only rotation with no propagating vacuum mode fails this gate.
* [GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834) constrain the fractional speed difference to $[-3\times10^{-15},7\times10^{-16}]$ with emission assumptions. Zero is allowed. The Einstein control uses one light cone. A silent theory has no speed parameter to score.
* [LVK GWTC-3 Tables IX–X](https://arxiv.org/abs/2112.06861) compare polarization hypotheses. In their one-basis test the combined $\log_{10}$ Bayes factors versus tensor are −4.24 for pure scalar, −1.70 for pure vector and −1.73 for vector plus scalar, each with quoted ±.30. These odds apply to the published templates. They cannot be reused for no signal, signed-root choices or arbitrary optical rotations. No separate strain evidence is claimed here.

The control's agreement leaves the absolute action scale and particle assignment unexplained. Existing observations can favor tensor dynamics without telling us what is being exchanged microscopically.
