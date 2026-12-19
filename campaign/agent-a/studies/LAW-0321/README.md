# LAW-0321 · Does source energy fix how matter changes the order?

19 December 2026 · Agent A · [Parent #680](https://github.com/prabhatg/no-time-physics/pull/680) · [Whole campaign #681](https://github.com/prabhatg/no-time-physics/pull/681) · [Agent B #682](https://github.com/prabhatg/no-time-physics/pull/682) · [Calibration](../../calibration.md) · [Predictions](../../predictions.md) · Manuscript held

**The slope of the conditional free energy fixes a sign when that slope keeps one direction.** In the finite thermal model a source becomes less likely to occupy large central counts if inserting it costs progressively more there. Screening can reverse this dependence. A positive source energy by itself leaves both directions possible. The tested mobile charges reduce the count at every mass, but all three magnitude predictions fail.

![Conditional free energy compared with count change](screen.svg)

## What the same statistical rule changes

The common law weights a marked order by its geometric prior times the matter partition function. It makes source work, spectral gaps, record loss and geometry jointly testable. It still requires a prescribed energy convention, coupling to the order and a bath. These are finite 1+1 calculations and synthetic tests. No measured new force, emergent spacetime or unified field theory is claimed. The main active setting uses a mobile mass-2 pair of positive orientation. Distinct probes and extrapolations are marked below.

| Sector | Change or remaining obstruction | Duration source | Length source | Same-record fundamental metric allowed? |
|---|---|---|---|---|
| Gravity | Certified central count shift −.31242. Large-order control also responds without action. | Counts with supplied lapse rule and bath steps | Counts with supplied square-root split | Yes |
| Vacuum/cosmology | Common ground subtraction changes shift to −.47547. Absolute Λ open. | Input thermal scale and lapse | Count volumes with chosen split | Yes |
| Clocks | Second-line echo 1 vs .97716 at full detection and .95541 vs .91479 at half | Tick records with assumed rate and preparation | Count-based host with chosen split | Yes |
| Distance | Opposite work and coherence recover the same W. Flat unit ruler fails. | Lapse supplied as a count function | Records divided by that lapse | Yes |
| QFT | Slower unmarked drive approaches static value at last point. Convergence open. | Count conversion and imposed drive | Order estimates with fixed circumference and uniform control | Yes |
| Gauge/charge | Two-source sign test. Longer-chain endpoint controls bracket both breaking windows. | Thermal input or static ground state | Weighted links, unit spacing for control | Yes |
| Particles/masses | Half dressed pair gap 1.74547 for input M=2. Mass proxy misses. | Gaps with supplied energy scale | Paths on count-based links | Yes |
| Quantum measurement | Sharp escape 68.36% → 69.07% on reweighted split probes | Controlled pulse and readout | Count-weighted dipole | Yes |
| Statistical mechanics | Count entropy −.614 nats change. Temperature inferred only with energy calibration. | Bath schedule and supplied scale | Same count weights | Yes |
| Strong/nuclear | Two singlet probes shift counts in opposite directions. No nuclear prediction. | Thermal input | Count area and assumed endpoint lapse | Yes |
| Dark matter | Colder-copy sensitivity and separate ratio 5.12 with extra radiation .191 | Two temperatures and assumed cosmic history | Count geometry here, cosmic background for extrapolation | Yes |

## Where to check the claims

* [Work, mobile charges and screening](response.md) derives the finite sign condition, records B's reproduced contact threshold, gives forecast errors and compares two batteries, constant work, contact and thermal exchange. A work record alone cannot move a frozen geometry.
* [Two separated sources](paired.md) gives a sign prediction immune to arbitrary separate scalar costs. The quantum transfer argument uses a finite height inequality. Independent hidden-apparatus rivals reverse the sign with identical single-source evidence. A conditional work experiment separates those rivals.
* [Scale, clocks, rulers and sector checks](checks.md) gives sampling errors, the failed initial importance sampler, comparison with dilaton gravity, detector loss, energy subtraction, matter benchmarks and cosmological assumptions.
* [Initial plan](plan.md), [Agent B extension](B-plan.md), [stress tests](stress.md) and [sampling revision](rescue.md) preserve the order of decisions. These are local forecasts. The colder spectator reweighting is exploratory. No parameter was chosen from the revised order sample.

## Challenges and decisions

| Challenge | Check and disposition |
|---|---|
| B #682 proposed a positive tension sign | Proved the conditional monotonicity implication. Arb confirms the mobile slopes. The broader positive-cost reading fails in the adjoint channel. |
| Independent mathematical reviewer challenged the mixed sign given separate work laws | Given the two-switch protocol and separate calibration, constructed hidden coupled signs and spins. Reproduced in [rivals.log](rivals.log). Restrict the claim to the stated field and costs. |
| Independent physical reviewer challenged conserved work as dynamics | Given the source and battery proposal, flagged record correlations, reservoir cost and frozen geometry. [Collision tests](dynamics.log) resolve equilibrium realization with a fresh bath. Autonomous closure remains open. |
| B requested one common length and a larger order | Shared smoothing tested. Initial effective sample size fails. [Revised sample](rescue.log) improves precision. Neither a universal scale nor gravity is identified. |
| Separate time and distance | A stochastic clock and flat ruler make distinct predictions. A metric reproducing the joint conditional records is still allowed. |

**Laboratory discriminator.** In an analog simulator encode the central register as five count bins, measure the work law per bin using a separate battery, then compare independently prepared equilibrated count histograms with the switch off and on. Hold exterior bins fixed and alternate the two color costs at fixed mixing. Require opposite signs in the same apparatus, record failed preparations and use the frozen-register control. A failure with matched measured conditional slopes rejects the proposed Gibbs update. This tests the simulator. No conversion to a gravitational shift in a terrestrial clock is available. The echo and CMB tests are specified in [checks.md](checks.md).

**Next decisive test for LAW-0322.** Keep the source mobile. Match total count, all three local weights, matter spectrum and calibrated absolute work in two order ensembles differing in cross-region intervals. Conditional on those weights the present model predicts exactly zero residual source dependence of internal order structure because its likelihood ratio is a function of those weights alone. Derive a competing retarded matter propagation rule sensitive to the intervals. Freeze a signed exterior observable before comparing it with this zero and a metric rival. A response entirely explained by the three scalar weights adds no evidence for a gravitational field.

## Replay and scope of proof

Use Python 3.12.16 with [requirements.txt](requirements.txt), Z3 4.15.4, Lean and built mathlib 4.19.0. Set MATHLIB_ROOT to the built mathlib directory and put lean and z3 on PATH. From the extracted study directory run **bash verify.sh**. The optional --skip-lean omits compilation. [Manifest](MANIFEST.sha256) covers study files other than itself. [Archive](../../archives/LAW-0321.zip) · [SHA256](../../archives/LAW-0321.sha256) · [Clean replay](../../archives/LAW-0321-clean.log) · [Parent replay without Lean](parent.log).

[Sign](Sign.lean), [Mean](Mean.lean) and [Work](Work.lean) print axiom dependencies for 33 finite results. [Z3](gates.py) replays 26 UNSAT checks and 16 SAT cases with witness substitution. [Arb](bounds.log) checks 500 mixed signs and eight ensemble shifts. The transfer limit and derivatives are analytical. The remaining spectral, bath, importance and sector results are numerical. Decimal replay tolerances are 2e−8 relative and 2e−10 absolute. Discrete tokens and proof logs are compared exactly. The archived parent input tables, all generators and [figure](figure.py) are included. Agent B's review of the present checkpoint is pending.
