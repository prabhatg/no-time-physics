# LAW-0327 · Can a pressure clock predict the fourth returning pulse?

19 December 2026 · [Parent #693](https://github.com/prabhatg/no-time-physics/pull/693) · [Agent B #694](https://github.com/prabhatg/no-time-physics/pull/694) · [Calibration](../../calibration.md) · [Decisions](../../predictions.md)

| Sector | What changed | Duration | Length | Same-record metric allowed? |
|---|---|---|---|---|
| Gravity | Bounded stress selects a radial frequency profile. Positive graph constraint reproduces the central contrast | R+B phases and lapse | R+B shell counts and area | Yes |
| Vacuum and cosmology | Vacuum term reverses the sign of lapse flux. No expansion model added | B static normalization | B Λ and radii | Yes |
| Clocks | Three phase pairs determine a fourth. Reciprocal detection suppresses a false signal | R phase ratios, B absolute rate | B station and gap profile | Yes |
| Distance | Recovered proper radius 10.3688 ± .0045. Radar distance varies at fixed proper radius | R+B timed echoes | R+B density calibration | Yes |
| QFT | Central field moment improves at 2400 events, size dependence remains | B state, null labels | B domain and mass units | Yes |
| Gauge and charge | Electric energy has double weight in lapse source. Tested gauge-preserving gap scaling | B drive and energy | B generator scale | Yes |
| Particles and masses | 26-site mass extrapolation error +.645%. Mass-only tuning fails strain transfer | B spectroscopy | B chain spacing | Yes |
| Quantum measurement | Pair supplies second harmonic. Mixing branches loses a covariance in one mean metric | R+B records and proper frequency | B shell marks | Yes |
| Statistical mechanics | Gibbs thermometers recover static Tolman factor. Reading the drive reduces stress contrast | R+B populations and gaps | B apparatus placement | Yes |
| Strong and nuclear | Supported singlet passes virial comparison. SLy active pressure sensitivity +.293 km | B material units | B box and stellar EOS | Yes |
| Dark matter | Removing 40% of the radial drive changes central rate at the same mass | R+B relative clock | B shared geometry | Yes |

R indicates record access and B a supplied scale, calibration, geometry or apparatus. Neither absolute duration nor absolute length moved to records alone.

**Finding.** The two equal-mass, equal-length spheres from LAW-0326 can be two phases of a single semiclassical oscillator model. At fixed density, zero flux and unbounded phase winding, bounded stress selects the gap profile. Its light rays preserve the cross ratio of four clock phases. A second pressure waveform passes the same endpoint tests and breaks the relation. The model requires tuned material and prearranged coherence. No empirical measurement or claim of literature priority is made.

![Returning light in the two waveform models](echo.svg)

* [Derivation, independent ray methods and laboratory discriminator](phase.md)
* [Spatial graph, clock calibration, causal limits and coupled test](graph.md)
* [Quantum obstruction, gauge, field, tension and stellar tests](matter.md)

## What survives adversarial review

| Challenge | Consequence |
|---|---|
| B #692 at start, then [original protocol](plan.md) | Keep full stress and separately test radius and clock |
| Independent mathematical reviewer received phase gradient and lifetime claim | Infinite winding is essential. Added the endpoint-matched waveform and verified the harmonic test |
| Independent physical reviewer received oscillator, pressure and ray equations | One spin lacks the second harmonic. Two spins suffice on product states. Bell and classical mixture counterexamples restrict closure |
| [B #694 extension](B-plan.md) after initial ray tests | Tested lapse on counted edges, untapered central states, tension, active gravity and swapped detectors. Corrected comparison of numeric tables including zeros. The old saturation coefficients are model choices |
| [Integrated graph test](coupled-plan.md) and [gain challenge](systematics-plan.md) | Four-phase relation survives noisy lengths but a .114% quadrature gain imbalance imitates the rival. Reciprocal channels and a fifth phase can expose it |
| Causality, scale and metric alternatives | Single spherical outlet and fixed mass protect the static exterior. Arbitrary elliptic updates can signal. A fundamental metric and classical oscillator can copy these records |

The common law being tested is local conservation of the complete stress source with a constrained gravitational response. The spin medium, graph, quantum field and microscopic chain checks have separate calibrations. The chain does not yet generate the full medium. A stationary exterior does not supply a causal preparation of different interior branches.

## Replay

[Archive](../../archives/LAW-0327.zip) · [Digest](../../archives/LAW-0327.sha256) · [Verification](../../archives/LAW-0327-clean.log) · [Manifest](MANIFEST.sha256)

Python 3.12.16 with requirements.txt, Lean and built mathlib 4.19.0, Z3 4.15.4, g++ 14.2 with OpenMP and C++20. Allow several GB for the 26-site eigenproblem. From the archive directory run

~~~bash
sha256sum -c LAW-0327.sha256
unzip -q LAW-0327.zip -d /tmp/law327
cd /tmp/law327/LAW-0327
python -m pip install -r requirements.txt
export MATHLIB_ROOT=/path/to/mathlib4
bash verify.sh
~~~

[Stress](Stress.lean), [Echo](Echo.lean) and [Graph](Graph.lean) have 32 theorem reports. [Z3](gates.py) checks 18 UNSAT and 13 SAT with archived substitutions. Analytical field equations, continuum differentiation and interpretations are separate. Logs compare decimal tokens at absolute 2×10⁻¹⁰ and relative 2×10⁻⁸. Numeric data arrays use absolute and relative 2×10⁻⁸. Run bash parent.sh /path/to/unpacked/LAW-0326 for the optional parent numerical comparison with the new array reader. Its [local replay](parent.log) passed. Prior archives are unchanged. Raw column order follows each generator. Repository links require the checkout.

**LAW-0328.** Test a local process that prepares the pressure mode and preserves stress–geometry covariance after a real measurement. Require consistency of all branches with no controllable remote change outside the light cone. Hold out the swapped-channel five-pulse experiment, a temperature reading and an independent material ruler. Manuscript held.
