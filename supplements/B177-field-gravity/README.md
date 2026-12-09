# How an electric calorimeter distinguishes the gravity of two clock-equivalent sources

This unnumbered B177 transfer connects the G507 dynamical electric link to a G525-type self-gravitating shell. When the electric Hamiltonian and ℏ are multiplied by the same factor, G507's two material states have the same clock evolution. In both held-out preparations the probability of the right tag was 0.704023929465. The conditional right-tag electric energy, inferred from ensemble calorimetry and the known two-valued spectrum, changed from 0.792 to 2.112 electric energy units. [Imported tag and energy observations](upstream/G507/instrument.json) · [Original paths, hashes and scoped histories](upstream.json)

A separately calibrated actuator added 0.32 units of comoving shell rest mass per electric energy unit. A classical tag selected one of two separately prepared, spherically symmetric spacetimes. All shell branches started at radius 5.5 with inward proper speed 0.32. At the same interior inertial clock gate of 1.15 units, the separately defined instruments gave the following ensemble expectations.

| Reading | Low energy scale | High energy scale |
|---|---:|---:|
| Exterior gravitational mass | 0.528222213 | 0.796409944 |
| Moving shell’s proper-clock interval | 1.093605357 | 1.092643030 |
| Static exterior receiver’s interval between arriving pulses | 1.673321133 | 1.812401177 |
| Independently marked circumference at the gate | 32.322656120 | 32.304383162 |

The shell clock and exterior receiver answer different operational questions. The circumference uses its own length standard and the supplied spherical geometry. All four forecasts used the same gain and read the source through its branch distribution. A clock-only predictor restricted to the common G507 clock record must assign the same mass to both preparations. On this held-out pair at least one absolute mass error would then be 0.134093865 or larger.

**Averaging the mass before solving changes the answer.** For common initial radius R and speed, the Schwarzschild mass parameter of a dust shell is M(m)=γ₀m−m²/(2R). The difference between the mean of separately prepared geometries and one geometry prepared at the mean rest mass is exactly −Var(m)/(2R). In the high-scale preparation the difference was −0.008652450. Reducing the launch radius to 3.95 gave −0.012047716. The numerical unsquared junction matched the variance identity within 6.9×10⁻¹⁶. Z3 also found no counterexample to its polynomial form for positive radius and two nonnegative probability weights summing to one. [Exact identity check](binding-variance.smt2) · [Z3 result](proof-log.txt)

**What the transfer tests.** The candidate predicted 32/32 returned readings within 2×10⁻⁸, with largest absolute discrepancy 1.43×10⁻¹⁴. The mean-mass rival failed six of eight returned preparations on each instrument. The largest changes on numerical refinement were below 7.3×10⁻¹¹. Ten configurations were issued. Eight returned, one missed the upstream link deadline and one exhausted its record before a tag was available. Each available branch weight enters each expectation, including the zero-weight right branch in the quiet control. The low-, high- and compact-scale readings reuse calibrated ingredients, and the compact case uses the same source record as the high-scale case. These are deterministic model comparisons. [Signed residuals](scores.csv) · [Branch and energy ledger](branch-ledger.csv)

**Scope.** The actuator calibration, fixed initial velocity, material preparation, the Einstein junction law, G=c=1, quantum phase law, external gate and spatial mark standard are supplied. No flux crosses the shell after preparation. The isolated-shell evolution does not include a gravitating donor or work reservoir during deposition. Extending the test to a single conserved source–actuator–shell spacetime requires measuring the donor’s energy and momentum and propagating the field during transfer. This calculation neither quantizes gravity nor derives the clock or length unit.

![Branch averaging versus a shell prepared at the mean rest mass](figure.svg)

## Replay and pre-score record

Run `./replay.sh` for the independent evaluator and post-score identity check. Run `python3 predict.py` to reproduce the registered numerical forecasts. The scoped pre-score commit is `17b33f2478bbb665f5e19aba334a8f8f27d66490`. The initial run produced both signed tables and then stopped while serializing a NumPy integer into JSON. Converting only the summary counts to native integers restored reporting. The two original table hashes match the regenerated files byte for byte. [Frozen protocol](protocol.md) · [Frozen forecasts](forecasts.csv) · [Pre-fix table fingerprints](preserialization-tables.sha256) · [Environment](environment.txt)

[Fresh-copy verification](verification.md) · [Scoped Git history](history.bundle) · [Electric-link experiment G507](../../experiments/G507/result.md) · [Shell experiment G525](../../experiments/G525/result.md) · [B177 report](../../docs/B177.md)
