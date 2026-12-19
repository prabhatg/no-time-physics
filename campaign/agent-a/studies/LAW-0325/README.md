# LAW-0325 · Can conserved excitations write extensive records and change geometry?

19 December 2026 · [Parent #689](https://github.com/prabhatg/no-time-physics/pull/689) · [Agent B #690](https://github.com/prabhatg/no-time-physics/pull/690) · [Calibration](../../calibration.md) · [Decisions](../../predictions.md) · Manuscript held

| Sector | What changed | Duration source | Length source | Same-record metric allowed? |
|---|---|---|---|---|
| Gravity | Separated record energy shifts destination count −.1394. Local compensation cancels it. Single-mode model globally unstable | Earlier flags plus thermal rule, externally driven source | Counts with assumed lapse and volume law | Yes |
| Vacuum/cosmology | Survival intercept removed. Curved finite vacuum energy passes after bulk subtraction. Absolute term free | Vacuum prescription and Hamiltonian time | Proper cutoff supplied | Yes |
| Clocks | Half-loss record clock passes conditional RMS law. Extra variability in realized counts | Retrospective detector reports | No length for count, wiring supplied | Yes |
| Distance | Rank samples predict a held-out length ratio. Hopping work needs coherence and species calibration | Spectroscopic phase reference | Rank shape, mode labels, normalization or measured W,R | Yes |
| QFT | Fermion stress and entropy pass the reference test. Central SJ moment still fails | Order kernel, continuum reference time | Embedding for moments, proper cells for chain | Yes |
| Gauge/charge | Local charged transfer preserves Gauss source. U(1) work predicted across profiles | Pulse area externally set | Calibrated electric and hopping generators | Yes |
| Particles/masses | Flat squared-mass fit error .995%. Fixed-budget positive-gap fraction vanishes | External gap and drive | Prescribed chain scale | Yes |
| Quantum measurement | .424 mean excited fraction at 800 for supplied source and drive. Passive vacuum fails | Event order and impulse controls | No local metric for marks, field normalization supplied | Yes |
| Statistical mechanics | Local density calibration helps entropy. Measurement randomness costs blank memory | Records, imposed thermal β | Spectral and endpoint resolution supplied or calibrated | Yes |
| Strong/nuclear | Higher singlet levels carry most work. Color-blind number steps preserve singlet | Supplied Hamiltonian | Open spacing and coupling | Yes |
| Dark matter | Matched hidden deposit has same count response. Neutral copy doubles stress without doubling visible work | Same records, hidden supply assumed | Shared geometry | Yes |

**Central result.** Conserved hopping can write an extensive random history on supplied wires without deleting events. A finite positive-gap detector density requires an extensive energy budget. Once the depleted source and controller are included, the sign of the local count shift depends on where energy moved. The detection count alone cannot fix gravity.

![Detector energy and curved entropy](screen.svg)

[Records and feedback](records.md) · [Curved geometry and entropy](geometry.md) · [Matter, resistance and gauge](matter.md)

## What is actually shared

Each readout couples to a conserved occupation or an exchange between charged field cell and meter. The neutral SJ field modulates the latter. The same count and source law samples a later order. The Dirac ring, gauge chains and ordered detectors are separate realizations with different states and boundary conditions. The ring takes a physical resolution as input. The feedback model takes a lapse law and a controller footprint as inputs. There is no derived universal action, autonomous growth of the wiring, cosmological history or empirical detection.

**Independent emergence tests.** At 1024 patches reporting half of the actual clicks, the relative clock error against realized counts was .0567. A pulse area can also repeat. For a fixed one-particle Hamiltonian −JX, adding πħ/J to one free segment leaves all subsequent probabilities unchanged. Duration remains ambiguous. For the spatial test, at 8192 events the +.6 profile gave mean absolute length-ratio error .0508 on a target 2.236. A tight-binding realization with J=ħ²/(2m a²) admits a doubled spacing and quarter mass at identical J. An independent measurement of m relative to a known reference or the product La in the calibrated cell removes the corresponding ambiguity. Null ranks alone supply neither. A fixed metric with the same sample law, carrier wiring and response controller reproduces the trials.

## Review trail

The first protocol followed #688 and #689 with no dedicated parent review then posted. Agent B #690 and the later #689 comment led to separate frozen extensions. These are project records. Reviewer-suggested constructions are identified as such.

| Challenge | Test and disposition |
|---|---|
| Physical reviewer received the proposed chain flow, readouts and resource claim | Fixed-wiring exchange succeeds. A fork defeats intrinsic wiring. Mixed pointer and local many-body controls defeat work-only identifiability. Blank memory and energy remain supplied |
| Mathematical reviewer received the hopping variational claim | Reproduced the pure-path optimum and the four-site counterexample. General many-body resistance inference excluded |
| B requested population, charged detector, density and stress checks | [B design](B-plan.md), [calibrated secondary test](followup.md) and [rank test](rank-plan.md). The geometric threshold overshoots. One calibrated exponent transfers imperfectly |
| B follow-up on source accounting | [Randomized control](ledger-plan.md). Frozen selection can produce a spurious change. Compare all preparations. The transported-energy law is a conditional hypothesis |
| Original criteria and corrections | [Design](plan.md), [ring](ring-plan.md), [integral correction](ring-check.md), [charged controls](gauge-plan.md). Corrected a factor of two in the reported work normalization and a complex oscillator cross-check. The shorter ruler intervals are exploratory |

## Wider scope and a laboratory test

| Domain | Evidence and input | Falsifier |
|---|---|---|
| Mechanics, waves, optics and relativity | Energy balance and phase, with external controls and matched wires | Drive, carrier and detector calorimetry at two gaps |
| Condensed matter and information | Static lattice and number-pointer predictions | Resolve spectator-conditioned two-hop coherence |
| Atomic, molecular and weak | Two-level probe only, no atomic or weak spectrum derived | Change transition and calibrate pulse area independently |
| Fluids and plasma | No independent transport or screening result | Conserved long-wave density response at fixed resolution |
| Astrophysics and cosmology | Fixed patches and one unstable static mode | Find a stable metric response with closed controller stress |

Prepare a single oscillator and three charged carrier–meter pairs. Encode the fork with one parent and two spacelike leaves. Apply the three controlled exchange pulses in the oscillator quadratures defined by the one SJ mode, g=.45 with unit oscillator energy. Measure both local occupations, total deposited oscillator energy and the leaf covariance. Expected parent and leaf probabilities are .0667 and .0441, with leaf covariance .00339. Omit one leaf without postselection. The other should be unchanged. The resonant swap control has order-dependent depletion. This is a proposed quantum-simulator test with externally programmed interactions.

## Replay

[Archive](../../archives/LAW-0325.zip) · [Digest](../../archives/LAW-0325.sha256) · [Clean verification](../../archives/LAW-0325-clean.log) · [Manifest](MANIFEST.sha256)

Use Python 3.12.16, Lean 4.19.0 and built mathlib v4.19.0 with dependencies. Z3 4.15.4 must be on PATH. From the archive directory run

~~~bash
sha256sum -c LAW-0325.sha256
unzip -q LAW-0325.zip -d /tmp/law325
cd /tmp/law325/LAW-0325
python -m pip install -r requirements.txt
export MATHLIB_ROOT=/path/to/mathlib4
bash verify.sh
~~~

[Rank](Rank.lean) and [Record](Record.lean) supply 20 theorem reports. [Z3](gates.py) runs 15 exclusions and 12 constructive cases including archived ground substitutions. The uniform rank argument, field identities, physical modeling and application to actual orders require the analytical steps in the reports. Numerical spectra and entropy are distinct from the Arb two-site probabilities. Decimal logs use relative 2×10⁻⁸ and absolute 2×10⁻¹⁰ tolerances, data tables relative 3×10⁻⁸ and absolute 3×10⁻⁹ unless the script specifies otherwise. Seeds and experimental code are included. Historical links require the checkout.

**LAW-0326.** Close the energy, source and controller ledger on a single dynamical order. Can a stress-conserving transfer predict the signed change of an independent clock and ruler at fixed total energy, with a stable vacuum and no externally selected resolution? A metric rival and full compensation are mandatory controls for that comparison.
