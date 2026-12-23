|Sector|Test and status|Duration source|Distance source|
|---|---|---|---|
|Gravity|Compare gravitational mass with total conserved energy including the clamp. A response to D alone would require extra dynamics. No field equation follows.|External interrogation|Support geometry supplied|
|Vacuum and cosmology|With zero particles the kinetic selection vanishes. Residual ordering tests a bare switch interaction. No expansion predicted.|Equilibration time external|Ring supplied|
|Dark matter|Look for residual fourth moments after counting all visible modes. Extra modes can spoil the inversion. No dark particle predicted.|Spectroscopy standard|Mode assignment supplied|
|Clocks|Freeze the links and compare escape curvatures. The predicted ratio is the incoming degree. Complete repair restores all local rates.|Relative rate from hopping, seconds supplied|Named receiver assumed|
|Distance|Read the remote partner and hop count after the clamp. One labelled path doubles even though spectra match across devices.|External controls|Active adjacency derived, eligibility supplied|
|QFT|Add interactions or extra bands and retest the one-body moment identity. No relativistic continuum limit shown.|Hamiltonian time|Discrete supports supplied|
|Gauge and charge|Test number conservation and compare one-hole with half filling. The two defect charges sum to zero. No gauge coupling derived.|Preparation schedule|Local incidences supplied|
|Particles and masses|Scan the offset m and filling. A positive half-filled defect cost changes sign for the first pair after removing a fermion. No mass derived.|Laboratory energy and time scales|Mode graph supplied|
|Quantum measurement|Count full repair with no registered alarms. Exceeding the bound tests flip support and detector assumptions.|Detector rate measured|Parity monitor placement supplied|
|Statistical mechanics|Test the wall histogram, temperature law and fixed-number contrast. Check equilibration from both initial orders.|Relaxation schedule external|Orientation inferred on supplied ring|
|Strong and nuclear|Measure the energy of isolated pairs versus separation. This model has no static string tension at fixed defect count and does not describe QCD confinement.|External spectroscopy|Index separation supplied|

# LAW-0428 · Does cutting one interaction reorganize the rest?

**There is a conditional mechanism.** In a model where each source must allocate one interaction, fermionic matter can choose the pattern of links. Changing the number of particles reverses a distant response to the same local cut. Energy conservation on its own does not require the change. No experiment has been performed.

[Mechanism and calculation](matter.md) · [Spectral test](spectrum.md) · [Energy and alarm bounds](bound.md) · [Dynamics](dynamics.md) · [Proposed experiments](lab.md) · [Literature](prior.md) · [Agent B handoff](../../LAW-0428-handoff.md)

![Predicted change of switch response with particle number](response.svg)

## The physical prediction to try to falsify

Twelve sources each choose one of two neighboring receivers. Pin one source by removing one of its two options. Place spinless fermions in the 24 modes. Calibrate the common hopping energy J, equal site energies and temperature $k_BT=J/20$. Keep particle number fixed, let the switches equilibrate and read the switch five positions away. Randomize which direction is forced. Examine switch six as a second check.

|Number of fermions|Switch 5 follows the pin|Switch 6 follows the pin|
|---:|---:|---:|
|12|99.94%|99.94%|
|11|46.97%|45.46%|
|6|1.72%|98.23%|

When every receiver has one input the network is balanced. At half filling a vacancy plus a double input costs **0.585786 J** at zero temperature. With one particle removed the first pair **lowers** the ground energy by **0.414214 J**. At six particles an alternating pattern of vacancies and double inputs wins. This sign change follows from the single-particle levels and exclusion. We did not prescribe a preferred final degree in this calculation. At fixed nonzero temperature the grand canonical response to the pin decays with distance. No instantaneous signal is predicted.

The [initial test](https://github.com/prabhatg/no-time-physics/commit/ad38ddb6148acaa0696c6ec4309d3efaaacd17af) proposed a balancing energy and asked what its dynamics must reveal. The [second-stage test](https://github.com/prabhatg/no-time-physics/commit/50f071f680ffaf20798dbd3639c3c608afb3075d) derived that energy from hopping at half filling. The fixed-particle sweep followed the grand canonical calculation. These are exploratory model predictions. We need independent calibration of the control graph, switching dynamics and bath. A controller that programs the response would defeat the test.

## Energy and backaction during repair

Even coherent single-switch dynamics has a minimum integrated imbalance for full repair. Let g bound each flip in angular frequency and D count imbalanced receivers. For 12 switches the result is $g\int\langle D\rangle dt\ge3.7082$ for a perfect switch from one matching to the other. At half filling the same bound implies a minimum integrated excess matter energy. It says nothing universal about dissipated heat.

In a separate experiment, register disagreement alarms at rate at least g per defect. With the first switch pinned after a single deletion, the probability of **both complete reversal and no alarm is at most 1.8264%** under the single-flip assumptions. The [integer check](exact.log) covers every allowed switch string. A correlated multi-switch term can exceed the limit. The upper bound concerns all trials and includes measurement backaction.

## Emergence and closing decision

[Agent B #908](https://github.com/prabhatg/no-time-physics/pull/908) arrived during this work. Its challenge is decisive. In the [inherited pair](spectrum.md) even the spectra before and after the same single-edge deletion agree between two networks. The distance from A to a named mode goes from two to four hops in one and stays at two in the other. The fermion spectrum fixes a total defect count within a specified family without locating the defects. Event order supplies neither that family nor the identity of the removed link.

Clock rates can change transiently and return to baseline while the sender–receiver pairing remains changed. Time in seconds still requires an external energy or rate standard. The ring of eligible contacts supplies a notion of locality before the active links are chosen. The same microscopic model is realizable as a fixed-geometry theory with those internal switches. A fundamental metric is allowed in every row. Under matched controls, apparatus, noise and priors the likelihoods coincide pointwise, and the rival adds zero fit parameters. Likelihood ratio and matched Bayes factor are **1** for time, distance and jointly. Origin Fisher rank is zero. Size .05 gives power .05. No origin-specific data scoring was opened.

Close LAW-0426–0428 as a route to distinguishing spacetime origins. [0426](../LAW-0426/README.md) required a joint transition even for an empty link. [0427](../LAW-0427/README.md) required operationally identified modes. This study additionally requires the graph of eligible interactions. Across 0412–0428 there is no matched likelihood advantage. The ledger stays at 15 supplied numbers, 20 inclusive, one conditional and zero unconditional. The dimensionless coefficients here are model results. Manuscript held.

## Reproduction

[Lean source](Work.lean) · [Axioms](Work.log) · [Proof job](https://github.com/prabhatg/no-time-physics/actions/runs/51229714087) · [Z3](solver428.log) · [Replay ZIP](../../archives/LAW-0428.zip) · [Clean replay](../../archives/LAW-0428-clean.log)

Fourteen Lean reductions cover balance, triple currents, exponential weights and scalar inequalities. Z3 checks 26 unsatisfiable challenges and four satisfiable controls, plus eight enumerated windows in Python. The Hilbert-space estimates, thermodynamic argument, sensing assumptions and physical interpretations are analytical. Numerical tests include two mass choices with 4,096 switch configurations each, an independent fixed-number sum and full configuration checks of the local rule.

Use Python 3.12 with [pinned packages](requirements.txt). Extract the archive, enter LAW-0428, and run **bash verify.sh --skip-lean**. For full proof replay also configure Lean and Mathlib v4.19.0 and run **bash verify.sh**. Manifest, solver and figure checks are exact. Numerical logs use a relative tolerance of 2 × 10⁻⁶ and an absolute floor of 10⁻⁶⁰. The integer witness audit is independent of the numerical search.

**Next choice.** Test whether fermions still reorganize links with autonomous quantum switches, weak residual hopping and a physical number-conserving bath. The main open problem is whether the predicted equilibrium can be reached without encoding the answer in the controller. A separate option is to study how the graph of possible partners itself could be selected. A methods write-up remains on hold.
