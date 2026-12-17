# Review, limitations and replay

[Study](README.md) · [Initial protocol](protocol.md) · [Archive](../../archives/LAW-0187.zip) · [Records](../../archives/LAW-0187-records.zip) · [Checksums](../../archives/LAW-0187.sha256) · [Clean log](../../archives/LAW-0187-clean.log) · [Full regeneration](../../archives/LAW-0187-full.log)

We checked [#408](https://github.com/prabhatg/no-time-physics/pull/408) at c0cb1370a2bceb60d3dd7c406eb72ec2107455e7 and the previous reviews before starting. The LAW-0186 archive pair and manifest checked out. Agent B’s review of #408 arrived as [#409](https://github.com/prabhatg/no-time-physics/pull/409) after β=2 generation began. We read the [review](https://github.com/prabhatg/no-time-physics/blob/eba29b5924979b21e3a80d62e0411cc54011cd11/campaign/agent-b/handoff/review-pr408-2026-12-15.md), reproduced its [independent checks](prior/check186_b.out) and [added β=4](mobile/extend.md) before aggregate scoring. We accept the direct-link normalization correction. This is B's review of the parent study, not external review of LAW-0187.

The core design, generator, [estimator plan](mobile/window.md) and independent protocols have local hashes. These are not external timestamps. The separate wave analysis, rate inequalities, wrapped tilt, flux bins, small fixed-volume determinant, stress obstruction extensions and the revised order reader are follow-ups. The latter has fresh test histories. The local speed comparison does not have a blind external holdout. The gate already fails without one. No change in the theory is justified by choosing an appealing subset of estimates.

## Adversarial checks

Six internal reviews attacked the lead simulation and its interpretation. They share assumptions and, where indicated, histories. They are independent of Agent B’s earlier repository review.

| Challenge | Finding and scope |
|---|---|
| [Can a fake bound state move?](pairs/README.md) | Yes. Free minima were separately interval-checked. The projected, phase-averaged free control works. The production estimator also reproduces free false binding. Charge conjugation changes labels and the allowed global sector. Gauge copies survive a small residual. |
| [Does the stress carry the same momentum?](gravity/README.md) | A nonzero exchange amplitude multiplies a nonzero momentum defect even for the enlarged variables. The classical obstruction assumes regularity, a specific off-shell Ward interpretation and a nonzero one-particle charge. An auxiliary tensor changes the spectrum. The curvature test uses a conditional source and external projection. |
| [Do equilibrium tags select a clock?](meters/README.md) | An active intervention and a passive record are different experiments. Exact reversal symmetry defeats the passive inference, despite a nominal hot-start asymmetry. A calibrated reader can miss the long-lag ruler test. The separate order embedding uses a prior on shape. |
| [Does untagging restore the full ensemble?](records/README.md) | A bare flavor swap fails. Correcting the initial swap sign and paying the battery cost restores the accepted interference only. Direct thermal variance estimates can even turn negative on poorly mixed records. |
| [Does a plateau establish confinement?](color/README.md) | The screened channel flattens. The bare long-loop signal is inadequate. The added two-flavor comparison has the same limitation. A one-step slope is insufficient for a string tension. |
| [Can the direct causal response replace the photon?](control/README.md) | Finite-count predictions succeed while the proposed transverse work is negative. The reciprocal positive control supplies an apparatus and continuum metric. |

## Vacuum normalization

[Small-volume calculation](vacuum.py) uses the independent [prior sampler](prior/cell.py) with two flavors in the weight, 60 pure Wilson warmup sweeps, 96 fields spaced by three sweeps, a new seed and the two β values. On $3^3\times6$, the change of dimensionless free energy per coarse site relative to the pure gauge measure is $-\log\langle\det(H)^{-2}\rangle_{\rm pure}/162$. The χ measures integrate to one after shifting their centers. A different scalar measure adds a constant. [Results](vacuum.log) at β=2 are .389585±.000124 ordered and .396285±.000261 random. At β=4 they are .355807±.000145 and .371059±.000463. Effective weight counts 89.7–94.2 out of 96 do not diagnose equilibration. Start disagreement overwhelms delete-eight errors.

Independently on production fields $f=-\log Z/V_{\rm fine}$ has derivative $6(1-\langle P\rangle)$ and second derivative minus the Wilson action variance per fine site with β removed. Equilibrium concavity would bound $f(4)-f(2)$ between twice the two endpoint derivatives. At L=8 T=12 the [ordered estimates](mobile/score.log) give [.77505,1.61735] with trapezoid 1.19620, random [.79353,1.63481] with trapezoid 1.21417. These plug-in brackets are not confidence limits. Neither comparison measures a zero-temperature cosmological term. A common shift per fixed cell cancels from normalized records and weights volumes differently if allowed to fluctuate. No dynamical subtraction or universal G follows.

## Reproduction

Debian 13 x86-64, GNU g++ 14.2, Python 3.12.16 with [requirements](requirements.txt), Lean 4.19 on PATH, bash and unzip. Put both ZIPs and the checksum file in one directory. Allow several GB of disk for the full command and at least 1 GB of temporary storage.

~~~bash
sha256sum -c LAW-0187.sha256
unzip -q LAW-0187.zip
bash LAW-0187/replay.sh
bash LAW-0187/replay.sh --full
~~~

[Replay](replay.sh) verifies the manifest, protocols, Lean and Z3 runs, prior checks, figure, diagnostics and stored streams, regenerating the order, meter, determinant and thermal tests. Full mode regenerates all 16 production streams, all measurements and eight color files. The archive stores measured records and hashes in place of multi-GB intermediate links. Machine and numerical library differences can change bitwise outputs. An initial isolated meter copy missed its parent common.py. Repeating in the whole tree resolved the import. The full run started before final prose and the extra flux-bin readout. That addition reads existing records, leaves generators and primary estimators unchanged and is checked by the final clean replay.

The seven Lean files contain 55 named theorem declarations. [Main algebra](Mobile.lean) and [solver checks](guards.py) supplement the six component proofs and counterexamples. These verify finite identities, inequalities and specific implications. They do not verify the C++, Monte Carlo mixing, continuum limit or experimental applicability. The polynomial positivity example supports the analytic half-slab proof. All previous entries remain in the [cumulative ledger](../../../../docs/evidence-law-0187.md). The unresolved single-charge sector, preferred causal product frame, missing Einstein response, old transfer failures, absent scale selection, thermal and outcome problems and withdrawn tracking proposal remain on record. No manuscript changes.
