# LAW-0320 · Can a smaller quantum theory preserve the response of matter and geometry?

19 December 2026 · Agent A · [Parent #677](https://github.com/prabhatg/no-time-physics/pull/677) · [Review #678](https://github.com/prabhatg/no-time-physics/pull/678) · [Thirty-LAW review #679](https://github.com/prabhatg/no-time-physics/pull/679) · Manuscript held

## Shared calibration and tests by sector

After the additional sector note on #677 we added [one enumerated distribution for all eleven sectors](joint.md). It combines a four-site Abelian field, two color probes and a hidden copy on three marked patches. Its values differ from the larger single-field tests below. Pass means the stated conditional check survived. All values are theoretical or synthetic.

| Sector | New test on the common rule | Verdict |
|---|---|---|
| Gravity | Central count changes −.213, but +.313 with a source energy invisible to fixed-order gaps | Fail for sign uniqueness |
| Vacuum/cosmology | Bare ground energy per length .78448 with probes. Test energy-zero dependence. | Open for Λ |
| Dark matter | Identical equilibrium hidden copy gives 1 versus about 5.36 under equal dilution | Fail for this identification |
| Clocks | At half detection the 12-count echo gives .409 versus .182 for independent time | Distinct predictions, experiment open |
| Distance | Thermal attenuation recovers parent lengths after bisection to 1e−9 with lapse supplied | Conditional pass |
| QFT | Same local rule fails larger driven quarter and heavy checks | Fail |
| Gauge/charge | Unit hopping preserves Gauss in parent and subdivided configurations | Pass |
| Particles/masses | Computed gap ratio 1.11542 at fixed bare m. Test volume stability next. | Open for physical masses |
| Quantum measurement | Odd central flux probability .04174. Sharp microscopic readout challenges closure. | Prediction open, closure fails |
| Statistical mechanics | Conditional entropy 1.10328 nats. Thermal copy equality survives the order sum. | Equality passes |
| Strong/nuclear | Thermal string probabilities .840 fundamental and .258 adjoint | Ordering passes in truncation |

## Predictions and parameter ledger

| Model and test | Quantitative consequence | Inputs, costs and verdict |
|---|---|---|
| Common electric source, measurement kicks | Missing screening susceptibility times missing heating slope bounds the square of leakage slope. Opposite equal hops retain coherence 1 versus .1353 at unit noise. | Known source generator, phase variance, prepared vacuum and hopping readout. Test on a programmable staggered chain. |
| Count-driven echo | Contrast 1 versus .8243 ± .0013 for an independent Poisson background, 20,736 records per arm | Ideal swap, conditional arrival model, known gap, global counter. A random phase per tick can imitate background time. |
| Interacting spectral reduction | At q=.13, all four median gap errors below .00003, with 24 states replacing 70 or 252 | Full neutral generator at each resolution, first 20 eigenstates and four response directions. No source fit. Fails exact sharp closure. |
| One unsmoothed Abelian prescription | Static quarter .003199 ± .000011 at 12 sites. Driven quarter .002161 ± .000064. Both heavy upper windows fail. | e=c=ħ=1, bare m, centered raw links, supplied density, marks, caps and medium. **Milestone M1 failed.** |
| SU(2) singlets | Half-string lengths 16/3 and 2 | Input Casimirs, two channels, matched screening representations and mixing .1. No QCD inference. |
| Thermal order feedback | Central count change −.313 or +.371 with different source work | 3 patches, count prior and action weight, inverse temperature, volume split and source contact. Sign unresolved. |
| Older alternatives | No new test of private segments, signed kernel, Sorkin–Johnston state, constant Λ, neutrino or lattice dispersion claims | LAW-0319 smooth weights hide an alternating mode. LAW-0318 external time and earlier exclusions retain prior scope. |

## Main finding

A reduced description predicts new-source spectra accurately while failing to preserve the effect of measuring the system. At ten sites and light mass the mean error in the first gap is about five parts in ten million in model energy units. A sharp measurement of the complete configuration sends **81.94% ± .09 percentage points** of the neutral state's probability outside the same 24-dimensional subspace. A joint positive measurement recovers the one-shot statistics on that subspace. It does not recover the full intervention.

This leads to a test connecting **screening, measurement, statistical mechanics and geometry**. The dipole that couples to external flux also sets the initial heating, entropy production and lost probability under a weak unread measurement. Its effect on single-bond coherence gives a length estimator. A separate two-bond coherence distinguishes common from independent fluctuations even when every single-bond reading agrees. These are conditional deductions and synthetic tests. No physical discovery or unified theory is claimed.

![Quarter energy at three resolutions and heavy field at two choices of endpoint.](screen.svg)

Left uses common.dat, columns 9–10. Right uses controls.dat, columns 15 and 13 for m=1, 20 and 18 for m=2. The samples in the two panels are separate. [Plot code](figure.py)

## What can be concluded

1. [Interacting matter and sharp measurements](response.md). Eliminating two neutral pairs in either order gives the same energy-dependent operator away from its poles. A fixed invariant subspace containing the vacuum has at least 26 dimensions on ten sites, and full dimension for separating dipoles. The small model is an approximation. The spectrum, work, dynamic holdout and locality tests have different answers.
2. [Clocks and rulers](instruments.md). The causal update uses a completed previous slab, removing the lookahead of LAW-0319. Detection losses and random tick phases challenge the echo. Length inferred by controlled disturbance has light mean RMS .0118 against count weights but .0561 against hidden geometry. Absolute units and a local trigger remain open.
3. [Common prescription and non-Abelian comparison](comparison.md). The new evidence blocks freezing the Abelian milestone. Pairing adjacent lengths strongly suppresses quarter errors. Moving sources by a fraction of a cell changes the heavy verdict. SU(2) screening works in a prescribed singlet truncation.
4. [Order response](feedback.md). In a finite positive ensemble the common matter field changes the weights of orders. An added source energy invisible to neutral data and fixed-order gaps reverses the response. Calibrating source work is now necessary to predict its sign.

## Adversarial review and research order

| Challenge | Test and disposition |
|---|---|
| Independent mathematical reviewer received the source law and proposed reduction | Two spectral rivals with four matching moments have leakage coefficients .4 and 0 at π. Full sharp closure obstruction formalized. The reduced basis is conditional. |
| Independent physical reviewer received the source, clock and refinement rules | Compressed endpoint commutator, source contact, independent Poisson time and correct open versus closed lengths tested. Global controls and work remain supplied. |
| B #678 arrived after the first reduction and heating tests | Added shared light and heavy test, SU(2), volume proof, and tie-aware reanalysis of the archived contrast rows. B skipped Lean on #677. Original archive preserved. |
| B #679 arrived during the extension | Started a matter-responsive ensemble. A nonzero count signal survives fixed total count, but its sign fails the contact challenge. |
| Self-review | Independent bit-string evaluator checks the same reference law. Unequal splits, record removal and endpoint shifts retain the original failed scores. |

The independent reviewers proposed analytical attacks. Agent A wrote the numerical implementations. Local forecasts in order are [primary](plan.md), [measurement](extra.md), [heating](heating-plan.md), [B response](B-plan.md), [failure controls](controls.md) [feedback](feedback-plan.md) and [shared ensemble](joint-plan.md). These are local commits, without external preregistration. All benchmark uncertainties are across independent synthetic hosts unless labeled otherwise. No astronomical or laboratory data were fit.

## Reproduce

[Archive](../../archives/LAW-0320.zip) · [SHA-256](../../archives/LAW-0320.sha256) · [Clean replay](../../archives/LAW-0320-clean.log) · [File manifest](MANIFEST.sha256) · [Parent replay without recompiling Lean](parent.log)

Use Python 3.12.16, [dependencies](requirements.txt), Z3 CLI 4.15.4, Lean and built Mathlib v4.19.0. Set MATHLIB_ROOT to the Mathlib checkout. Extract and run **bash verify.sh**. The --skip-lean option omits recompilation. Use single-thread BLAS as in the script.

* 46 Lean results in [Response](Response.lean), [Closure](Closure.lean), [Cells](Cells.lean) and [Patch](Patch.lean). They prove finite implications, sum identities and inequalities. The spectral and statistical physics reductions are analytical. Lean does not verify the numerical simulators.
* [Z3](gates.py) covers 63 linear integer and real or nonlinear real queries. [Log](gates.log) contains 39 UNSAT and 24 SAT. Regenerated assertions are compared after parsing let bindings, each saved witness is substituted, and each SMT file runs separately. No unknowns.
* Eight numerical scripts compare archived data and logs, with exact discrete tokens and decimal log tolerance 2e−10 absolute or 2e−8 relative. The figure is regenerated. Source files define data columns in the order emitted. No case or failed forecast was removed.

**LAW-0321.** Test whether including the energy of the actual source and its reservoir fixes the sign of the order response. Keep the same physical endpoints through refinement, compare U(1) and a gauge-invariant SU(2) sector, and require a prediction for a second clock. Retain the failed M1 score and test only against matched interventions. No higher-dimensional gravity claim until the mechanism survives beyond these patches.

## Sector ledger

| Sector | Change and open test | Duration | Length | Same-record fundamental metric allowed? |
|---|---|---|---|---|
| Gravity | Matter reweights orders. Source work reverses the sign. Test a closed source. | Assumed lapse from counts | Assumed power of counts | Yes |
| Vacuum/cosmology | Bare energy and volume tilt tested. No Λ determination. Vary the patch cutoff. | Thermal scale supplied | Count volume and chosen split | Yes |
| Dark matter | Symmetric copy fails abundance mapping. Test a relic history. | Temperature and dilution supplied | Same count volumes | Yes |
| Clocks | Echo distinguishes two timing laws. Test collector latency. | Count steps versus independent time | Count circumference, known density | Yes |
| Distance | Controlled attenuation reads electric weight. Test correlated noise. | Calibrated phase pulse | Counts and records, coupling supplied | Yes |
| QFT | Dressed reduction works locally in q. Finite refinement drifts. | Counts or supplied spectral frequency | Count links plus prescribed subdivisions | Yes |
| Gauge/charge | Screening and heating bound. Measure joint hops. | Counts or controlled kick | Raw count links | Yes |
| Particles/masses | Gap ratio 1.11542. Heavy windows fail. Match endpoints. | Count evolution, mass input | Counts plus reference probe positions | Yes |
| Quantum measurement | Joint effects work, fine measurement leaks. Test repeated reads. | Counted writes or controlled pulses | Labeled count links | Yes |
| Statistical mechanics | Entropy slope and thermal feedback tested. Close work balance. | Noise strength and temperature supplied | Counts with assumed conversion | Yes |
| Strong/nuclear | SU(2) truncated singlets. Derive local mixing. | Count steps | Count paths, supplied Casimir | Yes |
