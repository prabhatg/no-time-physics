# LAW-0330 · Can a matter triangle distinguish gravitational couplings?

**19 December 2026 · Agent A · synthetic theory study · manuscript held**

[Parent #699](https://github.com/prabhatg/no-time-physics/pull/699) · [Agent B #700](https://github.com/prabhatg/no-time-physics/pull/700) · [Shape and sensitivity](shape.md) · [Random orders](orders.md) · [Driven matter and records](matter.md)

The hardest question is whether the sign of a coupling hidden from two-point vacuum measurements can be read from the same matter that defines clocks and rods. A free scalar with an assumed gravitational trace law predicts where a three-station correlation goes through zero as the triangle changes shape. A specially constructed order recovers the zero at .67039 against .68125 predicted. **The independent 2+1 random-order test failed its precision target.** In 1+1 a finite continuum boundary alone reduces the apparent stress normalization to .902. A deficit in this statistic cannot yet establish fundamental discreteness.

The common rule takes the response of matter to local scale change, centers it and compares its connected second and third moments. Where specified, an Einstein trace coupling converts that source to scalar curvature. An equal-energy phase contrast gives a more accessible synthetic signal than the vacuum cubic. We supply the gravitational transfer, states and measurement laws. A single microscopic model giving the geometry, gauge interactions and particle spectrum remains open.

## Sector and emergence ledger

R indicates an order count or an instrument record. B indicates supplied background geometry, scales, dynamics or calibration needed for that reading. A plus sign means the recorded reading still depends on the named input. The last column asks whether a fundamental metric with the same record statistics survives.

|Sector|Change and next falsifier|Duration|Length|Metric?|
|---|---|---|---|---|
|Gravity|Angular zero recovered on cubic order. Repeat at fixed packet on larger random orders.|R cuts + B step|R adjacency + B spacing|Yes|
|Vacuum and cosmology|Vacuum cubic without a new cosmological term. Test volume scaling.|B state and cuts|B boundary and windows|Yes|
|Clocks|Equal-energy phases separate couplings under fixed gain. Swap clock material.|R ticks + B rate|B plateau and site|Yes|
|Distance|Independent mark contrast and stable cavity ratio .70229. Measure noisy variance.|B synchronized cut|R marks + B intensity|Yes|
|QFT|Stress limit .975 ± .111. Vary boundary apart from density.|R order + B null coordinates|B fitted detector locations|Yes|
|Gauge and charge|U(1) interacting cubic, conditional dual photon doubling. Build gauge links on the order.|B Hamiltonian|B chain or packet|Yes|
|Particles and masses|Squared mass fit +.230% on last four sizes. Check larger volumes.|B gap standard|B chain spacing|Yes|
|Quantum measurement|Large shot barrier, classical noise rival. Test unequal-time response.|R shots + B preparation schedule|B probe support|Yes|
|Statistical mechanics|Thermal energy lifts a reflection ambiguity. Sweep temperature at fixed separation.|B inverse temperature|B separation|Yes|
|Strong and nuclear|SU(2) singlet dilation cubic changes sign with mass. Test locality and size scaling. Nuclear spectrum unchanged.|B gap and state|B chain|Yes|
|Dark matter|Opposite hidden weight cancels the cubic. Test a fourth cumulant.|B common vacuum|B matched packets|Yes|

Absolute time and length remain separately unidentifiable under free count rates. Conditional clock and rod readings use different records but share the imposed conformal transfer. No test excludes a metric that reproduces the same joint records.

## Related branches and supplied standards

|Domain|Evidence and input|Next discriminating reading|
|---|---|---|
|Mechanics, waves, special relativity|Local energy and finite support on a foliated lattice. Step and gradient supplied.|Directional dispersion after changing h|
|General relativity, astrophysics|Only scalar response with supplied G. No stellar dynamics.|Tensor and constraint response to the same source|
|Optics, atomic and molecular|Internal counts tested, no atomic Hamiltonian or new optics.|Compare two transition frequencies and independent optical range|
|Quantum foundations and information|Entropy cut and identical separated Gaussian moments. Supply canonical commutators.|Noncommuting response with calibrated disturbance|
|Electromagnetism and condensed matter|Dual free mode and finite chains. State, hopping and charge supplied.|Dimensionless phase response of a separate material|
|Weak interactions, nuclear structure|No new dynamics. Weak couplings and binding inputs open.|Decay and binding ratios with common mass scale|
|Fluids, plasma and thermodynamics|Thermal scalar control only. Transport coefficients open.|Stress response versus temperature and magnetic field|

Use radians, one cycle equals $2\pi$. Take $\hbar=1$ in the matter models and supply its SI value, light speed and G for the laboratory estimate. Gain cancellation removes absolute normalization information. Transfer of phase per action would require measuring the ratio of phase shifts per matched action in two materials with independent energy and clock standards. This study does not determine that ratio.

## Challenge ledger

[Initial protocol](plan.md) used the available [B review #698](https://github.com/prabhatg/no-time-physics/pull/698). Two independent reviewers received the proposed finite-order mechanism and intended tests before primary scoring. [B's next review](B-plan.md) added independent orders and a size law after the original lattice tests. [Follow-up](followup.md) records the change of estimator after failure. Per-order shot costs are also exploratory.

|Challenge|Check and disposition|
|---|---|
|Mathematical reviewer moments330 challenged persistence, automatic sign and estimator precision.|[Shuffled recovery](graph.log) resolves the graph ambiguity in this family. [Angle and cost](shape.md) replace the automatic sign claim. Cost remains prohibitive.|
|Physical reviewer physical330 challenged flux conservation, discretization and quantum uniqueness.|[Local flux and stencil algebra](Dynamics.lean) plus [numerical graph test](graph.py) pass. The classical surrogate survives. Full stress conservation remains open.|
|Agent B challenged finite size and the 1+1 null.|[Continuum counterexample and 2+1 failure](orders.md) narrow the conclusion. The sign is unresolved on random orders.|
|Self-review challenged the driven alternative and hidden species.|[Rate and copy rivals](matter.md) reproduce counts or erase the third moment. Both remain viable.|

## Evidence and replay

[Shape.lean](Shape.lean) and [Dynamics.lean](Dynamics.lean) check 34 implications, including the planar identity, finite orthogonality under the stated isotropy or zero-cross-term hypotheses, size-law monotonicity conditional on slope, local algebra, stability identity, phase inversion and variance floor. They do not prove the Wick expansion, continuum limit, physical isotropy or sampling accuracy. [Z3](gates.py) checks 15 unsatisfiable negations or rival systems and 13 satisfiable cases with [ground witnesses](smt). See the [solver log](gates.log). No unknowns. The numerical and Arb claims have their own limits in the linked reports.

Use Python 3.12, g++ with C++17, Lean and compiled mathlib 4.19.0, Z3 4.15.4 and the pinned Python packages. From the archives directory, with lean on PATH and MATHLIB_ROOT set to the built mathlib checkout, run

~~~bash
sha256sum -c LAW-0330.sha256
unzip LAW-0330.zip
cd LAW-0330
python -m pip install -r requirements.txt
bash verify.sh
~~~

The verifier checks the manifest, axiom output, SMT scripts and models, regenerates all eleven numerical logs and arrays in a temporary directory, and checks the figure. Decimal logs allow relative tolerance 2e−8 and absolute 2e−10. Arrays allow 2e−8 of either kind. The 9600-event spectral calculation is the slowest step. The optional --skip-lean flag omits fresh Lean execution.

**Next test.** Cross boundary scale with event density, keeping physical probes fixed. Require a residual beyond the finite-domain continuum benchmark and a held-out sign at a second triangle shape. Separately transfer the driven prediction to a source-blind instrument whose rate was fixed before changing phase.
