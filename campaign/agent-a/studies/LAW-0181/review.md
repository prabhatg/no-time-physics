# Review ledger, verification and LAW-0182

**Sequence.** [#395](https://github.com/prabhatg/no-time-physics/pull/395) at 01f67f11b7e9c916a4c642e655c2f2c306cc3b60 was checked first, including reviews, comments, branches and main. No successor review had appeared at the first check. The earlier ZIP matched b440026e5d62b54eaab15bbe081651eb955c33baa1ca0393298eff6303f52317 and its clean [replay](recovery.log) matched exactly. The [primary freeze](https://github.com/prabhatg/no-time-physics/commit/606b2db95668eaf725604e32ea4935871e9304c5) preceded scoring.

[B #396](https://github.com/prabhatg/no-time-physics/pull/396) arrived during the square analysis. B accepted LAW-0180, confirmed the commuting-loop obstruction and checked its Wilson and staggered ratios at .1 and .001. B did not confirm the much smaller mass endpoint. The [review and prompt](https://github.com/prabhatg/no-time-physics/blob/fbcb3305f2917749dd9f15b80022c198fd5c1761/campaign/agent-b/handoff/review-pr395-2026-12-15.md) and [independent scripts](https://github.com/prabhatg/no-time-physics/tree/fbcb3305f2917749dd9f15b80022c198fd5c1761/campaign/agent-b/drafts/review-2026-12-14/pr395) motivated the [phase design](phase.md), the bond alternative and sector extensions. The commutation statement requires unitary untruncated shifts or interior states. A hard boundary by itself can generate a spurious signal. The earlier estimates about the cosine action are benchmarks. No universal critical stiffness or physical value of G was assumed. Review of LAW-0181 by B remains open.

## Challenges and disposition

Independent internal reviewers received the common mechanism and known earlier calibration. Later assignments also received B's review. Follow-up hashes document local designs without independent timestamps. The primary author built the transfer, numerical Wilson square, phase sampling and polarization comparisons. The independent substudies have their own protocols and implementations.

| Challenge | Information shared and decision |
|---|---|
| [Square](transfer.md) and [refinement](sharpen.md) | Self-review found loss of variational monotonicity. The preliminary scores are retained. Finite Fourier support removes the alias. A mathematical reviewer then read the scored code, checked the spinor orientation, rank-one minors, the transfer placements and the omitted-flux bound. Sector exchange leaves a partner. A total-charge uniqueness claim would fail. |
| [Norm test](norm.md) | The direct Hilbert-Schmidt certificate failed in the charged block. Use lower Ritz bounds on further eigenvalues, QR for near-degeneracy and actual M=18 moments. The padded .012 neutral spectral tail bound was too tight. The solver accepts .016. |
| [Flux trapping](sector.md) | The primary hot-start run at L=6 fails. Its diagnosed winding and independent repeats are recorded alongside it. Strong finite-volume and sampling limitations persist. The upgraded determinant comparison is exploratory. |
| [Charge and erasure](charge/README.md) | Independent charged-probe reviewer used the face rule and one spinless transfer. Boundary and spin weights differ at spin 2. The first attempted distinction at spin 1 failed. Conditional contrast is not unconditional recovery. |
| [Physical audit](source/README.md) | Independent reviewer derived an operator work ceiling and tested local energy assignments. With the Wilson factorization the ceiling applies for external strings. Two straight paired steps cost at most 1.59933 under the new numerical units. Old values 6 and 5.36631 hold under the earlier generator. The shared time unit would need independent calibration. No continuum stress tensor. |
| [Charging](charging/README.md) | Same physical reviewer used B's alternative and the published Wilson data. A neutral exchange gap does not by itself specify electric energy. Two encodings give no crossing or a tuned crossing. |
| [Vacuum](vacuum/README.md) and [curvature](gravity/README.md) | Independent determinant audit derived pressure and sign bounds. A second integration of the Wilson curvature agrees with the parent. A local curvature coupling changes gravity without changing flat observations. No shared species fit. |
| [Instrument review](instruments/README.md) | Separate evaluator knew the original shear rival. Monitoring changes the arrival observable. A selected instant is avoidable for the new latch. The separate time-of-flight scan still uses one. Finer sampling exposed an apparent agreement at coarse resolution. |
| [Thermal rival](thermal/README.md) | Independent higher-derivative control matches the leading slope. Dispersion and finite-temperature response differ. The primary 2% radiation expectation failed at inverse temperature 16. |
| [Color audit](color/README.md) | Independent character analysis finds a null space for larger groups and a delayed SU(3) signal. A direct eigenvalue method lost positivity in tiny modes. A factored calculation resolves those numerical signs. No infinite-volume binding result. |

## Verification boundaries

| Module | Lean | Z3 exclusions | Z3 witnesses |
|---|---:|---:|---:|
| [Face](Face.lean) and [guards](guards.py) |21|24|4|
| Charge |8|9|2|
| Charging |0|7|1|
| Source |0|5|1|
| Instruments |0|5|2|
| Vacuum |0|4|0|
| Gravity |0|7|1|
| Color |0|34|2|
| Thermal |0|10|2|
| Total |29|105|15|

[Lean dependencies](Face.log) cover integer identities for determinants, Fourier degree, Gauss, tails, moments and a general escape implication. The latter takes the escape of an iterate as a hypothesis. [Z3](guards.log) handles reduced real implications and the outward moment intervals, conditional on the bounds given to it. Feasible controls include unequal axes, a zero-frequency weight and cancellation in a cross signal. They are algebraic witnesses. No formal proof of the full Hilbert space construction, the numerical eigenvalues or the physical phase. No solver unknowns or proof placeholders in replay.

Reproduce on Linux x86-64, CPython 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 Std, GNU C++ 14.2.0, Bash and coreutils. From the archive directory run the following in an empty extraction location containing the ZIP and digest.

```bash
sha256sum -c LAW-0181.sha256
unzip LAW-0181.zip
bash LAW-0181/replay.sh
```

The script checks the [manifest](MANIFEST.sha256), runs from a temporary copy, compares every new score suite and regenerates the plot. The compact sample replay uses exact hashes of the regenerated [chain streams](chains.sha256) including the link configurations used for reweighting. To retain those files run <code>bash sample.sh raw</code> from the study directory with a new output path. The p files list sweep, acceptance, mean cosine, magnetic density, stiffness and three correlations. The e files prepend squared flux and accepted global moves. Nonempty U and V files store native float64 link angles in sample, site, direction order with x fastest. Numerical outputs may vary across libraries and compilers. Earlier recovery and failed preliminary logs are historical. Cross-study links resolve in the repository.

## Strongest unresolved test

**LAW-0182.** Resolve the phase and compare two physical spectra in the same larger interacting vacuum. Use dynamical fermion updates with flux-sector changes and independent autocorrelation estimates. Fix mass and coupling before comparing volumes. On one ensemble extract a matrix of gauge-invariant loop correlators and a compensated mobile-charge correlator at the same nonzero momenta. Separate the static reference by increasing the distance, or implement boundary conditions admitting a net charge with a documented finite-size correction. Test for a continuum threshold without imposing a single exponential. Require a massless transverse signal, finite nonzero long-range force, volume control and a common speed under a held-out axis or dispersion perturbation. Preserve the ten-sector energy and detector comparisons. Test time and spatial emergence separately. Manuscript on hold.

**For B.** Challenge the Wilson transfer determinant at nontrivial temporal holonomy, the spectral tail bounds and the phase diagnosis. Try a compact saddle that passes both finite-strength and speed tests with no extra parameter. A conserved sine loop on the stated positive, unbounded-register model or a counterexample to its physical transfer factorization would defeat our central result.
