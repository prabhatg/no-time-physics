# Independent review, assumptions and reproduction

[Agent B's review #1102](https://github.com/prabhatg/no-time-physics/pull/1102), its calculation and [correction #1103](https://github.com/prabhatg/no-time-physics/pull/1103) were consulted before scoring. Replaying the prior check reproduced the roughly 3.14 extra Vega pairs, about 1,149 times below accidental noise, and the three-seed 17.27% forecast against at most four times the vacuum probability. The [#1099 ledger](https://github.com/prabhatg/no-time-physics/pull/1099) and [0516](../LAW-0516/README.md) close the optical explanation under their stated assumptions. No matched sirens or new optical correction enter.

## Prior work and distinction

|Earlier line|What is changed here|
|---|---|
|0164, 0384, 0404|Replace a varying spectroscopic coupling with a specified stochastic phase channel. Keep distance contrasts and redshift evolution as tests|
|0331, 0358, 0389, 0390|Their stochastic volume-driven Λ or fixed kicks are absent. The mean stress here is deterministic at fixed cold density. [Everpresent Λ](https://arxiv.org/abs/astro-ph/0209274) is a different process|
|0394, 0395|The previous [horizon law](https://arxiv.org/abs/hep-th/0403127) depended on an infrared cutoff and matter priors. The present cell is local. Report matter sensitivity explicitly|
|0447|Domain walls have a different pressure. Reuse only the geometry procedure and BAO files|
|0507–0510|Keep the anomaly-first discipline and static mode check. The neutron explanation stays closed|
|0511–0516|No attenuation, regeneration, brightness bias, chromatic offset, spectral step or active photon gain. Preserve 0516's warning about Gaussian reinterpretation of 0515|

The rule passes the non-repeat test within the campaign. Outside it, interacting [Cardassian fluids](https://arxiv.org/abs/hep-ph/0209322), [their perturbation tests](https://arxiv.org/abs/astro-ph/0410408), quantum phase jumps and field alternatives are precedents. No priority claim. Further references accompany the actual comparisons.

## Accounting and adversarial checks

Six numerical background inputs are prescribed (ωm, ωb, ωγ, ωr, z*, zd), plus one measured dimensionless acoustic scale. Three spatial dimensions, flatness, the two-level state, relative phase zero, unit energy per active slot, unit Poisson variance-to-mean ratio, independent sites and equality of clock and interaction scales are structural assumptions. The rolling rival adds one chosen w. There is one calibrated v, zero late-time shape fits and one eliminated brightness offset per SN sample. The drag scale, h, x₀, crossing, w₀, tangent, frequency-dependent loss and stability sign follow conditionally. Their correlations preclude counting each as independent evidence. The laboratory comparison additionally specifies the measured gap and elapsed time (one dimensionless cycle count) and the small fractional detuning for the stress test. Constants and apparatus are external. No separate fitted phase rate, smoothing fraction or spatial correlation length.

Three independent reviewers, distinct from Agent B, tested the frozen proposal. The primary integration and clock code were written separately. The independent BAO answer was known to the primary implementer by then. The review is an implementation check, not a blinded replication.

|Challenge|Outcome|
|---|---|
|Distance evaluator integrated in a with adaptive quadrature, solved in log v and projected out the ruler|Agrees with the 96-node square-root integration. Free-ruler preference falls below threshold. The positive-root proof is analytical|
|Physics reviewer differentiated energy in a changing volume, tested clumping, quantum realizability and crossing direction|Negative response survives. An initially broader claim about all acceleration fails without baryons. The counterexample is retained in [physics](physics.md)|
|Clock reviewer added frequency calibration, common ticks, the published echo and long-memory control|An alias cannot recover coherent independent clocks. Correlation can change the relative rate at fixed marginals|

Gate 0 is a definition and precedent check. The stability gate is a deterministic sign test. Neither has sampling power. Geometry and prospective clock power are calculated separately. A rival identical in recorded observables has power equal to size. A physical interpretation is rejected even when a background-only data block fits.

## Replay

From the archive directory verify its checksum, extract to a new directory, then run the following with Python 3, NumPy, SciPy and libz3.so.4.

~~~sh
sha256sum -c LAW-0517.sha256
unzip LAW-0517.zip -d fresh
cd fresh/LAW-0517
bash verify.sh --skip-lean
~~~

With Lean and Mathlib v4.19.0 in the environment omit the flag. The [workflow](../../../../.github/workflows/law-0517-check.yml) runs the kernel in a clean Mathlib checkout and replays the extracted archive, comparing archived sources against the branch. The [initial kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/53238680806) checks all 11 declarations. [Exact names and dependencies](Work.log). There are no admissions. The kernel proves the crossing implication given the derivatives and dilution law, along with scalar identities and inequalities. It does not prove GR, the data pipeline, quantum measurement postulates or novel physics.

The [108 Z3 checks](checks.log) include 105 unsatisfiable negations and 3 satisfiable controls. They test algebra, signs, 64 finite-copy bounds, rational clumping examples, discrete controls and parity thresholds. They do not certify transcendental approximations or experimental counts. Six offline logs allow absolute tolerance 10⁻⁹ or relative 10⁻⁶ on numeric tokens. Solver queries and the figure compare exactly. No random sampling or seed. Local baseline Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Z3 4.13.3.0. The [clean log](../../archives/LAW-0517-clean.log) records versions.

The two JSON inputs contain sufficient matrices for this smooth curve family, counts, SHA-256 of the original data and direct Λ controls. The [online step](reduce_sn.py) uses curl against pinned public revisions, checks the hashes and compressed forms and scores all rows without polynomial interpolation. Run with OPENBLAS_NUM_THREADS=1 and python3 -B reduce_sn.py. [Reference output](direct.log) uses columns survey, cut, surviving rows, Λ, record and rolling χ². Raw external matrices are retrieved on demand. No original survey code is executed. The two Dovekie and Unite scores cannot be combined. BAO text inputs are included verbatim, covered by the [manifest](MANIFEST.sha256).

The first full [CI replay](https://github.com/prabhatg/no-time-physics/actions/runs/53239573732) reproduced the proofs, the survey scores and all six logs but differed at the unrounded SVG crossing coordinate. The drawing now rounds that coordinate to .01 pixel and bar inputs to five decimal places. All numerical analyses and comparison tolerances are unchanged.
