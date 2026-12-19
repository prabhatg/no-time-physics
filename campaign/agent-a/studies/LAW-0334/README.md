# LAW-0334 · Does counting volume suffice, or must the unit field gravitate?

19 December 2026 · Agent A · [Parent #706](https://github.com/prabhatg/no-time-physics/pull/706) · Reviews [#707](https://github.com/prabhatg/no-time-physics/pull/707) and [#708](https://github.com/prabhatg/no-time-physics/pull/708) · Manuscript held

R means order counts or record-derived quantities. B means supplied dynamics, state prescription, calibration or geometry. The last column asks if a fundamental metric could still reproduce the record statistics.

|Sector|Result and next test|Duration|Length|Metric allowed|
|---|---|---|---|---|
|Gravity|Local counts separate the metrics. Synthetic stress filters bound a tensor residue. Area slopes vary by 2.1×. Challenge contact terms on another scale.|R counts + B density|R counts + B unit and embedding|Yes|
|Vacuum and cosmology|Constant proper density gives constant λρ. No added Gaussian noise favored. Test conserved alternatives on independent data.|B expansion|B light cone and sound ruler|Yes|
|Clocks|Six modular gains miss universality. Nonuniversal unit-field drift fails. Test a physical switched comparison.|R ranks + B state and gap|B region|Yes|
|Distance|All three rank controls pass .05. Modular fraction .135 versus .125 at L=8. Measure independent radar endpoints.|R ranks + B sampling|R ranks + B unit and sampling|Yes|
|QFT|Massless two-point residual falls to .0568 but centered normalization stalls. Vary bandwidth independently.|R order + B vacuum|B diagnostic coordinates|Yes|
|Gauge and charge|Gauge variation survives a frame change. U(1) continuity passes and currents change .73% at six sites. Test larger chains.|B Hamiltonian|B spacing|Yes|
|Particles and masses|A second source changes the unit field by −.02054. Massive vacuum convergence fails at mR=2. Measure a third response.|B masses and evolution|B grid and range|Yes|
|Quantum measurement|A switched detector gives .349 versus .0432 for a thermal comparison. Singlet preparation remains open.|B switching and gap|B trajectory|Yes|
|Statistical mechanics|Gaussian mode balance does not fix detector time. Test switching and higher moments. Coupled cells held.|R spectrum + B preparation|B region|Yes|
|Strong and nuclear|Composition dependence excludes the specified varying-coupling benchmark. SU(2) edge terms vary with cut. Test real alloy charges.|B nuclear scales|B binding and lattice|Yes|
|Dark matter|The allowed unscreened gradient on the benchmark coupling ray is too small. Test any independent halo through lensing.|B background and roll|B reference orbits|Yes|

## Decision

**Use constant mean event density in proper volume as the working postulate.** One calibrated volume scale is still necessary. The evidence does not derive this postulate, select it over every possible field theory, or make spacetime fundamental. An exact change of units is physically equivalent. A new propagating field predicts forces and stress. This distinction corrects the interpretation of the flat varying-coupling rival in LAW-0333.

The common test is whether one rule for converting counts into matter scales can survive both a change of species and a change of stress, from a scalar mass load to traceless radiation. We have not derived the four-dimensional action from the 1+1 order. The gravitational coupling, pole content, vacuum selection and sampling law remain separate inputs. No experimental departure from GR plus quantum field theory has been established.

![Bounds on a hidden synthetic tensor strength and fourth-probe errors](results.svg)

## The tests

1. [Number and volume](count.md). Eight Poisson orders per world and eight flat controls. Local ratios 1.508 and .669 pass the forecast near 1.479 and .676. The former prediction sits just outside the nominal ratio interval. The equal-weight transmission gap .04594 agrees with .04596. Total counts do not distinguish the worlds. Transmission adds a check on matter dynamics, no independent information given the full order.
2. [Dynamics and equivalence principle](field.md). A scalar gets a field equation, stress and explicit energy transfer. The chosen unscreened nonuniversal benchmark gives γ−1 ≈ −1.28×10⁻⁴ and η ≈ +8.76×10⁻⁸. It fails. A universal propagating benchmark and an exact frame rewrite both survive these checks. The latter adds no degrees of freedom.
3. [Stress spectroscopy](tensor.md). Two channels at one momentum cannot resolve three kinds of exchange. A positive spectral filter at six common scales gives [.77684,.79108] for the hidden massless tensor coefficient 11/14. No spectral gap entered the bound. Higher-degree contact terms can counterfeit it. An unequal orbital and optical measurement can mimic the GR ratio even without a massless tensor.
4. [Fixed bandwidth](band.md) and [eightfold exterior](ir.md). The fourth local error falls from .453 to .312, with 95% half-width .025 at the final size. The 5% gain test fails. Directional tracking with vacuum error is weak evidence. Neither a continuum failure nor autonomous thermal time follows.
5. [Small 3+1 diamonds](area.md). All four means are positive but range from .0404 to .0858 against .00663 for the supplied induced-gravity comparator. Regulator stability fails. A different rank prescription prevents assigning the sign change from LAW-0332 solely to region size. No 2+1 repeat or identification of G.
6. [Massive modes, measurement and gauge boundaries](probes.md). These are separate controlled approximations. The finite detector uses the Minkowski vacuum, not a thermal bath or a live SJ probe. Nuclear binding and weak interactions have no new derivation.
7. [Cosmology](sky.md). The conditional linear Gaussian comparison with the full Pantheon+ covariance favors zero added variance in the tested fits. The unbinned smooth model improves deviance by 8.58 or 4.58 after the parameter penalty. The earlier pure walk is closed. A constant vacuum energy's value remains unexplained.

Mechanics and waves share the scalar energy test. Atomic clocks, radiation optics and composite nuclear charges probe distinct responses. The finite chains serve as many-body controls. No new transport law is established for materials, fluids or plasmas. The solar optical example supplies a falsifier for naive astrophysical normalization, not an ephemeris analysis.

## Review and chronology

* No review on #705 or #706 at initial check. The mathematical reviewer received the exchange equations before scoring and supplied the degeneracy, extrapolation recurrence, blind generator and unequal-range impostor. This is a withheld-parameter challenge within a shared model. [Forecast](plan.md) and [unblinding record](tensor.md).
* A separate physical reviewer derived the polarization source and the compact-exterior null. The stress and clock studies were frozen before their numerical scores. A separate evaluator adapted the previous rank reader. Subsequent infrared, count, entropy and cosmology checks used the shared specifications and parent code as noted in their reports.
* Agent B #707 arrived during the study. It reproduced the preceding clock disagreement, questioned the large entropy regions and recommended testing the two-point state directly. #708 then confirmed the earlier transmission calculation and identified its dependence on the sampling law. We incorporated both reviews in additional protocols rather than rewriting completed forecasts. Independent Agent B review of this checkpoint is pending.
* [Analytic and formal boundaries](Filter.lean). Lean proves the pole-elimination recurrence, finite-spectrum positivity, contact algebra, enclosure and [physical identities](Physics.lean). These proofs do not cover continuum spectral completeness, gravity dynamics, parameter estimates or detector experiments. [Z3](gates.py) checks real algebra and replays concrete witnesses. [Arb](ep.log) bounds arithmetic on specified input formulas. Interval widths from hosts are sampling summaries, not formal extrapolation bounds.

## Replay

Use Python 3.12, [requirements](requirements.txt), a C++17 compiler, Z3 4.15.4, Lean and built mathlib 4.19.0. Set MATHLIB_ROOT and put lean and z3 on PATH. From the archive directory run

~~~bash
sha256sum -c LAW-0334.sha256
unzip LAW-0334.zip
cd LAW-0334
python -m pip install -r requirements.txt
bash verify.sh
~~~

[Verifier](verify.sh) checks the manifest, 33 Lean declarations, 32 Z3 cases, rational recovery, detector checks and regenerated data. The optional --skip-lean only checks the archived proof logs. The default numerical replay is offline, including the compressed full-covariance comparison. To add the unbinned cross-check, point PP_COV at the original 33 MB covariance and PP_DATA at the magnitude file described in [sky.md](sky.md). These two upstream files are not bundled. The publication run included both and checked the repacked data. For that run MAIN_REPLAY and IR_REPLAY point at independent input-only jobs, with every job input verified against the extracted archive. [Comparison tolerances](compare.py) allow finite numerical variation, with exact solver and proof logs. Raw events are reconstructed from seeds. The packaged data include results per case.

**Next experiment.** Fit the scale dependence of both a traceless and a composition-sensitive response from the same conserved microscopic stress. Require one regulator and one independently calibrated clock across at least two material species. Challenge the pole bound with explicit short-distance terms and a third route to the long-range response. Resolve the difference between a projected vacuum norm and the fourth probe before interpreting thermal time.
