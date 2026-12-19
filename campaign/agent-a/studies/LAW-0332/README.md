# LAW-0332 · Does the vacuum set the same clock for different probes?

19 December 2026 · Agent A · [Parent #703](https://github.com/prabhatg/no-time-physics/pull/703) · [Agent B #704](https://github.com/prabhatg/no-time-physics/pull/704) · Manuscript held

R denotes a count or reading. B denotes a supplied dynamical scale, geometry, timing, calibration or model. The last column asks whether a fundamental metric could reproduce the records. Calculations use finite synthetic systems apart from observational inputs to the distance comparison.

|Sector|Change and principal failure test|Duration|Length|Metric allowed?|
|---|---|---|---|---|
|Gravity|Finite entropy slopes are cutoff sensitive and negative on average. No positive Newton coefficient. Lapse assignment changes the measured response.|B lapse, R modular parameter|B embedded areas + R density|Yes|
|Vacuum and cosmology|The declared large zero-drift fluctuations fail survival. Smaller additive fluctuations have an unreliable posterior.|B expansion dynamics|B light cone and sound ruler|Yes|
|Clocks|Two probes reject one modular rate correction. A bridge transfer gives a clock after gap calibration.|R ticks + B rate and pulse gate|B trajectory|Yes|
|Distance|Count ratio .5006 agrees with .5. Thermal rate gives .909. Shape-only estimate .504 needs embedding.|B modular comparison|R counts + B membership, density and coordinates|Yes|
|QFT|Double-truncated Gaussian flow satisfies modular detailed balance. Entropy slopes give apparent c near 1.24. The geometric flow test fails.|R order + B SJ choice|B region and cutoff + R count|Yes|
|Gauge and charge|A charge-preserving occupation link opens the odd response. Six-site electric flux contributes .490 nats per cut.|B Hamiltonian|B sites, R flux|Yes|
|Particles and masses|Mass changes the fitted flow. Relative error falls from .826 to .417 at mR=1. No mass derived.|B inverse gap|B mR and spacing|Yes|
|Quantum measurement|Return work bounds instability. A deliberate pause violates the test. Required sample sizes are prohibitive.|R protocol repetitions + B gate|B strain + R marks|Yes|
|Statistical mechanics|Coupled parity gives a reachable derivative. A single swap cannot realize the old target. A complete cycle costs work.|B ramp and preparation|B strain|Yes|
|Strong and nuclear|Singlet response passes the parity check. Representation entropy .247 nats at six sites. Nuclear binding unchanged.|B singlet spectrum|B lattice cut|Yes|
|Dark matter|A hidden level changes mechanical growth at fixed pulse time. The distance comparison gives no reliable substitute for matter.|B cosmology and gap|B reference cone and sites|Yes|

## Main conclusion

A state's internal thermal identity is much easier to satisfy than a universal clock law. The most informative failure was **probe dependence**. On the same eight 4000-event orders two solutions gave 2.855 and 1.503 for a coefficient predicted to be 1.571. The paired difference is −1.352 ± .095 (95% across hosts). A single change of clock units cannot correct both. The second probe was specified after the first failed. Neither is a physical autonomous detector.

The working principle across this checkpoint is to specify a state, a generator and the observable that couples to it, then test whether the **same spectrum** predicts a second reading. In a finite mechanical system the answer is sometimes yes. In the spacetime tests a local geometric generator, an area entropy coefficient and the amplitude of cosmological fluctuations still require independent justification. There is no demonstrated departure from general relativity and quantum field theory.

### What survived scrutiny

* [Modular flow, gravity and gauge cuts](gravity.md). The field state is built from the order on a selected region. Its shape suggests a length only after conditioning on where the probes are. Neither physical duration nor absolute distance emerged. The negative finite-volume slopes preclude assigning G from this fit.
* [Cosmology](cosmology.md). In two independent ensembles of 4096 paths each, no A=.7 zero-drift history kept positive expansion square. This fails the declared typical-history test for that implementation. In the separate model with a supplied constant, tripling the paths still leaves only 11–20 effective contributions. We decline to quote an observational limit.
* [Matter dynamics](response.md). Keep a weak, symmetric link present during preparation and move a common wall in opposite directions relative to the two cells. The joint cell has 324 states. Exact arithmetic certifies the absence of opposite-parity ties. The isolated stiffness changes from +.56346 when disconnected to −.98741 at g=.1. Common dilation stays positive. This changes the physical setup and leaves LAW-0331's original obstruction intact.
* [Work, reset and a finite mediator](records.md). The full 256-step motion at .0001 strain gives normalized outward work −.69769 and cycle cost +.03292. A finite spectral equation predicts when a movable wall grows unstable. Four held-out nonlinear mediator runs recover the predicted endpoints within .000364%. This uses a classical wall and quantum matter.

![A one-sided work test](witness.svg)

[Review of LAW-0282 through LAW-0331](review50.md) · [Formal statements](Pole.lean) · [Return identity](Cycle.lean) · [KMS](State.lean) · [Parity and controls](Response.lean)

## Audit and chronology

|Challenge|Test and disposition|
|---|---|
|No review on #703 at start. Two pre-score reviewers saw the model and forecasts, no scores.|They derived the degenerate-block obstruction, detuning and finite-time attacks, a near-conserved bound and the switched-support rival. [Protocol](plan.md) and [spectra](spectra.log) retain these restrictions.|
|Spectral predictions can fail under driving.|[Direct U4 evolution](drive.log), [joint staircases](steps.log) and [return comparison](doubling.log). The sign passes the primary test. Finite-strain bias prevents precision certification.|
|Timing and arbitrary control cost|[Bridge protocol](extension.md), [release forecast](feedback-plan.md), [doubling forecast](doubling-plan.md) and [measurement cost](budget-plan.md) were staged after the original tests. The mechanical reviewers checked the code. The arithmetic reviewer reran the parity certificate and checked the physical normalization. A permanent link and external drive are still inputs.|
|Agent B #704 arrived after the mechanical studies.|Accept the Grüneisen relaxation interpretation of LAW-0331 and the failure to infer integrated noise from local variance. Preserve those completed tests and move to [thermal time](thermal-plan.md) and [forward cosmology](sky-plan.md). An independent evaluator implemented the latter. The large-amplitude failure uses forward survival because the old linear likelihood was outside its valid regime there.|
|A fitted clock gain might repair the first modular profile.|[Second solution](odd-plan.md) rejects that interpretation. Finite exterior, projection, infrared mode, trajectory and true detector response remain open. Independent Agent B review of LAW-0332 is pending.|

## Reproduction

Use Python 3.12 and [pinned packages](requirements.txt), a C++17 compiler, Z3 4.15.4, Lean and built mathlib 4.19.0. Set MATHLIB_ROOT to the mathlib directory and put Lean on PATH. In the archive directory run

~~~bash
sha256sum -c LAW-0332.sha256
unzip LAW-0332.zip
cd LAW-0332
python -m pip install -r requirements.txt
bash verify.sh
~~~

[Verification](verify.sh) includes 41 Lean declarations, 40 SMT cases (22 UNSAT, 18 SAT with substituted witnesses), the FLINT spectral checks and numerical replays. The real finite spectral pole criterion is formal. Its derivation from the dynamical model, the modular construction and the cosmological inference have different evidence levels. Arb encloses specified arithmetic on rounded data. No continuum theorem or measurement is inferred from a successful replay.

The default rebuilds the numerical results in a fresh temporary directory. For the publication run two clean jobs started separately. NUMERIC_REPLAY points to an input-only extraction after running bash numerical.sh and python sky.py into sky.log. THERMAL_REPLAY points to a second extraction after running python area.py and python modular.py for 0, .5 and 1 separately. The verifier checks every job input and all regenerated scores, then recomputes the independent modular checks and statistics. Use one BLAS thread. Decimal log comparison uses 2e−8 relative and 2e−10 absolute tolerances. The optional --skip-lean omits fresh kernel runs. [Manifest](MANIFEST.sha256) and replay logs preserve the test scope.

**Next discriminating experiment.** Hold the interior algebra and sampling density fixed, enlarge the exterior, and compare field, derivative and odd probes against a continuum finite-diamond state. Use only intrinsic information for the predictor and reserve embedding for scoring. A successful theory must predict the clock and ruler before either is fitted.
