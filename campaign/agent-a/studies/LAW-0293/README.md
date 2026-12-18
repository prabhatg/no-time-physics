# LAW-0293 · Can one dispersion protect light and matter?

**Yes at tree level in the shared model. No symmetry has been found that keeps the speeds equal after quantum corrections.** The main result is the distinction between a kinematically closed channel, a symmetry-forbidden transition, and a very weak but allowed decay. These require different tests. There is no claim of an observed anomaly.

## Predictions and cost

We checked the [parent #623](../LAW-0292/README.md), Agent B [#622](https://github.com/prabhatg/no-time-physics/pull/622) and the discussion before launching the [first test](forecast.md). After [additional challenges](response-plan.md), [B #624](https://github.com/prabhatg/no-time-physics/pull/624) arrived with the shared-dispersion proposal. The [new forecast](shared-plan.md) keeps that test separate. All three inputs are hashed. U remains the unimodular reference, E a prior and A optional. The 3 GeV sterile mass remains imposed. The four earlier threshold coefficients remain fitted with cost 8.

Score by $2p-2\Delta\log L$ for p additional continuous inputs at common calibration of the light mass scale, charge, gravity and reference units. Equal-likelihood costs below exclude apparatus, discrete representation choices and unmeasured UV functions. There is no joint data fit.

| Candidate | Cost | Prediction and result |
|---|---:|---|
| Lorentz-invariant control | 0 | Closed equal-species channels and protected common speed |
| Two charged scalars with temporal mixing | 4 for mass ratio and mixing, +2 for dynamical reference normalization | Photon cut 4 and width proportional to excess to power 3/2 verified. Equal mass restores the selection rule |
| Spatial Pauli shift | 2 for one shift at fixed mass | Nonzero out-of-plane vertex at photon energy 3 |
| Electron-only quartic | 2 for Λ | Asymmetric conversion near $12^{1/4}\sqrt{m\Lambda}$, retained from parent |
| Shared subluminal quartic | 2 for Λ, +2 for dynamical reference | Tree stability and delay pass. Matching the two renormalized speeds requires an extra counterterm or protection, at least +2 for one relative coefficient |
| Shared superluminal quartic | Same tree cost | All three kinematic openings possible. Splitting needs an allowed vertex |
| Positive spatial rivals | Same Λ cost plus kernel choice | Parent electron-only and new shared rational model avoid the tested decays. Both have instantaneous tails |

## What changed

1. [Spectral test](spectral.md). For a finite positive charged scalar multiplet with metric principal cone and arbitrary Hermitian first-derivative mixing, the exact pair threshold reduces to an optimization over two internal vectors. All-energy kinematic closure across the block forces scalar shifts. Exact unit centered slope of an isolated driftless lowest mode removes its curvature. A separate conditional argument uses microcausality and full spectral support.
2. [Tree current](vertex.md). A commutator test separates protected species from mixing. The worked example has a positive decay rate in a controlled interval calculation. Lowering the mass difference can move the threshold downward while making the photon much longer-lived.
3. [Universal alternative](shared.md). Sharing one subadditive spatial function removes the original metric-photon premise. The common model closes conversion, Cherenkov radiation and equal-charge breakup, and gives the same free dispersion for scalar, fermion, vector and tensor modes. The price is loss of strict local propagation in the tested completion.
4. [Quantum correction](radiative.md). With one Dirac species, matched regulator shells and no compensating counterterm, the leading speed difference is $e^2(M_{\rm hi}^2-M_{\rm lo}^2)/(16\pi^2\Lambda^2)$. Two gauges agree. This power correction is scheme dependent. Rescaling one shell cancels it, exposing the need for physical matching.
5. [Clocks, records and data](records.md). Fixed charge adds a reservoir response missing at fixed rate. Wall stress is needed to recover the isolated static mass. Timing constrains the shared tree theory even when survival contains no information. Nuclear composition and detector matching remain open.

![Photon width approaching the independently conserved limit](width.svg)

## Eleven-sector ledger

P means conditional prediction, I imposed and F fitted. R records an operational count or readout. B denotes supplied background or calibration. A metric with identical records is still allowed in every row.

| Sector | Change or retained number | Duration | Length | Metric possible |
|---|---|---|---|---|
| Gravity | P temporal benchmark acceleration 1.147264. Shared model unit free fall at rest | R phase + B lapse | R positions + B geometry | Yes |
| Vacuum and cosmology | P quadratic delay coefficient 3/2. Retain [stiff fraction](../LAW-0292/tests.md) below 8.59 × 10⁻¹⁵ at 0.26 eV under prior assumptions | B expansion + R arrivals | B FLRW metric | Yes |
| Dark matter | I 3 GeV unchanged. No production or clustering mechanism | B history | B geometry | Yes |
| Clocks | P temporal benchmark internal redshift 1.060074 | R cycles + B rate | B potential profile | Yes |
| Distance | P temporal benchmark Bohr radius 243.391 at α=1/137 | R detections + B cuts | R scattering + B momentum unit | Yes |
| QFT | P one-loop speed mismatch 5.81 × 10⁻⁸ for illustrative shell fraction 0.01 | B generator | B cutoff + R spectra | Yes |
| Gauge and charge | P temporal benchmark photon threshold 4, vanishing current at exact mass symmetry | R decays + B exposure | B path + R momenta | Yes |
| Particles and masses | P temporal kinetic mass 1.12576, F four historical thresholds unchanged | B frequency unit | B mass calibration | Yes |
| Quantum measurement | P width/e² 0.000279083 at K=5, fourfold cap 0.050449 retained | R clicks + B gates | R tags + B optics | Yes |
| Statistical mechanics | P classical fixed-charge threshold shift 147/(64 I), quantized variance open | R samples + B equilibrium | B volume | Yes |
| Strong and nuclear | P [fourth coefficient](../LAW-0291/string.md) −0.00261633 unchanged. Covariant quark and gluon prescription only | B Hamiltonian | R cells + B spacing | Yes |

The reference carries energy and momentum but its timelike state and Λ are supplied. No absolute duration, distance or thermal arrow has been recovered from a causal order. In a material, fluid or plasma, screening and medium dispersion can imitate the photon effects. Vary density and extrapolate to vacuum before assigning a fundamental coefficient. No new equation of state, weak rates, accelerating cosmology or compact bulk result.

## Adversarial review and reproduction

Two independent reviewers received the local pencil. The mathematical reviewer derived the optimized threshold, spectator bound and projected spectral test. The physical reviewer identified the diagonal selection rule, noncommuting vertex and degeneracy test and derived the threshold rate independently. The quartic estimate retains the spatial identity term in the complementary block. The later reviews split the photon determinant and electron self-energy, with independent Feynman and Coulomb gauge checks. The principal revision to the B proposal is that weak concavity allows collinear equality and a common tree dispersion does not protect the renormalized speeds. The old gap–radius product is a consistency check. The [measurement discussion](records.md) qualifies transfers to ordinary matter.

* **Proved in Lean** [24 local declarations](Cone.lean) and [15 shared declarations](Shared.lean), with [first](Cone.log) and [second](Shared.log) axiom reports. They certify scalar inequalities, rigidity implications, selected phase-space and reservoir identities and the universal kinematic reductions. The spectral analysis, asymptotic matrix argument, functional determinants, coupled gravity assumptions and full physical interpretation are analytical.
* **Certified** [15 Z3 UNSAT and 8 SAT](gates.log). Witnesses re-evaluated, [queries](smt/) regenerated and replayed. Exact SymPy checks in [matching](match.log) and [loops](loop.log). [Arb intervals](width.log) bound the specified rate integral. An initial interval power at a zero-crossing gave NaN and was replaced by direct interval multiplication. Draft Lean syntax and inequality errors were repaired. Decimal estimates and external limits have the scope stated in each report.
* **Replay** with Python 3.12, [pinned packages](requirements.txt), Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib 4.19.0. Run **bash verify.sh** in the extracted directory for [manifest](MANIFEST.sha256), log, figure, SMT and full Lean replay. **bash verify.sh --skip-lean** skips compilation only. Parent links require the repository.

**Next decisive challenge.** Match a physical on-shell speed difference in two regulators with the same measured inputs. Look for a symmetry enforcing one speed without an independent relative counterterm, while replacing the spatial tail by genuinely causal degrees of freedom. Keep the signed eight-site and compact bulk questions open. Manuscript held.
