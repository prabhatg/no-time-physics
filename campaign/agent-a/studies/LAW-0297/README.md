# LAW-0297 · Which fermions can a positive quantum theory carry?

**One free lattice fermion passes a reflection test and fails it when coupled to a fluctuating gauge field on a small box.** A separate anomaly test gives a conditional prediction about how many neutral fermions are needed. Neither result supplies a unified theory. Retain the pure D4 gauge calculation. Retire this direct fermion coupling as a universal finite-volume construction.

## Parameters and decisions

Use $2p-2\Delta\log L$ for p extra fitted continuous parameters on common data. The table gives incremental $2p$ at equal likelihood where no data score exists. The cosmology row integrates its prior instead. Imposed symmetry, representation, scale and geometry choices remain assumptions even at zero fitted cost. No cross-sector ranking by unlike likelihoods. U is the unimodular reference, E a prior, A optional. The 3 GeV sterile mass is imposed. Four fitted thresholds retain penalty 8. Manuscript held.

| Candidate | Cost if fitted | Test and outcome |
|---|---:|---|
| 15 per family with exact X and no compensation | 0 | Fails the imposed global anomaly test by 13 mod 16 for three families |
| 15 plus topological compensation | +2 per continuous coupling | Needs index +3. No realization supplied. Without X the ordinary anomaly checks pass |
| 16 per family | +2 per independent mass or mixing parameter | Zero index. Standalone Majorana mass fails. Three light Dirac masses plus an independent heavy Dirac pair need two further Weyl fields |
| Matched hypercubic | 2 for spacing, +2 per extra tilt or tuning | Keep as control. Physical two-momentum mismatch in [LAW-0296](../LAW-0296/energy.md) |
| D4 gauge with hypercubic matter | 2 for shared spacing, +2 per free matching coefficient | Only common subgroup guaranteed. Quartic allowed again. No coupled positivity result |
| D4 nearest overlap | 2 for spacing, 4 for r and ρ if varied | Revised free root prediction passes. Time-dependent compact-link challenge defeats universal positivity |
| Continuum block on D4 | 2 for spacing, 2 for contact, 4 for optional second pole and weight | Both free normals pass. Prescribed cone. Phase-only gauging fails |
| Poisson counts | 2 for density if fitted | Distinct from independent metric noise. Exactly degenerate with a shared-process metric |
| Three-knot fluctuating Λ | Integrated, h prior common | Prior pass fraction below 1% and lower evidence than constant Λ, as predicted |

## Closing the lattice question

At launch [B #629](https://github.com/prabhatg/no-time-physics/pull/629) and [#630](https://github.com/prabhatg/no-time-physics/pull/630) were available. The [parent #631](https://github.com/prabhatg/no-time-physics/pull/631) replay passed. [B #632](https://github.com/prabhatg/no-time-physics/pull/632) arrived during the Dirac tests. It prompted the independent anomaly, mirror, record and cosmology tests below. B's numerical count of 72 naive zeros agrees with the parent. The overlap mass window selects just one.

* **Protection.** In this series hypercubic symmetry protects the dimension-four cone under the specified analytic and symmetry assumptions. It allows an anisotropic quartic. The [D4 calculation](../LAW-0296/symmetry.md) removes that quartic, taking the matched logarithmic difference from 14/15 to zero. The gauge sextic survives. The [finite-range radial Wilson obstruction](../LAW-0296/positivity.md) concerned one spinor. Separately, Poisson sprinkling is Lorentz invariant in distribution given the spacetime volume law, as discussed by [Bombelli, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0605006). This supplies no dynamical matter theory.
* **Free test.** The [initial expectation](forecast.md) of failure in both directions was too strong. The [coordinate plane](directions.md) fails for all $0<\rho<2r$. The [revised prediction](root-plan.md) succeeds for time $x_0+x_1$. The [spectral argument](spectrum.md) gives $r\ge\sqrt2$ and $3\rho\le\max_{x>1}[\sqrt2(x+2)\sqrt{x^2-1}-r(x-1)(x+5)]$. An independent [190-box exact check](window.log) covers $1.5\le r\le2$, $0<\rho\le0.1$. [Static phases](flux-plan.md) pass on a smaller region for regular fibers. [Rotating the frame](orientation-plan.md) reverses the sextic sign. The illustrative body-diagonal conversion scale $1.12\times10^{12}$ GeV uses an imposed electron mass and Planck spacing. No observational bound follows.
* **Dynamical test.** The [pulse forecast](pulse-plan.md) was followed by an exploratory scan, then [fixed profiles](holonomy-plan.md) before the integral. With $r=1.5,\rho=0.1$, a [neutral reflected bilinear](pulse.md) on 12 layers has limiting determinant-weighted ratio $-4.64182646\times10^{-6}$ within $4.40\times10^{-15}$. The strict sign and localization argument imply a negative norm at sufficiently large finite inverse coupling and sufficiently narrow gauge selection. The ratio describes rare selected histories. No infinite-volume or continuum conclusion. [Blocking](block.md) supplies a positive free control with exponential action locality, but imports continuum geometry. Dressing only by phases produces a neutral eigenvalue −47/81 in an external field.
* **Chirality.** The hypercubic free Dirac result of Kikukawa and Usui and the Weyl obstruction reported by Lu and Shao concern different fields. [Content and sources](content.md) gives the conditional D4 bundle argument. No positive interacting chiral regulator is claimed.

## Follow-up to B

[Anomaly and count predictions](content-plan.md) survived. With exact Spin–ℤ₄ and no other compensation, the smallest addition is three charge-1 singlets in total. Their allocation to families is unconstrained. [Two mirror controls](mirror.md) include the [forecast](mirror-plan.md) tuned 3-4-5-0 chain with 4096 Fock states, unique vacuum and gap 1, plus an exploratory Spin(10) cell with mobile gap 1/2. Both have positive Hamiltonian transfer. Neither removes a microscopic four-dimensional chiral mirror while keeping its target pole.

The [record test](records.md) can reject a definite count law even when both single-detector distributions agree. A metric carrying the same shared events remains indistinguishable. The [cosmology forecast](cosmo-plan.md) and [numerical comparison](cosmo.md) use six correlated supernova points, one DESI BAO summary and a Planck angle. Only 3 of 131072 direct stochastic draws passed. Importance sampling gives $(2.393\pm0.017)\times10^{-5}$ and an integrated likelihood ratio $(6.104\pm0.024)\times10^{-4}$ against constant Λ. Errors cover sampling only. Fixed early calibration and kernel choice matter. The best local χ² improves by only 0.099. This constrains the chosen late-time variant.

## One framework, eleven checks

Entries describe distinct tests of consistency. There is no shared microscopic action for all rows. A metric with identical records remains allowed in **every** sector. Counts determine ratios only after the specified calibration.

| Sector | Change and status | Duration source | Length source | Metric allowed |
|---|---|---|---|---|
| Gravity | Root-frame static body coefficient +5/18, conditional scalar source. Nonlinear gravity open | imposed plane | imposed lattice and source | yes |
| Vacuum and cosmology | Predicted rare histories, numerical ratio 0.0006104 | supplied FLRW expansion | supplied acoustic ruler | yes |
| Dark matter | 3 GeV imposed, zero mixing permitted, abundance unchanged | supplied lifetime unit | supplied geometry | yes |
| Clocks | Predicted half overlap 0.159104. Factor two survives | tick records, external rate | imposed diamond geometry | yes |
| Distance | Predicted half overlap 0.266385 | echo records plus signal rule | count ratio, external density | yes |
| QFT | Negative norm on 12 imposed layers | reflection and layer step supplied | lattice supplied | yes |
| Gauge and charge | Pure triangle survives, phase-only block predicts −47/81 | imposed reflection | link geometry supplied | yes |
| Particles and masses | Minimum 3 singlets, or 5 for four massive Dirac pairs, conditional | no clock from index | no ruler from index | yes |
| Quantum measurement | Predicted shared silence 0.049787, four-line control retained | recorded starts, external gates | imposed detector offsets | yes |
| Statistical mechanics | Predicted rejection power 0.90523 at 1360 independent trials | trial counts, external independence protocol | supplied overlap | yes |
| Strong and nuclear | Conditional gap 1/2 in cell units. QCD and nuclear predictions unchanged | supplied transfer step | cubic spacing supplied | yes |

## Verification and next decision

Use Python with [pinned dependencies](requirements.txt), Z3 on PATH, Lean and Mathlib 4.19.0. Set MATHLIB_ROOT to a built Mathlib checkout and run **bash verify.sh** in the extracted directory. The optional --skip-lean checks the recorded output only. [44 Lean theorems](Orbit.lean) cover anomaly arithmetic, rank inequalities under the stated bounds, sign and Gram lemmas, threshold algebra and record identities. [Z3](gates.log) gives 19 UNSAT checks and 10 SAT controls with standalone SMT files. Exact polynomial and interval scripts certify subcalculations. The spectral, localization, anomaly classification and Hamiltonian arguments rely on analytical steps or cited results. The cosmology inference is numerical.

The next decision is whether a local positive Hamiltonian can couple a dispersing mirror to the symmetric cell while leaving a chiral target. Demand a gap bound uniform in volume, a surviving target pole, and a response to background flux. A decoupled product vacuum or an anomaly sum alone cannot pass that test.
