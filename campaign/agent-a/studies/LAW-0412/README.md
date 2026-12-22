|Sector|Falsifiable check and movement|Time input|Distance input|
|---|---|---|---|
|Gravity|Control. Remove the exact Planck relation but keep x ≤ .022. The charged bound survives.|Energy standard|Portal scale|
|Vacuum and cosmology|Moved. Even doubling the .0642 eV mass screen fails under combined stress.|Expansion history|BAO ruler|
|Dark matter|Control. A small right-block singular value could suggest a sterile line. The full spectrum supplies no viable relic.|Decay exposure|Halo column|
|Clocks|Control. Rescaling every mass standard leaves the determinant test unchanged.|Frequency ratio|None for the invariant|
|Distance|Control. A common baseline shift cannot alter the mass product at matching.|Phase readout|Reactor baseline|
|QFT|Deep. Project the general triplet beta function. One loop preserves rank. Two loops can fill both directions.|Local evolution|Renormalization scales|
|Gauge and charge|Moved. Check the weak multiplicity and scalar phases explicitly. No change in neutron charge.|Gauge calibration|Right-breaking scale|
|Particles and masses|Deep. Joint determinant bound excludes the frozen radiative origin for every admitted charged fit.|Mass unit|Thresholds|
|Quantum measurement|Moved. Check whether the fixed-vertex mass floor could hide in a conventional beta endpoint.|Live time|Tritium column|
|Statistical mechanics|Control. Even favorable orientations and noncommuting histories fail. No thermal abundance inferred.|Reheating history|Thermal volume|
|Strong and nuclear|Control. Check that no new color multiplet runs. No fresh proton or double-beta prediction survives.|Nuclear exposure|Lattice scale|

# LAW-0412 · Can quantum corrections supply both missing neutrino masses?

**Yes for the number of masses. No for their size.** Starting with one heavy family direction, the two existing lepton couplings generate two more at the leading order that can change rank. For the two charged examples, the second mass is about 10 TeV and the third is about 0.6 MeV. The respective necessary floors from LAW-0411 were 124 TeV and 18 GeV. The smallest mass is short by roughly thirty thousand times.

[Public freeze, 22 December 2026 at 14:35:34 UTC](https://github.com/prabhatg/no-time-physics/commit/7f07d0509df67267a1a157a46612ca052741ff68) · [Mechanism and proof](study.md) · [Physical check](physical412.md) · [Independent mathematical analysis](math412.md) · [Data and designs](tests.md) · [Closing decision](register.md) · [Review brief](../../LAW-0412-handoff.md)

![The charged examples generate two masses below their floors. Across the full box the light mass sum exceeds the screen.](results.svg)

## Why two examples are enough to illustrate but not to decide

A six-by-six determinant ties the product of all six masses to the charged sector. This gives a test across the entire frozen set, including right rotations the experiments do not measure. Changing the flavor directions as the energy scale changes can increase rank. We bounded the size of that effect without choosing their paths.

|Assumptions|Guaranteed sum of the three smallest masses|
|---|---:|
|Changing directions, unit normalization|Above 0.497 eV|
|Also allow two extra log units|Above 0.470 eV|
|Maximum normalization instead|Above 0.140 eV|
|Both changes|Above 0.1325 eV|
|Frozen target, conditional cosmology|Below 0.0642 eV|

The result uses the specified tree relation between matching masses and the light-mass screen. The last bound is only 0.0041 eV above the doubled screen. **Do not generalize it to every perturbative theory.** The changing-vertex test limits both the Yukawa strengths and accumulated differential rescaling. It does not decide a loose 1 eV ceiling per state. With fixed vertices the largest of the three smallest masses exceeds 1.178 eV even with both stress changes.

The line stays closed. The new result is the quantitative exclusion in this family. Multiple scalar doublets generating full rank at two loops is established prior work. The closed test yields no conditioned double-beta score and no unconditional constant. Preserve the manuscript hold.

## Replay

Use Python 3.12 in a clean environment. The [workflow](../../../../.github/workflows/law-0412-check.yml) shows Lean and Mathlib 4.19 setup.

```bash
python -m pip install -r requirements.txt
bash verify.sh
# Numerical, independent and algebraic checks without Mathlib
bash verify.sh --skip-lean
```

[Lean](Work.lean) covers the squared determinant for arbitrary block dimension, congruence of a rank-one tensor, scalar inequalities, a normalization step and a two-direction determinant. The physical contraction and singular-value calculus are analytical, supported by [component tests](bridge412.py), [rational checks](math412.py), [a second enclosure](rotate412.py), [Arb and Z3](gate.py) and [direct matrix computations](run.py). Replay checks all eight Python logs, the SVG and the six Lean axiom reports. The charged data and old fit rows are included.
