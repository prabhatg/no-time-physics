# What was predicted and what was supplied?

A is the frozen order/axion candidate of [LAW-0273](../LAW-0273/README.md), U is unimodular gravity with a free integration datum, C is the comoving count prescription in the [same metric and matter framework](sky/README.md). U and C deliberately relinquish the axion, new charged multiplets and an account of why the strong angle is small. They are competing partial theories. All use the SM as input. Only A attempts extra particle identifications.

**P** means conditional consequence specified before this distance fit, **I** an imposed assumption, calibration, imported fit or chosen parameter, **N** a new calculation. Older public results were known. The time and length columns apply to all three except where split. B means a background metric, dimensional scale or apparatus input. R denotes operational records. V denotes four-volume information, with the indicated extra inputs. The last column asks whether a fundamental metric producing the same statistics remains allowed.

| Sector | A | U | C | Change or decisive test | Duration | Length | Metric |
|---|---|---|---|---|---|---|---|
| Gravity | P α=1/3 | P 0 | P 0 | Lee profile LR .772, raw reconstruction fails calibration | R oscillations + B sampling | B gap and mask | Yes |
| Vacuum/cosmology | I w=−1 | P w=−1 | N w₀=−.29668 unit | C cannot accelerate. U loses constant stress, keeps integration datum | A B proper time, U V+B lapse/volume, C V+B cell | A/U B scale factor, C V+B shape and clock | Yes |
| Dark matter | P Ωh²=.13315 trial | I .1200 | I .1200 | Fixed trial misses. No predictive U or C relic | B bath and expansion | B horizon and streaming | Yes |
| Clocks | P dilation 2 | P 2 | P 2 | At a=.5, no new atomic law. C predicts nonpositive redshift drift | R cycles + B frequency | B optical paths | Yes |
| Distance | I Ωₖ=0 | I 0 | I 0 | N reserved DM/rd 38.847, 38.847, 38.631 flexible | R redshift + B expansion | R BAO ratios + B geometry and rd for absolute value | Yes |
| QFT | P 3 equal cuts in symmetry limit | P 0 added cuts | P 0 added cuts | Positive projected response. Identical static spectra permit 20.46% different tagged cuts | B source frequency | B momentum | Yes |
| Gauge/charge | I .25 crossing tolerance | I 0 required meetings | I 0 required meetings | Standard charge consistency checked. Split Dirac example changes the projection | B scattering times | B energy standard | Yes |
| Particles/masses | P 2.472 MeV trial gap | P 0 new doublets | P 0 new doublets | Gap unchanged. Dirac challenge lifts scalar masses | B widths | B tracks and boosts | Yes |
| Quantum measurement | I ideal p=.5 | I .5 | I .5 | Phase record distinguishes equal-energy preparations. Born rule unchanged | R phase + B exposure | B mode selection | Yes |
| Statistical mechanics | P photon T ratio 2 | P 2 | P 2 | At z=1 for adiabatic photons. Six-field transfer depends on phase | R cycles + B evolution | B box and cutoff | Yes |
| Strong/nuclear | P 3.7712 meV | P 0 added axions | P 0 added axions | A needs explicit CP physics. Binding unchanged | B exposure and strong scales | B susceptibility volume and nuclear density | Yes |

An imposed zero counts as a model choice, not evidence. Nor do the assigned photon and dilation ratios represent two independent observations. The .1200 target in C is a reference, whose inference from the CMB would itself change with the expansion law.

## Independent emergence tests

At fixed density the mean count in a rectangular rest cell is proportional to T L W H. A cell with (2,1,1,1/2) and a unit cell have the same count law and different durations. Fix the duration and (1,2,1,1/2) still changes one length. Calibrating the spatial volume restores duration. Calibrating the duration and assuming identical edges restores one length. [Z3](exact.log) checks the algebra of those examples. They concern volume records, without a claim that every causal relation is unchanged.

For C, dN=M⁴V₃dt gives a time ratio only with the cell volume history. For U the analogous coordinate is continuous and needs the same calibration. Neither is an autonomous atomic clock. At fixed time one could instead infer a cube edge from the count with isotropy, count density and time supplied. A's original λ=ℏc f/√χ imports χ per four-volume and f. Independent clock comparison and ranging are still needed. A physical metric with the same worldlines, Poisson sampling, records and calibrated readouts realizes the same statistics. Excluding one count dynamics does not decide which microscopic ontology produced the data.

## Costs and provenance

The grouped inventory in [exact.py](exact.py) counts 30 baseline entries plus Ω,B. It deliberately counts numerical assumptions and tunings as information even when fixed. It is a lower bound on descriptions across modules. Some modules are incompatible and there is no defined simultaneous 32-dimensional fit.

| A block | Entries | Status |
|---|---:|---|
| D, common U, common Q, L, N, Yukawa, alignment | 7 | Threshold choices and doublet tuning, degeneracies imposed |
| Q̃, Ũ, D̃, L̃, Ẽ, extra Higgs, higgsinos, wino, gluino, bino and two Higgs backgrounds | 12 | Illustrative or adjusted thresholds, signed mixings and phases suppressed |
| w, four contacts and stabilizer cutoff | 6 | Matched locally. One-at-a-time tolerance down to 8.63×10⁻¹³ in the parent test |
| G, f, β, bias J, independent absolute offset | 5 | Scale choices, two hypothesized relations, vacuum calibration |
| Ω and B | 2 | The only active BAO parameters |

Opening the two U and two Q degeneracies adds two mass coordinates. Flavor-resolved soft spectra, kinetic functions, Wilson coefficients, decays, launch phases and a thermal history would cost further information. No prior over them exists here. In particular the constant offset and the bias between vacua are different adjustments. The extra Dirac/hidden exercises are independent attacks and never replace A for scoring.

The explicit compact ansatz occurs in the [LAW-0258 protocol](../LAW-0258/plan.md) on 17 December 2026. It replaced a freely specified pole with a geometric mean of the reduced Planck and proton masses, tying a gravitational scale to the strong sector without another fitted mass. The [original two-sector model](../LAW-0258/mechanism.md) had √(2χ)/f≈5.33 meV. The one-sector benchmark uses √χ/f≈3.7712 meV, β=1/√6 and a single unmixed pole, giving λ=ℏc/m≈52.325 μm and α=2β². This history establishes a chosen relation and a conditional consequence. Existing short-range data predate the choice. There is no evidence here of a blind prediction or a symmetry fixing f.

U replaces the offset by an integration datum determined in dimensionless units by flatness and Ω. C replaces it with a density rule, exponent 1/2, dust initial surface and cell choice. In flexible C the normalization trades for Ω, leaving two fitted coordinates. Unit C has one. The matter mixture, initial state and the absolute calibration of M are shared external inputs. With conventional fixed matter inputs neither U nor C independently computes the dark-matter abundance. All numerical fixed-force comparisons have zero extra fitted force parameters for the hypotheses. Detector nuisance parameters are common. The evidence integrates the identifiable expansion parameters only. No defensible total Bayes factor across all sectors follows.
