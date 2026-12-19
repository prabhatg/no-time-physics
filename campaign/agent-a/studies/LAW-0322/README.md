# LAW-0322 · Can matter distinguish and change order at fixed counts?

19 December 2026 · [Parent #683](https://github.com/prabhatg/no-time-physics/pull/683) · [Agent B #684](https://github.com/prabhatg/no-time-physics/pull/684) · [Calibration](../../calibration.md) · [Prediction ledger](../../predictions.md) · Manuscript held

**Two six-event orders agree on every interval count, yet a massive probe distinguishes them.** A field-dependent statistical weight changes the relative probability. Its cost cannot be reproduced by any function of the interval histogram on all finite orders. A prepared controller also changes future connections at zero routing work. A classical apparatus on a fundamental metric can reproduce these records. No empirical discovery or derivation of gravity is claimed.

## Common tests and separate emergence ledger

W denotes lapse times length. Tests use either the same fixed-count scalar order ensemble or the same parent calibrated mobile source. The two meet in the experiment where measured source phases select a future order read by a scalar probe. The two-sided cost is a separate equilibrium hypothesis.

| Sector | New test and verdict | Duration source | Length source | Same-record metric allowed? |
|---|---|---|---|---|
| Gravity | Exact fixed-histogram response passes. Induction of the local action fails at tested sizes | Order and supplied gate timing | Count volumes, supplied density | Yes |
| Vacuum/cosmology | Intercept per event .282→.361. Absolute term open | Statistical inputs | Prescribed diamond volume | Yes |
| Clocks | Two loss levels distinguish stochastic timing in principle. Physical origin open | Reports plus phase and rate law | Calibrated source or order host | Yes |
| Distance | Hopping breaks the two-specimen degeneracy under calibration. Counts alone fail | Lapse conditional on calibrated energy | Coherence and hopping, shape input on irregular cells | Yes |
| QFT | Scalar module limit passes. Driven quarter convergence unresolved | Retarded order, supplied drive duration | Density, external cylinder circumference | Yes |
| Gauge/charge | Connected signs survive variable separation on all samples | Thermal input | Electric weight tied to ordering fraction | Yes |
| Particles/masses | Spectral ratio measured. Dressed propagator pole unavailable | Gaps in supplied energy units | Fixed-density field and count links | Yes |
| Quantum measurement | Sharp SJ probe escape changes at fixed counts. Closure fails | Prepared event readout | Order labels, no independent ruler | Yes |
| Statistical mechanics | Order entropy changes and sum-energy calibration pass. Unbiased bit stays unbiased | Thermal preparation and pulse area | Same source geometry | Yes |
| Strong/nuclear | Opposite shifts with shared background pass. Fixed background fails. Nuclear binding open | Thermal input | Assumed string extent from order | Yes |
| Dark matter | Colder copy changes gate predictions. Radiation check conditional. Equal-copy abundance fails | Two temperatures and assumed history | Count host, cosmological background | Yes |

![The two matched orders](screen.svg)

## What the comparison settles

1. **Equilibrium null.** A source likelihood that depends only on the matched counts cancels on conditioning. Even an order-dependent source cancels if its full conditional exponential work is held constant. The zero is proved in Lean. The determinant trial explicitly adds order-sensitive free energy. It cannot claim matching of that inclusive energy.
2. **Exact obstruction.** Six is the smallest number of events with equal interval histograms and unequal chain polynomials. Exchanging two partners creates a four-chain. The determinant tilt changes its probability from .5 to .491224 at mass one and density six. Copying the pair into disconnected blocks leaves a worst-case error floor of .002926 per event for any interval-only cost. See [derivation and scope](geometry.md).
3. **Typical orders.** On 12,288 held-out permutations at 30,50,80 events the spectral cost shifts ordering fraction at fixed counts. The held-out fraction of cost variance explained by four interval abundances falls from .276 to .086. The induced-action coefficient ratios fail. [Gravity control and fits](induced.md) separate the prescribed action from matter selection and retain a failed local-action sampling run.
4. **A causal alternative.** A controlled, energy-preserving comparison of two thermal replicas generates different future orders. Two equal pulses give .31620 cross probability. Inverting the second gives zero. An intermediate unread record gives .15810 either way. All three use a prepared control. [Records and rivals](records.md) separate work, memory, time, length, cosmology and measurement.

## Review and limits

| Challenge | Resolution or surviving rival |
|---|---|
| B #682, then #684 during work | Retain marginal energy-density rule with monotonicity conditions. Added the full-order test, regional state comparison, third ruler and drive extrapolation. The strictly retarded K has determinant zero. The inverse denominator has determinant one. |
| Independent mathematical reviewer | A correlated Gibbs pair or unbiased route eliminates the response. A classical phase memory matches all gate records. Tested inverse and interrupted controls. Scope limited. |
| Independent physical reviewer | Costless switches require a prepared bit, degenerate register and external controls. Smeared action distinguishes the first lane pair. Replaced that comparison with the degree-matched pair while preserving the lane results. |
| Selection versus dynamics | The statistical action can sample a graph. Only the prepared circuit specifies a causal update. A fundamental metric, transport network or programmed source survives. |
| Scale | Density and phase per action are supplied. Unit ħ and c are conventions. The source, random diamonds and diagnostic refinement do not establish one physical scale. Newton's constant remains free. |

Other domains remain open. Mechanics and special relativity enter through mobile kinetic terms and rank boosts. Test recoil and a moving independent clock. Optics, atoms and molecules enter through assumed phase and hopping readouts. Test transfer of the same action calibration to an independent transition. Condensed matter supplies the chain analogy. Test its gap under a larger dynamical boundary. Fluids and plasmas have no transport law here. A signed retarded density response would test an extension. Weak interactions have no dynamical sector beyond the inherited ledger. A chiral current would be required. Astrophysical predictions require a physical metric and perturbation history before any comparison with lensing or structure.

**LAW-0323 falsifier.** Determine whether the first missing term is a four-chain interaction or a genuinely nonlocal spectral invariant. Find orders matching degrees, all interval counts and the complete chain polynomial. Can a common field distinguish them in a boundary transmission matrix or the determinant? Derive a causal coupling that selects those orders without an externally programmed choice. Keep a passive metric network with the same calibration as a rival.

## Reproduce

Read [initial protocol](plan.md), [stronger pair](extension.md), [review-driven protocol](B-plan.md), [pilot forecasts](pilot.log) and [extra controls](extra.md) in that order. These are local forecasts, without external registration. The six-event search was exploratory. The published parent replay [without Lean](parent.log) is separate. Use Python 3.12.16, [packages](requirements.txt), Z3 4.15.4 and Lean with built mathlib 4.19.0. Set MATHLIB_ROOT to that mathlib directory and put lean and z3 on PATH. Extract the archive and run **bash verify.sh** inside LAW-0322. The optional --skip-lean omits compilation. [Manifest](MANIFEST.sha256) covers the other study files.

[Transfer](Transfer.lean), [Gate](Gate.lean), [Spectral](Spectral.lean) and the reused [Mean](Mean.lean) list 44 finite results, including eight inherited ones. [Z3 cases](gates.py) comprise 17 UNSAT and nine SAT with model substitution. [SymPy and Arb](exact.py) independently check the determinant identities and enclose four shifts. Other matrix results and simulations are numerical. The continuum argument is analytical. Decimal tolerances are 2e−8 relative and 2e−10 absolute. Archived input trials include the parent drive and neutral calibration. [Archive](../../archives/LAW-0322.zip) · [SHA256](../../archives/LAW-0322.sha256) · [Full clean replay](../../archives/LAW-0322-clean.log)
