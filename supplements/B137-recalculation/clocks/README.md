# Retrospective check of T368, T369 and G430

This independent calculation uses three fitted measurements from the primary papers and compares its output with the surviving B137 recovery table. All three candidate and rival residuals agree at the six decimal places reported. The candidate lies within two quoted standard uncertainties in all three cases. Each zero-response rival lies outside that range. The comparison addresses the predictions of supplied relativistic laws using already published data. It neither refits the measurements nor establishes an event dynamics from which time emerges. [B137 recovery record](https://github.com/prabhatg/no-time-physics/blob/be3e8858ec61daec11228381ce761eb6ce557c19/docs/B137-publication-recovery.md)

| Study | Published reading and units | Prediction and calibration | Signed residual, candidate / rival |
|---|---|---|---|
| T368 | −9.8 ± 2.3 in units of 10⁻²⁰ fractional frequency per millimetre | −10.903971 from the weak-field redshift gradient, using the recovery record’s fixed local acceleration magnitude of 9.80 m/s² and exact SI light speed. The rival predicts a zero gradient. | −0.479987 / +4.260870 |
| T369 | 1.003 ± 0.005 statistical ± 0.010 systematic for the dimensionless duration exponent | 1 for cosmological time dilation with matched emitted durations. The rival exponent is zero for equally matched durations across redshift. | −0.268328 / −89.711047 |
| G430 | 1.10 ± 0.19 for the dimensionless orbital-precession coefficient | 1 for the Schwarzschild prograde precession in the authors’ fitted orbital model. The Newtonian rival has coefficient zero. | −0.526316 / −5.789474 |

**T368.** Bothwell et al. measured the difference in fractional frequency between regions of one vertically extended strontium sample. We use the signed gradient in their Fig. 1a coordinates. Equation (1) gives −|g|/c² per metre. Multiplication by 0.001 converts the gradient to inverse millimetres, and division by 10⁻²⁰ gives the tabulated unit. We use the total uncertainty after systematic corrections. As a sensitivity check, the laboratory acceleration magnitude of 9.796 m/s² given under “Known redshift” yields a pull of −0.478052 in place of −0.479987. The field strength, length calibration and clock response are inputs. [Bothwell et al., Fig. 3, Eq. (1), Methods](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933368)

**T369.** The DES collaboration fitted the exponent in Δt_observed = Δt_emitted (1 + z)ᵇ with observed bandpasses matched in the source rest frame. We use the exponent from individual fits against the stacked light curve and combine its quoted statistical and systematic uncertainties in quadrature, giving 0.01118034. The residual for b = 0 assumes that combination remains a suitable scale far from the best fit. It is a standardized difference and does not supply a tail probability. If the intrinsic widths grew in proportion to 1 + z, they could mimic the observed stretching under the zero-dilation rival. [DES supernova analysis](https://arxiv.org/abs/2406.05050)

**G430.** GRAVITY measured radial velocities and sky positions of S2 and fitted an orbit with a coefficient for Schwarzschild precession. The authors' model includes the central mass, distance, astrometric reference frame and orbit parameters. We use the reported coefficient and fit uncertainty of 0.19 from Table E.1. That table separately gives a Markov-chain uncertainty of 0.21, which would give residuals of −0.476190 and −5.238095. The observable here is a fitted coefficient, so this comparison cannot independently reconstruct the orbit or its distance scale. [GRAVITY Collaboration, abstract and Table E.1](https://arxiv.org/abs/2004.07187)

## Replay

Run the following from this directory with Python 3.8 or later. The script uses the standard library and takes its measurements and record of the original displayed values from the CSV. The expected output is the accompanying scores table.

```sh
python3 check.py | diff -u scores.csv -
```

A signed residual is (prediction − reading) / σ, in units of the combined observational uncertainty. The input constants are fixed in the comparison. The calculator checks agreement with every displayed prediction and pull at the precision recorded in the handoff. Varying decimal arithmetic from 28 to 50 digits changes none of these quantities by 10⁻²⁴ or more. All three formulae are algebraic and have no integration grid. The original corrected coarse-minus-fine residual of zero for these cases is consistent with that fact.

The code and scores were produced after the B137 results were public on the recovery branch. They verify the arithmetic independently. The original source, prediction commits, experiment archives and their internal provenance are separate artifacts.
