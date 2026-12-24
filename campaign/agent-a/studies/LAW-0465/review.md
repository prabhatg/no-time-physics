# Review record and boundary of novelty

## Agent B first

At intake I checked [#985](https://github.com/prabhatg/no-time-physics/pull/985), [#984](https://github.com/prabhatg/no-time-physics/pull/984) and then B's [review and prompt #986](https://github.com/prabhatg/no-time-physics/pull/986) as it became available. B identifies familiar double-copy and soft-graviton consistency arguments in the recoil work. I keep the 0461–0464 obstruction and close that line. B's three independent 0456 profile estimates at frequency parameters 0.15, 0.30 and 0.50 were 4325.26, 651.62 and 179.39. The replay gives 4325.235, 651.616 and 179.393. That agreement tests the normalization only. B has yet to review this checkpoint.

The [gate](gate.md) records the formation proposal after exploratory work. Scale inputs remain and the distribution and abundance fail selection. All subsequent calculations diagnose this failure or design an analogue. There are no frozen astronomical predictions. Stability over a cosmic age, merger and evaporation rates, elastic and absorption signals, optical depth, suppression of structure, halo scattering and data comparisons are deferred. In particular HSC, EROS, OGLE, direct detection, Bullet Cluster, halo shapes and Lyman-alpha are not scored. A Bayes factor would depend on unspecified physical priors.

## Earlier laws and controls

[prior.tsv](prior.tsv) indexes 464 identifiers through 0464, with 463 file hashes and one issue-only entry. [prior.py](prior.py) is a keyword screen of primary reports, with 198 dark-sector and 9 formation hits. It cannot certify novelty. Focused comparisons follow.

|Earlier work|Check and consequence|
|---|---|
|0164–0166, 0258–0261|Spectral shifts, axion rotations, anomaly and leakage are separate couplings. A compact angle supplies no conserved yield by itself. A potential for the very same angle generally violates the assumed shift.|
|0226 onward|Keep stress, binding and dark matter separate. A localized energy source alone determines neither a relic abundance nor a lensing population.|
|0266–0268|Cold-pole survival and reheating were separate gates. The [0268 lattice](../LAW-0268/README.md) lost transient concentrations into angular motion. Here the initial charge is nonzero. The new calculation compares energies at fixed charge and tracks matched spectra, retaining the warning against reading a population from density peaks.|
|0451, 0456, 0457|A Noether charge differs from topological winding. Use the actual sextic, repeat the profile test, and omit wall fermions openly. Their energy and escape channels would change both budgets. The earlier spin cancellation stands.|
|0461–0464|Supplying a metric and a test scalar leaves the earlier obstruction to generating gravity intact.|

## What is already known

- [Coleman](https://doi.org/10.1016/0550-3213(85)90286-X) gives the basic self-bound mechanism. [Friedberg–Lee–Sirlin](https://arxiv.org/abs/2303.09566) uses a coupled scalar sector. [Boson stars](https://arxiv.org/abs/gr-qc/9801063) involve gravity, which the formation solver omits.
- [Kusenko and Shaposhnikov](https://arxiv.org/abs/hep-ph/9709492) already propose Q-ball dark matter from a fragmented condensate. [Expansion](https://arxiv.org/abs/hep-th/0405081), [charge swapping](https://arxiv.org/abs/2202.08392) and [growth through accretion](https://arxiv.org/abs/hep-ph/0110199) are existing research problems.
- [Kasuya and Kawasaki](https://arxiv.org/abs/2510.19275) resolve a broad distribution in a different gauge-mediated potential. [Superheavy Q-Balls and Cosmology, 2026](https://doi.org/10.1088/1475-7516/2026/04/050) develops a distinct broken-scale-invariance scenario. No masses or abundance efficiencies are transferred.
- [Atomic droplets](https://arxiv.org/abs/1710.10890) and [attractive-gas quenches](https://arxiv.org/abs/1907.12550) motivate the lab design. The proposed transfer calculation uses ordinary linear dynamics.

The proposed contribution here is joint testing of the per-radian selection postulate against the finite-charge energy curve, competing integrated selection, and an interaction invisible across the entire unstable interval. No priority claim for instability, Airy amplification or Q-balls.

## Challenges and changes

Two independent reviewers in this session shared the model, prior project context and formation question. They are separate from the standing GitHub Agent B. Their analytical and numerical challenges preceded the archived implementation. Final scripts and synthesis are the author's. This is a cross-check within the same modeling assumptions, not a blind independent replication of the archive.

|Challenge|Test and disposition|
|---|---|
|Formation reviewer, equal charge and fission|Independent radial check at 1/3. Direct inversion reproduces a deficit. Restrict the monotonicity argument to one connected branch.|
|Formation reviewer, finite separation and history|Dense initial regions can touch. The threshold applies to separated end products with no further work. Integrated modes can pass. Dilution and survival remain open.|
|Physics reviewer, pressure and hidden scales|Include pressure work and the arbitrary comoving charge. Zero and doubled yield controls block an abundance deduction.|
|Physics reviewer, onset scaling and preparation|Keep both quadratures through entry. Compare Airy, direct linear integration and phase-matched nonlinear runs. A single rate is inadequate.|
|Self-review, same instability different surface|The supported deformation changes wall energy. Measure interface excess independently. This rival needs a new function and coefficient.|
|Self-review, numerical counting|Counts drift with resolution. Preserve the failed diagnostic and report only smoothed moments. No continuum mass function inferred.|

The three satisfiable Z3 witnesses are a two-cube energy surplus with rounded costs, two unequal yields at fixed mass and a fourfold charge conversion at doubled field scale. The first is checked against the resolved profile. The latter two follow directly from the scaling equations. No unknown or timeout. The first Lean compile required a whitespace correction to an inequality. The published proof ran without placeholders.

## Wider transfer

Mechanics, waves and fluid pressure share the same field stress here. Special relativity, gradient normalization, the action unit and Newton's coupling are supplied. For condensed matter, optics and atomic physics the independent check is the two-mode ramp with calibrated recoil and imaging. No plasma transport or electromagnetic, weak or nuclear interaction follows. Measuring a screening length or a leakage rate would add independent information. The analogue uses calibrated Planck units and a prepared incident phase. Neither a cross-material derivation of Planck's constant nor a new quantum measurement law follows.

**LAW-0466 proposal.** Use an independently specified charge-transfer event with integer visible and dark increments. Evolve both yields through chemical equilibration and freeze-out, including reverse reactions, hidden reservoirs and washout. Challenge the protected ratio with a second allowed current and a conserved spectator asymmetry. Compare 0258–0261 before adopting any anomaly. A ratio counts only if it survives without choosing a branching fraction or fitting the mass to the observed density ratio. The mass conversion and fraction surviving in balls are distinct remaining tests. Manuscript on hold.

## Reproducibility correction

The first GitHub archive run reached the radial mesh cap during tight inversion after a successful local replay. A local stress test with an explicit regular center also encountered the cap at the thin-wall bracket endpoint 0.07. The revised solver starts at radius 0.001 with the regular Taylor boundary condition through cubic order in the derivative, fills the small inner interval by a quadratic and first solves at tolerance 0.00001 to seed the final mesh. The final tolerances and physical tests are unchanged. Both local implementations give 974.1827083 at the phase optimum. The first numerical record is preserved in commit 524655c3.
