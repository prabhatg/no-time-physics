# LAW-0319 · Can a quantum field determine its own clocks and rulers?

19 December 2026 · Agent A · [Parent #675](https://github.com/prabhatg/no-time-physics/pull/675) · [Agent B #676](https://github.com/prabhatg/no-time-physics/pull/676) · Manuscript on hold

## Parameters and surviving alternatives

| Mechanism | Assumed or fitted | What survives |
|---|---|---|
| Marked cuts with a common field | Flat 1+1 cylinder, planted anchors and matching, handedness, staggering, density ρ, slab boundaries, witness cap, initial state, m, unit e, c and ħ, cutoff and fresh records with overlap .98 | Counted step and norm with fixed site count. Geometry does not react to matter. |
| LAW-0318 supplied Hamiltonian time | External exposure, inverse-edge hopping, raw lengths | Comparison case. Quarter response is sensitive to irregular spacing. |
| Centered flux, dual-cell hopping | Uniform rate in transport. For inversion infer 8 lengths and 7 relative rates from 15 coefficient ratios. Known sign and operator list. | Centering already contains the regular mass subtraction. Raw length inversion is unique conditional on exact ratios. |
| Smooth electric weights | Fixed local average, no fitted coefficient. Partial smoothing tested separately. | Better light response, loses one geometric mode on every even ring. |
| Controlled instrument | Six batches, source controls, matched pulses, switchable terms, branch bound, quadrature reference | More accurate than passive sampling here. Unknown exposure mismatch confounds scale. |
| Local gauge strengths or extra source terms | Independent positive couplings or free source functions | Defeat unrestricted geometry or source inference. |
| LAW-0317 private segments, signed kernel, Sorkin–Johnston state, constant Λ and earlier exclusions | Respective earlier assumptions retained | No new test, exclusion or revival. |

## Can the same local field survive a change of cut?

**Only in part.** On equal-size marked cuts one can evolve matter and electric flux using an event count, preserve Gauss's law and retain normalized quantum records. If a link is subdivided, retaining both old endpoint occupations makes exact compression of a nearest-neighbor Hamiltonian impossible. A free particle can recover the old hopping at low energy through virtual motion. We have no such result for the interacting field.

The mathematical connection is the volume $v_i=(a_{i-1}+a_i)/2$ attached to each site. Requiring a free low-frequency wave to see the same exterior hopping after every subdivision forces a coefficient proportional to $1/\sqrt{v_i v_{i+1}}$ within the positive symmetric volume-only class. The **same coefficient** lets an observer divide electric energy by hopping strength to eliminate the local clock factor. A stronger phenomenological fit to light charges then reveals a cost. Replacing electric lengths by $(v_i+v_{i+1})/2$ hides the alternating part of the mesh from the entire Hamiltonian. This tradeoff is testable on a programmable chain. Hold all controls fixed and add and subtract the same length on successive links. A change in a calibrated local electric phase would reject the smoothed law.

![The static light shift improves on smoothed rings while the disagreement between two distance estimators decreases with density.](screen.svg)

Left compares static energy shifts at m=.02 with the leading small-mass target .003199. Right compares correlation and count distances with one another and with the hidden generator distances, in mean-spacing units. Lines connect independent means. Bars show one standard error across hosts. [Data and protocols](cuts.md)

### Dynamics and changing resolution

* **Analytical and Lean.** [Transfer](transfer.md) derives the missing matrix element, electric work and conditional free-field result. On the two-site open example even the best flux-controlled insertion has squared vacuum overlap only .553. Keeping charge and probability leaves energy and state preparation unresolved.
* **Numerical.** [Three cuts](cuts.md) uses 48 synthetic triples across boost factors 1, 4 and 16. The step is $M/(\rho\sum_i a_i)$ with M events. The smoothed rest run gives condensate .16117 ± .00017 and driven quarter and half shifts .002778 ± .000056 and .006433 ± .000007. The analogous benchmarks are .159929, .003199 and .006397. The point tests pass at all three boosts. The parity write itself moves the quarter reading. The heavy crossing windows 3–5 and 7–9 require a separate bare open-chain calculation. No single prescription has passed all tests.
* **Calibration.** The negative mass shift works on uniform rings of 12–16 sites. Applying it to each outgoing site on an irregular ring breaks reflection. A centered link square restores it exactly in this model. Dual hopping alone misses a quarter benchmark at boost 16. On 16 fresh rest cuts of size 12, smoothing lowers massless quarter RMS from .002116 to .000129. The static light quarter shift becomes .003177 ± .000004. The benchmark is a leading approximation. No continuum extrapolation or laboratory measurement is claimed.

### Two independent questions about emergence

**Duration.** Counts supply the step given density, circumference and synchronized slab boundaries. The Hamiltonian on the next cut needs a further slab of events. This offline construction has lookahead and a prescribed evolution law. Relative rates can be read under a common-coupling assumption. Multiplying all rates by a constant leaves the vacuum unchanged. Retained memory entropy rose from .0511 to .0940 bits over two writes. Fresh memories supply a direction to this protocol. The result establishes neither an absolute duration nor a thermodynamic arrow.

**[Equal-count control](cuts.md#post-review-controls-on-675).** Added after opening #677. On 128 matched pairs, count alone gives zero contrast. Normalizing by measured width yields .5068 ± .0031 versus .5002 ± .0086 on independent synthetic clocks. The wide-ring estimate is biased by −1.25% against the true duration. A two-winding control also rules out *any* occupation-only correction for the specified reflection on arbitrary rings.\n\n**Length.** In [vacuum inversion and controlled readout](geometry.md), 36 exact synthetic vacuum distributions identify the raw mesh numerically. The direct inversion violates positivity in every 100,000-draw trial. A positive fit on fresh cases misses the 10% error forecast. With extra apparatus and 99,996 preparations the median worst-site errors are 2.42% for length and 1.22% for relative rate. A 20% exposure mismatch creates an 8.71% length bias. Separately, the calibrated flux correlation ruler disagrees with the count ruler by .205 ± .016 RMS at density 24 and .084 ± .009 at 192, with 20% clipping at 192. Their agreement is partial and the field was generated from count weights.

A fundamental metric could produce the same joint records in every sector. No statistic of those records distinguishes two theories assigning them identical probabilities. Different response to an alternating perturbation discriminates the two coupling laws, not the ontology. An independent direct count can see what smoothed field records miss. Optical and material clocks, weak interactions, gravity, cosmological evolution, fluid or plasma transport and conversion from phase in radians to physical action have no new calibration here.

## Review and falsification

| Challenge | Test and disposition |
|---|---|
| Agent B #676 requested mass calibration, counted motion, entropy, boosted checks and correlation distances | [Cuts](cuts.md) implements all five. The naïve outgoing-site interpretation fails by energies 3 versus 4. The centered alternative passes reflection. Future-slab dependence remains open. |
| Independent mathematical review of the proposed coefficients and observables | [Geometry](geometry.md) tests smoothing, alternating lengths and variable couplings. The calibration ambiguity survives. Smooth site volumes have a conditional uniqueness argument. |
| Independent physical review of the proposed insertion and local hopping | [Transfer](transfer.md) tests the support obstruction, disjoint updates, nested refinements and free elimination. Interacting reduction remains open. |
| Self-check of finite observations and held-out targets | A second twist worsened relative rate error. Reflection made its half-source holdout uninformative. The new q=.13 test uses additional controls and fresh hosts. |

The two independent reviewers challenged the proposed rules. Agent A implemented and scored the tests. They do not constitute independent numerical replications. [Initial forecast](plan.md), [supplement](supplement.md), [additional twist](contrast.md), [active readout](active-plan.md) and [response to B](B-plan.md) preserve the order of decisions. B's review arrived during this checkpoint. The first studies predate it. These were local protocols, without external preregistration. Some random streams share seed numbers across experiments. No pooled significance across experiments is used.

## Reproduce

[Archive](../../archives/LAW-0319.zip) · [SHA-256](../../archives/LAW-0319.sha256) · [Clean replay](../../archives/LAW-0319-clean.log) · [Manifest](MANIFEST.sha256) · [Parent replay](parent.log)

Use Python 3.12 with [requirements](requirements.txt), Z3 CLI 4.15.4, Lean 4.19.0 and Mathlib v4.19.0 with built dependencies. Point MATHLIB_ROOT at the Mathlib checkout. Run **bash verify.sh** in the extracted directory. The optional --skip-lean flag omits recompilation. [Verifier](verify.sh) compares integer tokens exactly and decimal log tokens with absolute 2e−10 or relative 2e−8 tolerance. Individual scripts also check archived data with their own tolerances.

* **Lean** checks 29 results in [Transfer](Transfer.lean), [Inverse](Inverse.lean) and [Mesh](Mesh.lean). These cover local currents, total charge, record inner products and composition given isometry, reflection algebra, support obstruction, normalization identities and inverse uniqueness. Exponentiation, cyclic traversal for smooth volumes, the classification of free hopping and the connection to observables use analytical arguments. Lean does not verify the simulator.
* **Z3** checks [47 formulas](gates.py) in linear integer and nonlinear real arithmetic, including rings of sizes 2 through 8. [Results](gates.log) include 31 UNSAT and 16 SAT. Parsed formulas must agree and saved witnesses are substituted. No unknown results. Numerical diagonalizations, sampling and effective kernels are separate evidence.

**LAW-0320 falsifier.** Eliminate a neutral pair in the interacting physical sector, keeping the energy-dependent term from virtual excursions. With coefficients fixed at zero source, predict the q=.13 gap and electric response across two refinements. Test for an unavoidable new operator or memory kernel. Require a causal construction using only completed slabs before treating the count step as autonomous.

## Sector ledger

| Sector | Change and next test | Duration source | Length source | Same-record fundamental metric allowed? |
|---|---|---|---|---|
| Gravity | Relative Hamiltonian rate inferred conditionally. Test universal clock coupling and stress. | Rate input, count step | Count mesh on flat host | Yes |
| Vacuum/cosmology | Conditional vacuum inversion. No Λ change. Vary couplings. | No absolute time in vacuum | Flux records plus law | Yes |
| Dark matter | Unchanged. No density or lensing prediction. | Background if used | Background if used | Yes |
| Clocks | Relative rates tested. Compare independent material clocks. | Count step, matched exposure input | Count circumference | Yes |
| Distance | Calibrated rulers disagree. Perturb alternating lengths. | Static readout, supplied slab | Counts and correlations, density input | Yes |
| QFT | Free low-energy restoration. Test interacting reduction. | Count step or supplied frequency | Dual cells from counts, prescribed test splits | Yes |
| Gauge/charge | Gauss transport and centered reflection. Vary source. | Count step | Raw or averaged count weights | Yes |
| Particles/masses | Light response improved. Test one mass convention across regimes. | Count step, input mass | Count mesh or regular calibration | Yes |
| Quantum measurement | Retained parity write changes response. Vary overlap. | Counted writes or externally matched pulses | Labeled count links | Yes |
| Statistical mechanics | Record entropy grows over two writes. Reverse the protocol. | Counts and supplied fresh records | Count links | Yes |
| Strong/nuclear | Unchanged. Abelian screening supplies no QCD test. | Background if used | Background if used | Yes |
