# LAW-0294 · Can one symmetry protect both speed and dispersion?

**We can protect the leading speed in the isotropic lattice model. The next momentum term still separates matter and light.** A different local continuum theory produces the same free poles for several spins but loses the shared dispersion under a quantum correction. These are model tests. There is no experimental discovery or completed theory of gravity.

## Prediction and parameter ledger

We checked [#625](../LAW-0293/README.md) and B #624 first and fully replayed the parent. [B #626](https://github.com/prabhatg/no-time-physics/pull/626) arrived during the continuum analysis. Frozen targets are [local](forecast.md), [gravity](gravity-plan.md), [quartic](curvature-plan.md), [spectators](species-plan.md) and [lattice](lattice-plan.md). The last three are follow-up challenges after earlier results, with reviewer inputs recorded.

U remains the unimodular reference, E a prior and A optional. The sterile 3 GeV mass is imposed. Four earlier fitted thresholds retain penalty 8. Compare models by $2p-2\Delta\log L$ for p new continuous parameters beyond calibrated charge, light mass, gravitational normalization and reference units. Only equal-likelihood costs are available. The choices of field content, counterterms, foliation and boundary conditions matter independently.

| Candidate | Cost | Frozen prediction and outcome |
|---|---:|---|
| Relativistic control | 0 | Protected speed, no curvature beyond ordinary dispersion |
| LAW-0293 spatial resolvent | 2 for Λ plus reference normalization if dynamical | Power-sensitive speed difference in parent scheme, instantaneous tail |
| Local paired fields, either sign | 4 for g,M | Matched tree poles, finite fastest front outside low cone, nonzero relative log at benchmark |
| Signed root | Same family, one tuned relation | Leading speed log vanishes with light mass subtraction. Quartic log split 5.373737 in specified units |
| Common-speed charged copies | Arbitrary total weight | Cannot repair both coefficients under the stated matching |
| Unequal spectator | +4 for speed and charge | Can match two coefficients for the tagged species only |
| Static rivals | +2 per added coupling | Tensor-wave calibration permits different force strengths and even zero exterior correction |
| Isotropic Wilson lattice | 2 for a, plus orientation if inferred | Leading speed protected. Quartics differ and a conversion threshold returns |
| Anisotropic Wilson lattice | +2 for ξ, separate velocity tuning if imposed | Finite-grid one-loop split at ξ=2. Continuum integration estimate numerical |
| Leapfrog | 2 for spacing, +2 if step ratio free | Strict support and three free two-body closures at τ=1/2. Interacting protection open |

## Results

1. [Local continuum fields and gravity](local.md). The replacement for an instantaneous kernel is an additional propagating mode. At g=120/169 the two fronts travel at 17/13 and 7/13 in infrared units. The minimal linear tensor extension predicts a force enhancement of 12.37% at Mr=1. Static source rivals prevent a unique inference from the free waves.
2. [Quantum matching](quantum.md). Exact arithmetic finds a relative logarithm of −110899/668304 times $e^2\ln(H/L)/(4\pi^2)$ for the positive benchmark. Changing the sign of a high spatial Dirac eigenvalue preserves the free spectrum and changes this prediction. At a tuned zero the next coefficient fails. A combination insensitive to any number of copies with the same polarization ratio still excludes a simultaneous match. The calculation is restricted to UV logarithms, matched light mass and minimal couplings. It does not exclude independent finite counterterms.
3. [Lattice analysis](lattice.md). Permutation symmetry protects the two-derivative kinetic terms, with no corresponding equality of fourth-order terms. A spherical embedding proves free leapfrog closure where the outer arcsine alone would not suffice. Equal leading speeds, reflection positivity, strict real-time support and matched higher dispersion remain separate requirements.

## Eleven sectors and emergence

P is a conditional prediction, I imposed and F fitted. R indicates records or counts and B a supplied rate, metric, dynamical law or calibration. Each row refers to the specified candidate only. No cross-model likelihood is assumed.

| Sector | Change or retained number | Duration | Length | Fundamental metric allowed |
|---|---|---|---|---|
| Gravity | P minimal force ratio 1.12365 at Mr=1, static ambiguity survives | R phase + B lapse | R positions + B slice metric | Yes |
| Vacuum and cosmology | P axis delay coefficient 1/4. [Stiff bound](../LAW-0292/tests.md) below 8.59 × 10⁻¹⁵ retained conditionally | R arrivals + B expansion | B FLRW geometry | Yes |
| Dark matter | I 3 GeV unchanged. Neither heavy modes nor doublers have a derived relic density | B production history | B geometry | Yes |
| Clocks | P local S drift coefficient 0.499832 at m/M=0.01 | R cycles + B cuts | B potential geometry | Yes |
| Distance | P calibrated radius 27400/M | R detector events + B gates | R form factor or site count + B scale | Yes |
| QFT | P isotropic dimension-four speed difference zero, ξ=2 numerical coefficient 0.00677052 per e² | B transfer rule | R modes + B spacing | Yes |
| Gauge and charge | P Wilson photon threshold smaller share 0.146447 | R tracks + B exposure | R wave vectors + B units | Yes |
| Particles and masses | P induced mass coefficient 39/238 at positive benchmark. F four older thresholds unchanged | B energy standard | B M or a | Yes |
| Quantum measurement | P ideal conversion depth 0.668516 at momentum M | R preparations + B phase cut | R channels + B baseline | Yes |
| Statistical mechanics | P paired timing information 13/9 of one axis for fixed lags | R samples + B lag model | B propagation geometry | Yes |
| Strong and nuclear | P compact coefficient −0.00261633 unchanged. Plaquette area law related only qualitatively | B Hamiltonian | R cells + B spacing | Yes |

**Duration test.** Isotropic Euclidean steps are transfer labels. A positive transfer matrix defines energy and permits analytic continuation. This does not identify a laboratory tick with a Euclidean step. Leapfrog counts physical updates by assumption, with a supplied step ratio. The continuum beat requires preparation and readout events. No model derives a common absolute rate or thermodynamic arrow.

**Distance test.** Elastic momentum transfer and the relative population of the two propagating branches probe spatial calibration separately. A lattice displacement counts sites. Equal temporal and spatial action weights are imposed. They do not determine a in meters, or identify a background-independent causal order. The [previous fourfold test](../LAW-0293/records.md) remains unchanged, including the 0.050449 calibrated triple ceiling. Inject upstream of shared detector gates, log silent starts and reverse propagation. In a material, fluid or plasma, density-dependent refraction, losses and collective modes can imitate dispersion. Check vacuum extrapolation before a microscopic interpretation. No weak decay rates, nuclear spectrum or new fluid equation of state were obtained.

## Review, evidence and replay

The physical reviewer independently checked the doublet, constraint and static response, proposed the longitudinal and tidal rivals and contributed the lattice Lean proofs. The loop reviewer derived the mass rotation and signed cancellation and independently checked the Wilson sums. We corrected two intermediate Wilson vertex contractions before the independent grids agreed. A generic symbolic eigensolver failed on complex sorting, so the benchmark uses the exact determinant. A floating polynomial solver failed to converge at a repeated endpoint. Exact polynomial root counts replace it. The static residue was rechecked with the longitudinal coefficient fixed before taking the pole limit. No unresolved computation is counted as a pass.

* **Proved in Lean** [25 doublet and polynomial declarations](Doublet.lean), [11 lattice declarations](Lattice.lean), [first](Doublet.log) and [second](Lattice.log) axiom reports. These prove the displayed algebraic implications under their premises. The loop reductions, gauge constraints, spherical proof, positivity interpretation and gravitational model are analytical.
* **Certified** [13 Z3 exclusions and 8 witnesses](gates.log) with [saved queries](smt/). Exact [spectrum](tree.log), [loop substitutions](running.log), [independent residues](check.log), [thresholds](sky.log) and Arb tests. [Wilson sums](wilson.log) are interval checked at N=8,16 and numerical at larger N. Finite-grid errors do not bound the infinite-volume integral.
* **Replay** with Python 3.12, [pinned packages](requirements.txt), Lean and Mathlib 4.19.0 and Z3 4.15.4. Set MATHLIB_ROOT to the built tree and run **bash verify.sh** inside the study. The [manifest](MANIFEST.sha256), analysis logs, diagram, SMT inputs and Lean outputs are replayed. **bash verify.sh --skip-lean** omits compilation. Earlier links use the repository.

**Next decisive test.** Can reflection positivity survive a gauge-covariant improvement matching photon and chiral-fermion quartics, and can any symmetry keep that match at one loop? Test the actual transfer spectrum, including unwanted poles and conversion amplitudes. Nonlinear gravity, the compact bulk and the signed eight-site sum stay open. Manuscript held.
