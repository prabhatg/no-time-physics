# LAW-0301 · Does the interacting boundary remove the mirror or move it?

**The strong interaction moves the unwanted low-energy response.** The location depends on which half of the last free cell faces the strongly coupled region. Even in the two-site example with a proven positive gap, an almost silent detector on the interacting surface misses a large low-energy response on its neighbor. Whether an intermediate coupling solves the problem on a large dispersing slab remains open.

## Parameter ledger and decisions

Keep the U reference, E prior and A optional branch of the campaign. Four inherited fitted thresholds cost 8 at equal likelihood. The imposed 3 GeV pair stays excluded. Use 2p − 2Δlog L only at common likelihood and do not double charge integrated priors. No ranking across unrelated experiments. The manuscript is on hold.

| Candidate | Incremental penalty or evidence | Conclusion |
|---|---|---|
| Last B cell or whole mirror half with Spin(10) squares | +2 if g is fitted in hopping units | Relocation in both strong limits. Choice of termination is discrete |
| Constant Λ | 1 | Reference on the eight inherited summaries |
| Unit Poisson and translated D4 | 1.497 × 10⁻⁶ and <4 × 10⁻³¹ | Strongly disfavored for those particular prescriptions |
| Thinned Poisson | .00001884 uniform f, .1943 log prior | One integrated fraction, strongly prior dependent |
| Common curvature and noise marks | +2 per tuned cell or clock ratio | Density response obstructs suppression. Mean coupling allows counterexamples |
| Benincasa–Dowker action and minimal mean matter operator | +2 for the ratio if fitted, G still external | Smoothing helps, unstable mean propagation excludes a stable shared model of this form |
| Positive mass spectrum | No extra adjustable cutoff after matching | Exploratory functional choice. No discrete action derived |
| Gauged X | +4 for v and coupling | Previous thermal window conditional on hot history. Releasing reheating or network parameters costs +2 each |

## Principal results

1. [All sizes and depths](slab.md). At g=10⁶ in lattice units, over 98.67% of the normalized probe weight at each wrong corner lies within .1 of zero, including thermal mixtures. This is a finite energy window. Exact zero modes at fixed g do not follow. Interacting on the entire mirror half either moves the seven responses to the interface or exposes the opposite zero-momentum surface. The desired near-origin A branch retains its free scaling. The static order-four gauge test needs a compensating charge reference.
2. [Full two-site calculation](pair.md). A Clifford reduction of the fourth-order operator, with a finite-coupling Schur bound, gives a unique interacting ground ray at g/t=20 through 30 on the periodic two-site slab. Remove the exactly free target zero modes first. At 64 the first gap is about 10⁻⁸ t and the first multiplet is a charge-two vector 10. A has more than .9999966 low weight while B has less than 2.208 × 10⁻¹³. The first inverse spectral moment test here uses inverse **squared** energy. No confinement follows.
3. [Counts and gravity](gravity.md). Across 3072 Poisson diamonds, the first sampled ratios with standard deviation below the mean are 1.25, 1.25 and 1.375 at mean counts 128, 512 and 2048. Only the last size also admits ratios keeping the mean within 20% of the joint area. Newton's constant enters through normalization.
4. [Matter from the same kernel](matter.md). The massless speed is unchanged. A complex interval test corroborates an unstable zero of the infinite-volume mean operator. The e-fold time is 2.662… nonlocal lengths in c=1 units. A proposed positive spectral alternative matches through the logarithmic correction and the next analytic term. It changes the short-distance law.
5. [Common source and measurements](records.md). If the gravity coupling measures sensitivity to event density, the Poisson score inequality blocks suppression of the same weighted noise. Two rivals evade different assumptions and give different time and transverse correlations. No independent count sensor exists in the inputs.

![Causal diamond action, variance and bias](action.svg)

## Eleven-sector emergence check

No absolute duration or length emerged. The counts provide relative statistics after preparations and calibrations are specified. A fundamental metric can generate identical records in each sector.

| Sector | What changed | Duration source | Length source | Fundamental metric allowed |
|---|---|---|---|---|
| Gravity | Finite causal action, normalization and response obstruction | causal order plus imposed density | counts plus external event length | yes |
| Vacuum and cosmology | Dependent weights and clock cost tested | event and clock records in imposed windows | given cells or tubes | yes |
| Dark matter | No stable mirror candidate identified | no lifetime derived | no physical mass calibration | yes |
| Clocks | Age and gain models give different time correlations | ticks or elapsed records with imposed rate | supplied tube geometry | yes |
| Distance | Transverse correlation distinguishes rivals | synchronized slices supplied | counts in calibrated masks | yes |
| QFT | Spectral relocation and unstable mean kernel | Hamiltonian or retarded prescription | lattice and nonlocality scale | yes |
| Gauge and charge | Order-four reference realizes the probe in a flat sector | imposed evolution and reference | chosen paths | yes |
| Particles and masses | First multiplet resolved on two sites, X window unchanged | spectral frequencies in hopping units | hopping and v supplied | yes |
| Quantum measurement | Quantified how the cap alone misses low response | frequency records with supplied phase law | layer profile is supplied | yes |
| Statistical mechanics | Thermal bound and diamond fluctuations | stationary ensembles and imposed gates | event counts in specified volumes | yes |
| Strong and nuclear | No confinement evidence. Double beta rule unchanged | no decay time derived | no nuclear length derived | yes |

## Reproduction and audit

Start from [#639](https://github.com/prabhatg/no-time-physics/pull/639) at 600cb0d0. The [parent replay](parent301.log) passed including Lean. No new B review was visible at launch. [B #640](https://github.com/prabhatg/no-time-physics/pull/640) arrived during the work and prompted the whole-half test and the causal-set calculation. The guesses and their order are preserved in [initial](forecast.md), [pair](pair-plan.md), [record](records-plan.md), [B follow-up](b-plan.md) and [positive spectral](stable-plan.md) files. The spectral rival was chosen after the instability appeared.

Independent internal reviewers checked the Clifford reduction, the grade-9 reflection exclusion, the two-cap cross term and sharper Temple bounds. They challenged a singlet-probe inference, supplied the density-sensitivity and age rivals, independently reproduced the diamond and mode logs, and checked the Mellin and tail formulas. B reviewed the parent. No external validation of this checkpoint is claimed.

Run **bash verify.sh** after extracting the ZIP, using Python 3.12.16, [requirements](requirements.txt), g++ 14.2, xz, Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib 4.19.0. Optional --skip-lean checks the recorded output. Raw interval counts in raw128.xz, raw512.xz and raw2048.xz are regenerated and compared after decompression. All trials are synthetic. Exact logs are byte-checked. Numerical quadrature uses internal tolerance, while rounded summary and histogram replays target the stated environment. Source links to previous studies resolve in the repository.

[26 Lean theorems](Slab.lean) cover scalar implications including parity arithmetic, the Schur reduction identities and the finite weighted score inequality. [21 UNSAT and 8 SAT](gates.log) include controls and counterexamples. The initial unbounded nonlinear SMT parity attempt stalled. Residues modulo four are checked with low bits and proved over integers in Lean. Operator arguments, the branch decomposition, continuum analyticity and gravitational interpretation are analytical. Exact arithmetic and interval results are conditional on those derivations. Finite sampling and reported variances are numerical.

**LAW-0302.** Derive a causal order operator whose averaged propagator has a positive mass measure and whose variation supplies a gravitational action. Test the same coefficients on diamonds and in a weakly curved geometry. For fermions isolate the mobile intermediate window using the low inverse second moment, with an independent interface detector. Preserve the negative results and separate clock and length tests.
