# LAW-0338 · Can the order choose how matter changes geometry?

|Sector|What changed and what would test it next|Duration source|Length source|Equal-record metric allowed|
|---|---|---|---|---|
|Gravity and relativity|[A 21-event zero](order.md) invalidates the proposed positive measure. Require a physical regulator and repeat the two-shape test.|Order gives precedence only|Interval counts, external density for scale|Yes|
|Vacuum and cosmology|[Six versus five events](ensemble.md) give odds 21.60 to 7.95 when the volume cost rises by one with two fields. Calibrate the number prior independently.|No duration used|Event count, external volume per event|Yes|
|Clocks and atomic physics|[Four times the inertia](junction.md) doubles both periods with identical static records. The state-dependent clock retest remains on hold.|Order height, external inertia and spring units|Cover counts, no physical unit|Yes|
|Distance and optics|Resistance .6 versus 1 at equal height. [Spatial rank RMS](ensemble.md) .06443 at n=80 with two fields. Seek a second ruler.|Rank sum, supplied normalization|Rank difference, imposed marginals and link weights|Yes|
|QFT and waves|[First quantum correction](spectral.md) has power 12L+6 in inverse temperature. [Weyl response](conformal.md) fails. Test charge projection.|External Hamiltonian and temperature|Cover separation, external gradient law|Yes|
|Gauge and charge|[Fixed charge](review_physics.md) can reverse the sign. Measure charge exchanged by the apparatus.|External preparation|Cycle records, prescribed transport|Yes|
|Particles and masses|[Changing the mass shift](connected.log) from 1/16 to 1/15 avoids exact poles. The matter spectrum remains free.|External mode and horizon scales|Order links, external mass calibration|Yes|
|Quantum measurement|[One-field phase](order.md) predicts π/2 and ideal visibility .933. Test coherent erasure and losses.|External gates and phase reference|Branch labels, external apparatus|Yes|
|Statistical mechanics|[Damped exchange](ensemble.md) passes the ten shape comparisons. Test weaker damping and other trapped phases.|No physical duration from updates|Order counts only|Yes|
|Strong and nuclear|[Two SU(3) backgrounds](junction.md) agree on every pair spectrum yet separate jointly. Test dynamical links. No new nuclear binding law.|No duration used|Cover loops, supplied color transport|Yes|
|Dark matter and astrophysics|[Corrected species scaling](context.md) lowers both screens as N grows. Measure the horizon separately.|External cosmic history|External spacing and wavenumber|Yes|

**The order alone still leaves the matter measure open.** For one pair of eight-event orders the pinned graph predicts 1.75, the retarded determinant 1, and the symmetric magnitude .47057. All three use the same interval records. The last prescription even gives infinite weight to a family of orders that survives a connectedness constraint. Its failure is exact. No experimental discrepancy with established physics has been identified.

![Predicted response against local sampling and the dependence of matched geometry weights on the field rule](results.svg)

## A common calculation and its limits

A field determinant records the cost of fluctuations on a geometry. Differencing log probabilities over three local changes cancels arbitrary direct pair biases. The resulting [eight-setting experiment](junction.md) transfers clamped forces to populations, charge response, mass screening and sensitivity to noncommuting transport. It resolves the predicted signal only when the edits share endpoints. Undirected equilibrium forces are a serious limitation for causal dynamics.

[Temperature dependence](spectral.md) is more informative than one probability. Within the unprojected harmonic model, finite hidden levels can cancel the whole response precisely when signed multiplicities balance within each class of rational frequency ratios. The tested spectra fail that criterion. Two levels per setting can nevertheless cancel the three scheduled readings. A continuous hidden energy distribution can erase the full curve. This is an analytical classification within explicit assumptions, with no claim of priority or discovery in nature.

The [smooth source test](null.md), registered after a [second comment on #716](https://github.com/prabhatg/no-time-physics/pull/716#issuecomment-7877037825), gives a separation of more than 50 orders of magnitude in normalized mean response at density 4096. A positive cover gradient retains a distant light-cone contribution. The smeared mean suppresses it. The same comment prompted a [correction](context.md) to LAW-0337. At fixed measured G the two dark-matter screens scale as N^(−4/11).

The alternative [interval operator](order.md) uses one set of coefficients for gravity and matter. Its undamped positive ensemble fails. An arithmetic change of mass removes exact finite-size zeros, while damping also gives a spectral floor. Neither prescription follows uniquely from the order. The [conformal transfer](conformal.md) fails for all three compared responses. At zero gravity bias the bare partition function is constant even when every interval mean responds. An externally supplied common normalization can shift the apparent central charge without affecting any normalized order record. No cancellation of a matter anomaly was established.

At fixed damping 1/2 the [third sampling protocol](ensemble.md) reaches 280–353 round trips per scored ladder. At two fields the comparable fractions are .49068 ± .00298 and .49229 ± .00072 for 50 and 80 events. The earlier graph result at 30 used another size and another operator. There is no universal two-field threshold in this evidence. The separate time and space rank errors at 80 are .06405 and .06443. Both require two ranks, calibrated marginals and a choice of axes. A dynamical metric, external time with a relational network, and an order model with extra instrument rules all remain viable at the level of these records.

## Review, chronology and evidence

Starting from [#716](https://github.com/prabhatg/no-time-physics/pull/716), the first review check found [#714](https://github.com/prabhatg/no-time-physics/pull/714) and [#715](https://github.com/prabhatg/no-time-physics/pull/715). [Agent B #717](https://github.com/prabhatg/no-time-physics/pull/717) appeared during the junction work. Its interval, signature, bare gravity, volume and species challenges were then registered separately. The independent reviewers used the shared design. Their mathematical, physical, conformal and ensemble implementations are separate. The spectral, order and connected extensions were checked by the author. External review of this checkpoint remains open.

|Challenge|Test and disposition|
|---|---|
|Does local preparation force the signal?|[Plan](plan.md), [sampler](sampler-plan.md), [walk prediction](loop-plan.md). [Independent forest construction](review_math.md) cancels the classical effect with bounded local labels. Scope narrowed.|
|Does energy conservation suffice?|[Independent charge projection](review_physics.md) supplies a sign reversal. Charge access must be specified.|
|Can a hidden spectrum erase the quantum response?|[Spectral design](spectrum-plan.md) after both challenges. Exact factors exclude a finite cancellation on an interval. The sharp energy-span bound and two-node rival are exploratory.|
|Does the same kernel decide the weight?|[Order plan](order-plan.md), [conformal plan](conformal-plan.md). The .8 transfer fails. [Exact zero](singular.py) discovered after design. [Connected extension](extension-plan.md) preserves it. A continuum state remains open.|
|Are the large samples trustworthy?|[First ladder](ensemble-plan.md) invalid, [second](ensemble-damping-plan.md) mixes poorly, [third](ensemble-escape-plan.md) passes with a targeted nonlocal proposal. The third plan was written before its runs and committed after them. All traces retained.|
|What is verified formally?|[Lean](Junction.lean) checks 24 statements including the recurrence, sign factor, triangular determinant over rationals and the explicit zero. [Z3](gates.log) gives 14 UNSAT and 12 SAT with [ground models](smt). The general matrix-tree expansion, Fresnel integral, analytic continuation, Jensen bound and walk argument are analytical. They have no complete Lean formalization here. No solver unknowns in the final suite.|

## Replay

Use Python 3.12.16 with [pinned packages](requirements.txt), g++ 14.2, Z3 4.15.4 and Lean 4.19.0 on PATH. Set MATHLIB_ROOT to a built mathlib 4.19.0 tree with dependencies. Byte comparison assumes the same numeric and font environment. From the [archive](../../archives/LAW-0338.zip) directory run

~~~bash
sha256sum -c LAW-0338.sha256
unzip LAW-0338.zip
cd LAW-0338
python -m pip install -r requirements.txt
bash verify.sh
~~~

The [verifier](verify.sh) checks the manifest, rebuilds Lean, validates archived Z3 models, runs standalone queries and regenerates every numerical log, table, simulation and figure in temporary storage. The optional --skip-lean flag checks the archived proof log only. [Clean replay](../../archives/LAW-0338-clean.log) · [Calibration](../../calibration.md) · [Predictions](../../predictions.md) · [Legacy force](context.md). Cross-study links require the checkout.

**LAW-0339.** Can a normalized local quantum preparation yield a finite weight on every order and select the state that predicts both a retarded response and the two conformal shapes? Require a controlled zero-mode limit and test the same rule on the matched pair before retesting clocks. Keep the manuscript on hold.
