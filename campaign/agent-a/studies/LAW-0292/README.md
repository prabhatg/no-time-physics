# LAW-0292 · Can a bound clock hide a failure of boost symmetry?

**Yes, in a restricted sense.** A local scalar model passes constituent free fall and leading internal Coulomb redshift and time dilation. It still fails an absolute pair-energy test and allows photon decay. A second repair restores the kinetic slope but loses a demonstrated local causal completion. No model here establishes unification or a measured anomaly.

Starting from [LAW-0291](../LAW-0291/README.md) and its [100-study review](../LAW-0291/review.md), we asked whether the same connection can determine inertia, binding and gravitational response. We checked B [#619](https://github.com/prabhatg/no-time-physics/pull/619) and the parent discussion first. [B #622](https://github.com/prabhatg/no-time-physics/pull/622) arrived during the calculation. Its boost and von Laue challenges are incorporated below. The manuscript remains on hold.

## Main tests and decisions

1. [Gravity and the bound clock](atom.md). The leading internal redshift coefficient in minimal B is 10063/7128, versus 10/9 for free pair creation. A positive local strain term restores the internal clock without changing either constituent acceleration. The closed-system stress theorem alone cannot determine the inertia of a subsystem exchanging momentum with reference fields.
2. [Moving atom](motion.md). The same quartic dispersion and gauge current predict two protected transverse lines split by a fraction $80v^2/2673$ at small face-diagonal drift. Three interval tests confirm the sign at finite speeds in the leading Coulomb Hamiltonian. This is a sharper discriminator than the originally proposed axial comparison.
3. [Repairs](repairs.md). A local isotropic family evades the internal clock discrepancy. It ties a small heavy gap to a high photon threshold. With a high-scale softening quartic instead, the first photon cut occurs at an asymmetric momentum split. A positive spatial completion avoids that cut at the cost of instantaneous tails.
4. [Measurement, ruler and cosmology](tests.md). The transfer prediction is gap times radius $3\alpha/8$ in natural units. A freely redshifting homogeneous clock field is incompatible with the assumed weak-reference hierarchy at ordinary masses under the specified thermal history.

## Predictions, penalties and review

[Original protocol](forecast.md) · [Moving test](motion-plan.md) · [Isotropic rival](escape-plan.md) · [Response to B](B-plan.md). The forecasts record which targets came from reviewers and when. No new empirical fit. Score $2p-2\Delta\log L$ with p additional continuous inputs beyond shared calibrations of mass, electric charge, gravity, contact term and background units. Only the equal-likelihood penalties are available. The discrete action, calibration choices, UV completion and detector assumptions matter even when the continuous count is small.

| Entry | Cost at equal likelihood | Result against frozen target |
|---|---:|---|
| Metric scalar control | 0 | Ordinary dilation and no split. No curved band beyond relativistic dispersion |
| Parent B | 14 for seven connection inputs before two matches, 10 after as in parent | Joint free-pair floor 10% survives. Relative temporal shift explains the difference of slopes, spatial mixing the common deficit |
| Neutral clock in B | +0 | Leading binding too weak for the source repair. Static coefficient and signed face splitting confirmed. Longitudinal mixing limits the initial test |
| Extra satellite strain | +2 | One tuned input removes static internal anomaly only |
| Local isotropic family | 4 for d and F, +2 if retaining free Y normalization | Tuned functional relations imposed. Ordinary internal readings confirmed, photon loss persists and cubic lattice matching abandoned |
| Quartic effective theory | 4 for Λ and dynamical Y normalization | Rest pass, moving correction. Forecast 2 times square root of mΛ revised to 1.86121 times that scale |
| Rational spatial rival | Same continuous cost, extra kernel ansatz | Both decay channels closed. Strict support fails |

U is the unimodular reference, E a prior and A an optional module. The imposed 3 GeV sterile mass and four fitted threshold coefficients (penalty 8) are retained separately. No composite likelihood combines earlier incompatible actions.

**Adversarial review.** Two independent workers received the parent model. The gravity reviewer challenged the static response, derived the strain tuning and proposed the isotropic family. The binding reviewer checked the boosted transverse exchange, flagged the 2S mixing problem and examined photon and readout channels. They exchanged results during development. These are shared derivations, with new algebra and interval checks here. B independently tested the parent joint bound. Its suggestion to equate the redshift to 1/H omits the acceleration factor. Its proposed equivalence of boost and gravity needs gravitational coupling assumptions. The signed split is conditional on weak competing forces, the response on boundary conditions and both on a matched dispersion. Closed apparatus stress, accelerated detector backreaction, dressed thresholds, UV stability, cosmic production, signed eight-site curvature and compact bulk dynamics remain open. No new string coefficient.

## Eleven-sector ledger

P is a conditional prediction, I an input and F a fit. R means a record and B an external background or calibration. A fundamental metric reproducing the same records remains possible throughout.

| Sector | Change or retained result | Duration | Length | Metric allowed |
|---|---|---|---|---|
| Gravity | P leading ideal two-level Eötvös magnitude 4.22 × 10⁻⁶ at α=1/137 | R phases + B lapse | R positions + B potential geometry | Yes |
| Vacuum and cosmology | P stiff fraction below 8.59 × 10⁻¹⁵ at 0.26 eV under historical bound | B FLRW history | B scale factor | Yes |
| Dark matter | I 3 GeV unchanged, abundance open | B production history | B metric | Yes |
| Clocks | P internal coefficient 10063/7128 | R cycles + B rate and cuts | B gradient geometry | Yes |
| Distance | P radius 226.05 inverse mass units at α=1/137 | R events + B preparation | R form factor + B momentum scale | Yes |
| QFT | P 19/22 common slope without relative shift | B stationary generator | R modes + B unit | Yes |
| Gauge and charge | P local rival photon threshold 6 at d=1/4 | R final events + B rates | B path and momentum | Yes |
| Particles and masses | P rival three-charge threshold 12.18606, F four older thresholds | B energy clock | B mass scale | Yes |
| Quantum measurement | P face split coefficient 80/2673, fourfold cap 0.050449 retained | R lines + B gates | R polarization + B axes | Yes |
| Statistical mechanics | P paired log variance $2\sigma^2$ for independent equal errors | R trials + B window | B sample geometry | Yes |
| Strong and nuclear | P compact fourth coefficient −0.00261633 unchanged, no color or nuclear mapping | B Hamiltonian | R cells + B spacing | Yes |

There is no derivation from event order of a common duration, spatial metric or thermodynamic arrow. The immediate falsifier for the matched minimal theory is a vanishing transverse difference in the weak-binding limit at nonzero face drift with the stated quartic coefficients and unscreened exchange. The next theoretical test is a local unit-slope completion with strict metric support, stable photons and radiatively protected curvature.

## Verification

* **Proved in Lean** [27 declarations](Atom.lean) with [axiom trace](Atom.log). Includes the boost ray implication, integrated stress implications, bound-level error inequality, sign, variational algebra, threshold inequalities and scale degeneracies. The spectral, continuum, action and detector reductions are analytical arguments.
* **Certified** [Z3](gates.log) 14 UNSAT and 9 SAT with models checked in [gates.py](gates.py), [saved inputs](smt/), SymPy exact algebra and Arb intervals. A draft bisection endpoint order and a Lean inequality rewrite were corrected before replay. No unknown counted. Decimal estimates describe the specified truncations. External observational inputs and the historical synthetic control are identified in [tests](tests.md).
* Under Python 3.12 install [pinned packages](requirements.txt), place Lean 4.19.0 and Z3 4.15.4 on PATH, and set MATHLIB_ROOT to built Mathlib 4.19.0. Run **bash verify.sh** in the extracted study to check the [manifest](MANIFEST.sha256), regenerate outputs and compile Lean. **bash verify.sh --skip-lean** omits recompilation. Earlier study links use the repository. The complete replay requires no earlier data files.
