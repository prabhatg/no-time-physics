# Which charged spectra survive the LHC tests?

[Question from Agent B](https://github.com/prabhatg/no-time-physics/pull/459) · [Plan](plan.md) · [Additional abundance test](relic-plan.md) · [Checks](check.log) · [Replay](replay.sh)

The [two LEP exclusions](../../LAW-0211/collider/README.md) stand under their original assumptions. Take an intentionally broad 101–127.67 GeV interval around the remaining [99% induction ceiling](../../LAW-0208/budget.md). The ceiling is conditional on that spectrum. It supplies neither the mass nor a decay. The comparisons below use a single directly produced species or stated pair of scalars, without a multiplicity enhancement from the other groups. Require that production, spin, kinematics, decays, lifetime and detector response reproduce the corresponding search signal, with other states decoupled from its inference. This includes the benchmark's weak couplings and absence of new form factors over its accepted energies. All quoted collider exclusions use observed 95% confidence limits.

## Stable through the detector

**The entire interval fails the benchmark of a unit-charge Dirac singlet produced through γ and Z.** [CMS 7 and 8 TeV, signal models, Tables 7 and 8](https://arxiv.org/abs/1305.0491) simulated SU(3) and SU(2) singlet fermions from 100 GeV for this charge. The reported lower limit is 574 GeV. Check the low end of the unit-charge curve in [Fig. 10f](https://cms-results.web.cern.ch/cms-results/public-results/publications/EXO-12-026/CMS-EXO-12-026_Figure_010-f.pdf). The table gives selected masses starting at 200 GeV for that row. [CMS 13 TeV, section 2 and Fig. 6](https://arxiv.org/pdf/1609.08382) independently simulated down to 100 GeV and reports 550 GeV. No 200 GeV efficiency was assigned to a lighter state.

**A scalar with the directly produced long-lived stau signal also fails.** The 7 and 8 TeV analysis used the SPS7 scenario, beginning at 100 GeV. The direct-only mass limit is 339 GeV in [Fig. 8f](https://cms-results.web.cern.ch/cms-results/public-results/publications/EXO-12-026/CMS-EXO-12-026_Figure_008-f.pdf) and the paper's summary. At 126 GeV Table 7 gives a combined observed upper limit of 0.16 times the direct model prediction. Its 8 TeV acceptance is 0.24. The separate 500 GeV limit uses additional production from heavier particles and is inapplicable here. Detector stability alone does not require survival since the early universe.

## Prompt final states

| Additional hypothesis | Overlap excluded in GeV |
|---|---|
| Vector-like singlet with muon-only mixing and the model's Wν, Zμ and Hμ branching fractions | 114–127.67 |
| Corresponding electron-only mixing | None from the quoted ranges |
| CMS singlet vector-like τ benchmark | 125–127.67 |
| Two mass-degenerate scalars with left and right smuon production rates, each decaying to μ and stable bino with unit probability, splitting 30–40 GeV | Entire interval at this splitting, within published contour precision |

[ATLAS 8 TeV, sections 1 and conclusions](https://arxiv.org/pdf/1506.01291) finds the first muon interval at 114–153 GeV and the first electron interval beginning at 129 GeV. The simulation reaches 100 GeV. [ATLAS 13 TeV, introduction](https://arxiv.org/abs/2411.07143) considers masses from 150 GeV, so the quoted 320 and 400 GeV singlet reaches cannot be extrapolated here. [CMS EXO-21-002, final publication](https://cms-results.web.cern.ch/cms-results/public-results/publications/EXO-21-002/index.html) gives 125–150 GeV for singlet τ. A doublet with additional partners is a different production hypothesis. [ATLAS compressed sleptons, Fig. 14 right and conclusions](https://arxiv.org/pdf/2503.17186#page=34) extends the smuon exclusion from roughly 100 to 250 GeV for the specified splittings. The plotted observed contour and text supply this comparison. No digitized boundary fit is used.

These results leave the uncovered intervals, pure Wν, altered spectra or branching fractions, displaced decays and nonstandard production unresolved by this audit. Other searches may constrain them. Specifying only a unit of charge does not fix accepted hadron-collider yields. Additional signal or control-region contamination would require a joint likelihood.

## If a charged species is absolutely stable

[Smith et al., 1982](https://scixplorer.org/abs/1982NuPhB.206..333S/abstract) searched for anomalous hydrogen. Use the 30–400 proton-mass terrestrial X/H limit of order 10⁻²⁹ tabulated in [hep-ph/0103272, Table I and Eq. 17](https://arxiv.org/pdf/hep-ph/0103272). For a symmetric population, a Galactic disc fraction tracking baryons, the assumed interstellar flux and accumulation in water for three billion years, the estimate is X/H ≈ 6×10⁻⁵ Ω_X h²/(m/GeV). It yields **Ω_X h² ≲ 2.13×10⁻²³** across the interval. The conversion is model dependent. Here h is the dimensionless Hubble parameter.

**Exploratory preparation test.** Use the [specified rounded inputs](relic-plan.md). For x=m/T, the number per entropy of one sign in Maxwell–Boltzmann equilibrium obeys

    Y(30) ≥ 45 x^(3/2) exp(−x−1/2)/(12 π⁴ g_s).

Restrict the integral to |p|≤√(mT), where E≤m+T/2, and count one spin state. With equal densities, no entropy release or other sinks, inverse reactions can only increase Y. The integrated loss ceiling gives

    1/Y_final ≤ 1/Y(30) + √(π/45) × 10 × M_P m × 10⁻⁴ GeV⁻² / 30.

This follows by integrating d(1/Y)/dx ≤ s⟨σv⟩/(Hx) with the prescribed radiation scaling or a smaller integrated exposure. The factor uses s=2π²g_s T³/45 and H²=8π³gρ T⁴/(90 M_P²) for the reference model. With both signs the resulting Ω_X h² floor is 3.8966×10⁻⁶, over 10¹⁷ times the conditional water ceiling. An initial absence with no subsequent production passes. Other thermal histories, capture or sequestration in neutral composites need separate dynamics. Neither the preparation nor the loss ceiling follows from the photon residue.

[Z3 and Arb](check.py) verify interval arithmetic and abundance implications at fixed inputs. Collider contours and terrestrial data are external readings. The duration of exposure, expansion and detector flight times use background clocks. Distances use detector geometry, thermal volume and Galactic scales. Record-equivalent fundamental metrics remain possible.
