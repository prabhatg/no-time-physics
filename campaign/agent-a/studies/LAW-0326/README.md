# LAW-0326 · Can energy and pressure predict two independent geometric readings?

19 December 2026 · [Parent #691](https://github.com/prabhatg/no-time-physics/pull/691) · [Agent B #692](https://github.com/prabhatg/no-time-physics/pull/692) · [Calibration](../../calibration.md) · [Decisions](../../predictions.md)

| Sector | Change in this LAW | Duration | Length | Same-record fundamental metric allowed? |
|---|---|---|---|---|
| Gravity | Sharp passive-response exclusion. Radius focusing and finite-chain mass balance under Einstein constraints | R+B supported clocks | R+B area marks and supplied boundary | Yes |
| Vacuum and cosmology | de Sitter example. Saturation bounds a tower but vacuum stress mixes levels | B expansion prescription | B density and Planck units | Yes |
| Clocks | Two equal-mass sources with identical spatial geometry differ by .402% at the center | R+B ticks, exposure and lapse | B stations | Yes |
| Distance | Clock ratio predicts relative radial length within .00123 median error. A 2% efficiency bias defeats the signal | B slicing and phase | R+B √φ and field units | Yes |
| QFT | Boundary change worsens both stress moments. Order-only curvature unresolved | B state and null coordinates | B sampling resolution | Yes |
| Gauge and charge | Charged mass jump includes exterior electric field. Flux follows transport | B generator | B gauge chain and radius | Yes |
| Particles and masses | 24-site extrapolation error +.792%. Massive shell includes binding | B energy reference | B chain and shell scales | Yes |
| Quantum measurement | Identical occupations allow different phases. Controller pressure matters | R+B probe phase, reference | R+B calibrated stress probe | Yes |
| Statistical mechanics | Conditional register entropy below assigned horizon increment in this example | R+B flags and endpoint selection | B area normalization | Yes |
| Strong and nuclear | Singlet pressure and rest-energy conversion tested. Vacuum dominance bound fails | B Hamiltonian | B lattice and conversion | Yes |
| Dark matter | Additional .05 hidden energy inferred in a .15 mass jump with .10 visible | R+B visible ticks | B common metric coupling | Yes |

R denotes accessible records. B denotes supplied background, units or apparatus. No absolute scale was recovered from an unlabeled order.

**A clock can distinguish systems whose mass profiles and spatial rulers agree.** Holding total mass, energy density and surface conditions fixed, changing the support stresses changes the central lapse from .845897 to .842496. This is a theoretical comparison using known field equations. It excludes a mass-only clock in this setting. It is not an observation of a new force.

![Matched spheres and central lapse](pressure.svg)

## One question across the sectors

Can the same complete stress source govern both a time and a distance reading? Use metric variation against total stress, including support, energy depletion and flux. In the stationary weak limit an ordinary stable energy minimum with affine sources misses at least one normalized reciprocal response coefficient by 1/3. An Einstein constraint supplies the missing stress term. In the spherical limit that distinction is testable at identical mass. In interacting quantum matter the two response operators can fail to commute. These tests share a coupling principle. The quantum and spherical calculations have different state spaces. A single autonomous quantum spacetime has yet to be built.

* [Pressure obstruction, matched rivals and two interferometers](response.md)
* [Spherical dynamics, clock transfer and independent radius test](radial.md)
* [Matter, boundary sensitivity and the failed vacuum premise](matter.md)

The new speculative completion predicts x=−3y² for pure tension on its b=3 branch. A b=4 rival shares its linear response. Neither coefficient follows from the records or the Einstein benchmark. The instantaneous exchange can signal if treated as a fundamental remote interaction. This rules out that interpretation.

## Challenges and chronology

| Review or check | Resolution |
|---|---|
| #690 and parent comments, then [original design](plan.md) | Kept the source hole and controller. The shared-coin example appears in [Agent A’s follow-up](https://github.com/prabhatg/no-time-physics/pull/689#issuecomment-7871060146). The earlier attribution to B is withdrawn |
| Independent mathematics review of the reciprocal kernel and saddle | Sharp minimax bound and a stable cross-only rival. Self responses and common coupling are essential |
| Independent physical review of flip and matter coupling | Temporal current correction, oriented chain loophole, pressure variance and instability included. Controller footprint remains free |
| B #692 arrived after the pressure tests | [Separate spherical design](B-plan.md). Accept the density-remap criticism and label the #691 entropy result calibrated. Derive focusing for radius and test the extra term for area |
| Independent spherical review of shell jump, energy and volume | Added neutral travel-time check, exterior field energy, rest mass, negative flux warning and volume control |
| Fitted near clocks almost tied | [Secondary transfer](transfer-plan.md) and [matched spheres](sphere-plan.md). Synthetic data favor the generating model at new radii. A fundamental metric can reproduce them |

## Proposed simulator test

Program a radial null transport mesh in a tunable delay line with nodes labeled by advanced time and ray. Inject a pulse commanding ΔM=.1 from M=1. Independently monitor the outgoing step at radius 6 and two stationary oscillators at 6 and 12. The expected change in dr/dv is −1/60 and the steady near/far rate ratio changes from .894427 to .880631. A balanced controller pulse restores both. A second setting introduces charge .4 at the same total input, predicting −.014444 for the step. Logging the energy and support separately would test the implementation. The feedback law is programmed, so this simulator alone cannot demonstrate gravity emerging from matter.

## Reproduction

[Archive](../../archives/LAW-0326.zip) · [Digest](../../archives/LAW-0326.sha256) · [Clean verification](../../archives/LAW-0326-clean.log) · [Manifest](MANIFEST.sha256)

Python 3.12.16, packages in requirements.txt, Lean 4.19.0 and built mathlib v4.19.0, Z3 4.15.4 on PATH. Allow several GB of RAM for the 2,704,156-state problem. From the archive directory run

~~~bash
sha256sum -c LAW-0326.sha256
unzip -q LAW-0326.zip -d /tmp/law326
cd /tmp/law326/LAW-0326
python -m pip install -r requirements.txt
export MATHLIB_ROOT=/path/to/mathlib4
bash verify.sh
~~~

[Response](Response.lean), [Closed](Closed.lean) and [Radial](Radial.lean) together have 38 theorem reports. [Z3](gates.py) runs 21 exclusions and 13 constructive cases with substituted witnesses. The history case checks only a sum ambiguity. Solver statements cover their encoded domains. Field equations, operator extensions and sampling interpretations require the arguments above. Decimal comparisons use relative 2×10⁻⁸ and absolute 2×10⁻¹⁰ tolerances. Raw tables use the column order in their generators. The two inherited inputs are patch.dat and parent-mass.txt from #691. Links outside the study require the repository.

**LAW-0327.** Derive a causal stress-conserving update for the support and the source on one dynamical order. Hold total mass fixed, vary the pressure and predict an interior clock, an independent ruler and an exterior null from the same state. Require controlled curvature noise and a physical way of choosing the resolution. Manuscript held.
