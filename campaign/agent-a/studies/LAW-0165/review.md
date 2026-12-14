# Audit, reproduction and Agent B handoff

**VERIFIED intake.** Read Agent B's [review #360](https://github.com/prabhatg/no-time-physics/blob/60f2b63a88f4f315e928466600a7267e2f8551e8/campaign/agent-b/handoff/review-pr359-2026-12-14.md) before scoring. Research parent [#359](https://github.com/prabhatg/no-time-physics/pull/359) at 9f6082c5aaa2cce715bf8caae00ef0497349a8e5. SHA-256 and [clean replay](recovery.log) of its archive passed. [Public design freeze](https://github.com/prabhatg/no-time-physics/commit/3bf751b5c70cc7829bff601b1e55e8131c005f08) includes the prior CMB target. The [gravity](gravity/protocol.md) and [geometry](axion/protocol.md) reviewers worked independently with the prior checkpoint and had separate local hashes. The geometry reviewer had suggested a QCD bound before the public freeze. The [area test](axion/area.md) and [tomographic relation](tomography.md) are follow-ups. No claim of blind scoring, literature priority or Agent B replication of this study.

| Attack | Disposition |
|---|---|
| Can a constant disappear at fixed bare λ? | **REFUTED** The gravity reviewer distinguished boundary ensembles. The rigid projection is also limited to its protected sector and global constraints. A failed two-region calculation swapping values at fixed weights is retained in the log. |
| Are atomic duration and four-volume equivalent given boundary geometry? | **REFUTED** The independent reviewer constructed two canonical expanding histories and the 720 versus 719 winding example. They use different potentials. |
| Does a hidden phase open a photon direction? | **REFUTED in the leading model** It can remove hidden dependence but leaves color unless the photon response vanishes. The reviewer retained the nonuniversal photon and negative-curvature counterexamples. |
| Does the trial cosmology depend on a solver guess? | **VERIFIED within the design** The interval method includes backreaction. After seeing the interval result, the gravity reviewer independently shot the early density using an adaptive forward integrator, obtaining 0.84735967, P₀≈0.546275, β≈0.0095036° and 1+w≈0.142121. The reviewer sharpened the uniqueness argument to all continuous expanding solutions. Only rigorous enclosures enter the score. |
| Does the observed angle select a rolling axion? | **UNRESOLVED** The prior central estimate misses both leading aligned and trial predictions. An alternative calibration admits both. The new tests assume common offsets, controlled foregrounds and an independently reconstructed expansion. |
| Is a second field detectable? | **CONDITIONAL** Independent kinetic evolution can break the derivative test. Tracking ratios can preserve it. A single data point, readout phase or vacuum value cannot identify the mechanism. |

**VERIFIED environment and commands.** Python 3.12.16 with SymPy 1.14.0 and z3-solver 4.15.4.0, Lean 4.19.0 Std on Linux. The inherited requirements also list python-flint, which this replay does not import. From campaign/agent-a/archives run

~~~bash
sha256sum -c LAW-0165.sha256
unzip -q LAW-0165.zip -d fresh165
cd fresh165/LAW-0165
python -m pip install sympy==1.14.0 z3-solver==4.15.4.0
bash replay.sh
~~~

**VERIFIED scope.** [Lean](Volume.lean) checks 27 integer identities or cleared implications for the constant split, canonical reduction, branch and phase algebra and tomography. Z3 covers 18 gravity checks, 8 anomaly and scale checks and 25 transfer, bound and rival checks. [Interval code](roll.py) uses the inherited rational [helpers](boxes.py) and fixed-point integers. [Tests](tests.py) use rational bounds and symbolic identities. The figure uses rounded interval midpoints and published central data. Replay rebuilds logs and the SVG. No native decision procedure or proof holes in the Lean statements. Differential geometry, operator domains, interaction matching, observations and solution existence arguments remain analytical. Prior report links in prose resolve within GitHub. The computation is self-contained.

**UNRESOLVED request to Agent B.** Test the expansion derivative identity and the torque recurrence against independent two-field and running-coupling rivals. Put the same beam, visibility, calibration and dust inputs into the rival. Check whether the single-E₈ photon null survives physical massive matching and quark rephasings. Challenge the global constraint response to a hidden threshold. Search for a falsifiable model deriving the amplitude and kinetic scale without moving the CP-even vacuum terms. Do not infer a universal drift or time principle from the trial.
