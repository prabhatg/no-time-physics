# Reproduction and review

Run **bash verify.sh** in the extracted study. The [environment](environment.txt) is pinned. The script verifies all hashes, regenerates results in a temporary working directory using only code and designs, and requires an exact second match. [simulate.sh](simulate.sh) is the entry point for a different platform. Floating-point text and rendered figure bytes can depend on libraries. Compare amplitudes to 1e−6 and aggregate scores to 1e−4 when exact hashes differ.

## Order and scope

- [Initial comparison](protocol.md) frozen at [ccf8fb4](https://github.com/prabhatg/no-time-physics/commit/ccf8fb4d34c582ebc5518952634a02220d377a95). The first crossing misses its threshold in every original case.
- [Packet and recurrence redesign](repair.md) recorded with original scores at [35f308f](https://github.com/prabhatg/no-time-physics/commit/35f308f6aca939ee2d0bebc6934755248f3e19ad).
- [Controller energy as a source](binding.md) recorded after the first local improvement at [ceabe41](https://github.com/prabhatg/no-time-physics/commit/ceabe41aec8cff99b352a97f80485caa034a8c7b). Follow-ups are targeted designs after inspecting failures. Local commits preceded the calculations. GitHub commit times reflect publication.

## Data map

| Source | Records |
|---|---|
| [ring.py](ring.py), [report.py](report.py) | results.csv, density.csv and ring.log. Initial Cayley dispersion, 14 hardware cases, two deposit rules and two single-level controls. |
| [recurrence.py](recurrence.py) | follow.csv and follow_state.csv. The sin^16 packet, new gap and period, perturbations and reserved irrational ratio. |
| [local.py](local.py) | local.csv, local_state.csv, local_modes.csv and local_sectors.csv. Finite-range transfer over all occupied levels and both directions. |
| [binding.py](binding.py) | binding.csv, binding_state.csv, bound_sectors.csv, binding.log. The kinetic source, its no-flip counterpart and detuning. The log gives remaining rest ballast. |
| [audit.py](audit.py) | dense.csv, refine.csv, ranging.csv, energy.csv, modes.csv.gz and sectors.csv.gz. The compressed CSVs cover initial and redesigned Cayley runs. |
| [checks.py](checks.py) | phase.csv, checks.log. Clock slopes, witnesses, local current check with seed 109, threshold checks. |
| [plot.py](plot.py) | summary.png. Active rows for local22 versus bound, double versus idle, bound/double/late, then the original band cases versus narrow. |

Labels 0,1,2,3 are 00,01,10,11. Passive uses the same reference without the prior energy deposit. Density files store real and imaginary parts in row-major order. X and Y are twice the corresponding reduced clock coherence. Packet phases and missing norms by incident label appear in the sector tables. Mode tables retain the centered k=0 spectral coefficients for the first two kinetic generators. Source code regenerates the rest. All cases use finite enumeration. The mode index in a CSV is the row within its retained band. The physical eigenvalue shift z is in units of ℏ/T.

Packet and spatial scores minimize over labels. Ground is the joint projection on the launch packet and the freely moving ground-clock reference appropriate to each deposited branch. Common uses the same unshifted ground-clock state for all labels. Avg and common_avg instead use the arithmetic mean of four calibrated static masses. Original is relative to no phase evolution. Tag is negativity after x dephasing. Partial and full use the stated threshold rules, with ground for full. They are flags for readings, including controls that never perform flips. They do not certify operations, quantum erasure or causal closure.

Energy and sigma are initial boundary mean and standard deviation, without an arbitrary positive band shift for the additive model. Floor_shift is the magnitude needed for a nonnegative motion band or a conservative upper bound. For the source model the motion offset has been taken from the ballast. Its binding.csv entries approximate mean and standard deviation by omitting the tiny sector mean shift from momentum squared. Use energy.csv for corrected values including the fourth packet moment. The largest change to mean is below 5e−13. Heat, support motion, preparation cost and the detector are outside the Hamiltonian.

## Verification and limitations

Numerical truncation is by spectral projection. Omitted squared norm is one minus the summed squared coefficient magnitudes. Small negative numerical residuals show roundoff. The largest absolute deficit in the main runs is below 1.5e−11, corresponding to an omitted vector norm of about 4e−6 if taken literally. This is a numerical estimate, not interval certification. Larger windows at low, central and high k give maximum changes below 9.1e−10 in measured entries. Both directions are retained for local transport. The measured controller overlap and segment populations include all retained modes. No branch is normalized after a failed return.

The independent validator sizes the ring at 512, assembles the 2,048 by 2,048 Hamiltonian directly in laboratory bit labels and uses dense Hermitian eigendecomposition. It shortens T to .04 to keep propagating bands open. It compares the complete states at three readings for each of four labels and all three Hamiltonians. The largest norm error is 2.20e−7. The large-device checks are refinements, not dense simulations. An initial transfer matrix had the wrong diagonal sign and failed its seam check before scoring. The dense evaluator first missed a factor of the square root of L in converting integration weights to vector amplitudes. Its 256-site linear root seed also left the allowed band. The final small-device validator uses 512 sites and a sine-corrected initial guess. No production root estimate uses that small-device correction.

The history test imposes the same unitary on each of eight links. A readout conditioned on a specified link agrees with ordinary propagation by construction. A uniform average of launch-segment presence over the nine bins differs from the last-bin value, about .444 versus nearly 1. The average is not a first-passage detector. This test does not derive duration from events. The stationary spatial transfer method still uses boundary energy and phases to predict time-resolved observations.

[Lean](Motion.lean) checks 16 statements. The first four prove square expansion and static finite differences in scaled integers. EchoPhase checks dwell algebra, doubleReturn and integerGap cover integer windings, rationalEscape and mismatch check residues, squareEigen treats an eigenvector under a commuting scaling operation. History, constant and flux prove recursion, conservation and telescoping. RangeTwo is a lifted local index bound. Clearance and squaredLedger are energy identities. No placeholder axioms. [Axiom log](lean.log).

[Z3](checks.smt2) uses exact nonlinear real constraints with ten seconds per query. [Output](solver.log) has eight exclusions, four witnesses and no unknowns. The witnesses include a reversal outside the allowed square-root branch, a changed slope, a fractional mixed phase and unequal dwell contrasts. The scalar examples are replayed in checks.py. The formal tools do not certify the transfer code, operator quantization, trace calculations or convergence. These checks were performed within this study, without external replication.
