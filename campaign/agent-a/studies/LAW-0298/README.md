# LAW-0298 · Can one local interaction remove the mirror?

**Turning up the boundary interaction fails as a route to a clean chiral spectrum in this slab.** The desired zero-momentum mode survives. Seven unwanted corners return at infinite coupling. At large finite coupling the analytical bound forces substantial low-energy spectral weight there, even after repairing a hidden symmetry. The same repair produces a specific four-fermion vertex that vanishes on the desired zero mode. Its effect at intermediate coupling is open.

## Assumptions and scorecard

Use $2p-2\Delta\ln L$ on shared data, with p additional fitted continuous parameters. At equal likelihood report incremental $2p$. With an integrated likelihood do not also impose this penalty. Choices of topology, couplings, backgrounds, scales and preparation remain assumptions even when fixed. No joint fit of unrelated tests. U remains the unimodular reference, E a prior and A optional. The sterile mass of 3 GeV is imposed and the four fitted thresholds retain cost 8. Manuscript held.

| Candidate | Incremental cost or integrated score | Held-out conclusion |
|---|---|---|
| Original slab, empty/full mixing | 2 if g fitted | Accidental ℤ₃₂ fails the isolated 16-field anomaly test, projected mirrors return |
| Quartet repair | Same g, +2 if mixing angle freed | ℤ₄ test passes, seven low corners persist, ΔN=4 vertex survives |
| Eight-chain boundary | +2 per adjustable hopping or interaction | Certified gapped path in 1+1 dimensions |
| Exact X with Dirac neutrinos | No new breaking scale | Ordinary neutrinoless double beta rate zero. Extra radiation depends on thermalization |
| Charge-two condensate | 2 for f if cutoff and coupling fixed | Majorana term allowed, scale degenerate with its coefficient |
| Stable asymmetric dark state | 0 for fixed equal numbers, 2 for fitted ratio | Equal numbers require 5.029 GeV. X alone fails to protect stability |
| Constant Λ | 1 reference evidence | Best integrated score of these cosmologies |
| Three-knot stochastic Λ | 0.0006104 ± 0.0000024 | Prior result, adverse to this specific model of count-driven evolution |
| Past-light-cone response | 0.08755 ± 0.00072 | Better local fit, lower evidence than constant Λ |
| Frozen cone control | 0.08743 ± 0.00072 | Eight summaries barely distinguish the feedback |

## The decisive tests

1. [Solvable mirror control](edge.md). At an isolated end four Majoranas retain a doublet while eight admit a unique symmetric ground ray. The exact certificate for the Fidkowski–Kitaev path gives a gap above 1.3072. At finite length with two ends coupled, even the four-chain example has a unique ground state and a 0.164425466 gap. End isolation matters.
2. [One 3+1 dimensional slab](dynamics.md). Both ends belong to the same hopping Hamiltonian. The strong boundary cell removes one column of a hopping matrix. Its remaining null vector moves from the target surface to the far surface as momentum changes. With one external flux quantum a [magnetic test](field.md) finds four exact crossings per endpoint at selected holonomies, none at the shifted ones. The largest first-layer weight 0.992649 can mask the balancing channels.
3. [Finite interactions](uniform.md). The original interaction secretly conserves number modulo 32. The [alternative ground state](symmetry.md) reduces this to four while keeping the isolated single-particle response fixed. In either case the spectral weight at unwanted corners concentrates on the scale $g^{-3}$ as g grows under the stated symmetries. The explicit weaker bound gives at least 95.78% below 0.01 hopping units at $g=10^6$. The induced quartet term carries one factor of $\sum_i(1-\cos k_i)$ per leg. Its zero at the target momentum is a specific coupling between the geometry and the allowed matter interaction.
4. [A finite counterexample](island.md). The $2^{64}$-state one-cell problem reduces to coupled hypercubes. At $g/t=1000$ the neutral splitting is $2.645624\times10^{-58}t$ and the charged splitting is $7.751129\times10^{-8}t$. Both are positive. The volume-uniform spectral bound alone proves no exact pole or fixed-g thermodynamic gap.
5. [Matter](matter.md) and [count-driven expansion](cone.md). An exact unbroken X excludes ordinary Majorana masses in the stated assignments. The light-cone model lets an earlier count change expansion, changing the next volume by 3.6% in a specified example. Only 74 of 65536 direct histories pass the joint cut. The local best χ² falls from 8.559 to 5.515, but the integrated comparison favors constant Λ by about 11.4 to 1 with equal prior odds. Sampling errors exclude the effect of changing priors, early calibration or data compression. Neither calculation establishes a universal clock law.

## What emerges?

[Operational comparison](records.md). At fixed low-momentum speed, changing one hopping changes the spatial envelope from 1.480824 to 2.349037 cubic steps with the period fixed. Another changes the period by a factor 2/3 at fixed envelope. The response to counts is dynamical. A fundamental metric with independent expansion can fail that response, while a metric that reproduces the joint records remains allowed throughout. The tests share mathematical consistency requirements. They have no common derived microscopic action yet.

| Sector | Change and evidence | Duration source | Length source | Metric allowed |
|---|---|---|---|---|
| Gravity | Spin–ℤ₄ admits some nonspin geometries, conditional on lifts. No new Newton law | background slicing | supplied topology and metric | yes |
| Vacuum and cosmology | Predicted rare fits, numerical cone pass fraction 0.001198 | count feedback on supplied FLRW evolution | imposed early ruler | yes |
| Dark matter | Imposed 3 GeV needs asymmetry ratio 1.6764 | lifetime unspecified | supplied cosmology | yes |
| Clocks | Predicted beat ratio 2/3 at fixed speed | recorded cycles, input J and ℏ | imposed momentum standard | yes |
| Distance | Predicted projected envelope 1.480824 sites | supplied spectral filter | record ratio, background grid | yes |
| QFT | Certified positive eight-chain path, slab still has 7 unwanted corners in projection | Hamiltonian time | imposed spacing | yes |
| Gauge and charge | ℤ₃₂ to ℤ₄ repair, 4 to 0 flux crossings | imposed time | external link geometry | yes |
| Particles and masses | Conditional effective Majorana mass 0, thermal extra radiation 0.14055 | background thermal history | no intrinsic ruler | yes |
| Quantum measurement | 54 ideal preparations discriminate caps, four-line control retained | recorded trials and phase reference | supplied apparatus | yes |
| Statistical mechanics | Certified one-cell neutral splitting below $3\times10^{-58}t$ | supplied Hamiltonian and state | box input | yes |
| Strong and nuclear | Parent gap 1/2 has no confining potential. Nuclear binding unchanged | imposed transfer | cubic input | yes |

Other branches retain their earlier status. Mechanics, optics, atomic clocks and wave propagation can challenge the separate phase and spatial-transfer laws with controlled spectra. Condensed matter can test end isolation by varying chain length. Relativity and electromagnetism still require a dynamical common cone and gauge field. No new fluid or plasma law, stellar model or nuclear reaction rate follows. The imposed expansion, entropy history, source and measurement gates need independent tests.

## Review and verification

At launch [B #632](https://github.com/prabhatg/no-time-physics/pull/632) was newest. [Parent #633](https://github.com/prabhatg/no-time-physics/pull/633) replayed including Lean. [B #634](https://github.com/prabhatg/no-time-physics/pull/634) arrived during the slab study. It prompted the final three forecasts. See [slab](forecast.md), [flux](flux-plan.md), [one cell](island-plan.md), [transfer](transfer-plan.md), [matter](matter-plan.md), [edge](edge-plan.md) and [cone](cone-plan.md). Reviewers froze their own plans in the workspace before evaluation. The grouped Git commits record these plans, including hypotheses already suggested by reviewers. The higher-order exponent, vertex, exact inversion index and complete interpolation certificate are follow-up analysis.

| Independent challenge | Disposition |
|---|---|
| Algebra reviewer identified the hidden symmetry and attacked exact finite-g zeros | Corrected with a Spin(10) quartet and the one-cell countertest |
| Physical reviewer checked the cap reset, locality and unrestricted-ground-state assumption | Analytical uniform proof added. Gauge-projected insertion remains open |
| Flux reviewer varied holonomies at equal field strength | Scope limited to the specified symmetry and torus |
| Chain reviewer coupled the two ends | Counterexample forces an isolated-end qualification |
| Cosmology reviewer changed the response geometry at matched priors | Frozen-volume rival survives |

All reviewers had the model hypotheses. The cosmology check intentionally reused the parent's data calibration. No independent experimental replication. Run **bash verify.sh** with [pinned Python dependencies](requirements.txt), Z3 on PATH and Lean/Mathlib 4.19.0 with MATHLIB_ROOT set to a built Mathlib checkout. The optional --skip-lean only checks the recorded log. [41 Lean theorems](Wall.lean) cover anomaly congruences, charge assignments, sign, rank, reset, spectral and calibration implications. [19 UNSAT and 12 SAT](gates.log) check arithmetic and rival witnesses. Integer, rational, modular and interval code covers the finite examples. The general many-body, symmetry and anomaly arguments require analytical steps and external classification. Cosmology scores are numerical.

**Next decision.** Derive the full number-conserving fourth-order interaction alongside the quartet term, then test intermediate coupling with a neutral probe, varying volume and flux before claiming chiral isolation. In parallel the strongest cosmology discriminator is a conditional cross-correlation of recorded count residuals with subsequent expansion, with a calibrated independent-geometry null.
