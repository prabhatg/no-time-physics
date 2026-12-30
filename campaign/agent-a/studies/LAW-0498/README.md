# LAW-0498 · When can a recoil tell time?

| Sector | Change and test that could fail | Time and distance inputs |
|---|---|---|
| Gravity | Conditional veto models lose contrast too quickly. Reverse a potential modulation and measure the actual phase slope. We have no active source law. | Hold tags, terrestrial field and height supplied |
| Vacuum and cosmology | No expansion or vacuum source derived. Compare spectral gaps after a common redshift against matter clock ratios. | Epoch, metric and path supplied |
| Dark matter | No abundance or coupling prediction. Test for an unobserved recoil partner through missing work and sign reversal. | Laboratory delays and axes supplied |
| Clocks | A relative timing fraction follows from matching energy levels. Swap two references of identical variance. | Relative phase record, supplied gap, origin averaging and ℏ. No length from it |
| Distance | Translation sensitivity can be calibrated separately. Check tensor closure in two axes. | Known displacements and delay standards |
| QFT | A relativistic energy gap changes the conversion. Measure a momentum sweep including inelastic channels. | Dispersion scale, time and momentum coordinates supplied |
| Gauge and charge | A field can separate canonical and mechanical momentum. Reverse the field and compare readouts. No charge quantization derived. | Calibrated fields, axes and delays |
| Particles and masses | Opposite kicks permit a redundant inertia estimate. Check different masses, detector bins and impulses. | Independent spatial, energy and time calibrations |
| Nuclear and strong | DINS data restrict possible motional information. Repeat with isotope substitution. No binding spectrum derived. | Thermometry, scattering units and nuclear masses supplied |
| Quantum measurement | One detector can test the local equality even with losses. Include no-click events and vary blur. | Supplied origins and translations |
| Statistical mechanics | Thermal and number states at equal kinetic energy can differ ninefold. Test timing at fixed mean occupation. | Equilibrium and trap scales supplied |
| Condensed matter, fluids and plasma | Lattice dispersion predicts sinc factors. Change pitch at fixed curvature and look for a collapse of the response. | Pitch, hopping energy and drive supplied |

A fundamental metric and ordinary quantum evolution remain possible in **every row**. The common mechanism is a momentum exchange that turns spatial sensitivity into a measurable relative phase. The reference determines how much of that phase can be read. Neither exchange strength nor masses were derived.

![Energy references and measured cesium contrast compared with three conditional event models](test.svg)

## Main result

**Two clocks can have the same mean energy, spread and standalone precision, yet one reads 80% of a particle's timing information and the other reads zero.** This is a prediction for an idealized experiment. A free clock origin is disallowed. Both references have the same energy variance in recoil-gap units, but only one has levels separated by the gap. Even the full histogram of work done on the particle cannot replace a measurement of its coherence.

1. [Recoil, inertia and the finite reference](model.md). For quadratic kinetics let D be the average timing Fisher information for opposite impulses minus the no-impulse value. If the work averaged over signs is ε then $mD=2\epsilon F_X$, where $F_X$ measures sensitivity to spatial translations. This holds for nonstationary preparations and, locally, for one common detector after undoing the impulse. In a two-mode clock of coherence c and gap $\Delta=2|pq|/m$ with an independent reference of energy variance $\sigma_B^2$, energy-preserving observations give
   $$F_{\rm rel}\le \frac{c^2\Delta^2}{\hbar^2}\frac{4\sigma_B^2}{4\sigma_B^2+\Delta^2}.$$
   Exact equality for a finite pure reference at nonzero signal selects binomial weights on a matched ladder. Correlations prepared before the experiment can evade the product bound.
2. [Existing measurements](data.md). Sodium recoil slopes give 3.06 ± .10 against 3. The ion readout distinguishes preparations. The cold slit point strains the nominal calibration. Neutron data give conditional thermal ranges. None is a direct test of the matched reference swap.
3. [Agent B's visibility question](visibility.md). The universal loss claim fails without a specified route for the phase. A distribution-sensitive bound improves the previous classical score test. Across 44 Xu contrasts and eight Panda scans the independent-arm model crosses the adjusted threshold in 12 cases, the joint classical model in five and the coherent joint model in one. These are conditional crossings within reused data. No counts are independent discoveries.

The testable contribution is a set of shared constraints and a way to break a stronger hypothesis. The strongest energy-only closure fails. Standard timed quantum mechanics predicts the surviving equalities and the reference swap. There is no empirical preference for fundamental or emergent time here, no derivation of space and no evidence yet of a new interaction.

## What was checked first

The latest available B review at the start was [#1048](https://github.com/prabhatg/no-time-physics/pull/1048). Checked [#1049](https://github.com/prabhatg/no-time-physics/pull/1049) and replayed the LAW-0497 archive, eight logs and figure before freezing [the gate](https://github.com/prabhatg/no-time-physics/commit/92f4b7d3dc7411d6625a3a5cdc80eb97c7adc1b3). B's [#1050](https://github.com/prabhatg/no-time-physics/pull/1050) appeared during the work. Its ledger confirms the tight-binding identity, the 1/3 to 2/7 nonuniform-chain counterexample and the autonomous compensation null. No kinetic phase is credited to a controller that repays it in full. Option 1 is addressed by the separate score tests and the failure of an unrestricted bound.

Reviewed the prior evidence index and relevant records, with detailed replay concentrated on the latest sequence. Earlier finite references and clocks (0082, 0108, 0111–0118) warn that an invariant measurement and a prepared phase are distinct resources. LAW-0484–0489 leave geometry, internal memory and event order ambiguous. LAW-0490–0493 separate clock rates, phase harmonics, resource budgets and common histories. LAW-0494–0497 add signed routing, comoving records, coherent recoil and explicit controllers. This work changes no prior dataset or conclusion. [Earlier handoff](../../LAW-0497-handoff.md).

**Emergence ledger.** Event ordering, an admissible translation group, angle, dimension and energy spectrum enter as inputs. One can compare phase increments without a shared time origin. The rate in seconds still needs a gap and ℏ. Information about length is measured against a controlled translation. Neither causal precedence nor the thermodynamic arrow follows. The main matched swap specifies four dimensionless design choices (balanced probe, nonzero coherence setting, reference size four, and the two-level alternative at offsets ±1 about the mean of two gaps, with the balance fixed by symmetry). The 4/5 and 0 are outputs, not constants of nature. The inherited visibility model separately imports a phase per opportunity, a load and exposure in microscopic units. **Zero new fundamental dimensionless constants derived.** No manuscript or canonical T/G allocation.

## Reproduction and adversarial review

The independent [mathematics](metric-audit.md), [ion](ion-audit.md) and [slit](slit-audit.md) reviews challenged the original gate. They found the work-histogram counterexample, a nonidentifiability of capacity from detector response and a cold-end discrepancy. Revisions preserve all three. The signed-detector extension, reference equality theorem, sodium, thermal, rotor and score analyses were subsequently checked by the lead with formal or numerical controls. Agent B has not reviewed this checkpoint.

* [Work.lean](Work.lean) and [axiom transcript](Work.log), [successful run](https://github.com/prabhatg/no-time-physics/actions/runs/52829738168), Mathlib v4.19.0. All 36 declarations checked without sorry. See signedTransfer, echoWork, echoReadout, tensor, oddBound, reference, sectorLoss, binomialEquality, envelope, dualDisk and scoreWitness. The quantum reduction, infinite sums, thermodynamic assumptions, equality classification, curvature and experimental interpretation remain analytical. No laboratory observation was proved by Lean.
* [Z3](checks.py) uses libz3.so.4 via ctypes. The 34 [results](checks.log) comprise 19 unsatisfiable negations and 15 satisfiable algebraic witnesses. Run python3 checks.py --queries for the SMT-LIB. The formal tests check reduced equations, including boundaries and model escapes. An algebraic witness alone need not be an entire physical model.
* [Archive](../../archives/LAW-0498.zip) · [SHA-256](../../archives/LAW-0498.sha256) · [clean run](../../archives/LAW-0498-clean.log) · [manifest](MANIFEST.sha256). Run **bash verify.sh --skip-lean** from an extracted copy with Python 3.12 and Z3 (local 3.12.16 and 4.13.3). For full replay invoke **bash verify.sh** with lean on PATH in the Mathlib 4.19.0 environment. No Python packages or data downloads required. Ten output logs and the figure are compared bytewise. An initial hand-entered nonbinary variance in the reference test was corrected from 114/25 to 124/25 after the independent sum failed. No input was changed.
* [Experimental design and next question](../../LAW-0498-handoff.md).
