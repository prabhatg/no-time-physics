# LAW-0247 · Does a smooth inflation exit prepare the gravity scalar?

**A smooth exit can suppress the initial wave. It does not by itself restore the 5.43 meV dark-matter fit.** Both of Agent B's tables reproduce. In the extended reference case the bath still shares the energy with vacuum and dust as it cools through the electroweak crossover. The projected late density is 31% of target.

[Preparation and statistics](preparation.md) · [Thermal proof](pressure.md) · [Eleven sectors and measurements](joint.md) · [Review ledger](audit.md) · [Next test](next.md)

![Numerical comparison of cooling histories](figure.svg)

## Two different tests of the same action

Take metric gravity with R+R²/(6m²) and universal minimal coupling. The same trace of stress drives the gravitational scalar during conversion, cooling and the crossover. Its weak force strength is 1/3. The particle content, plasma pressure and history are inputs. This is a test of a candidate common framework.

1. **Hot rest start.** At the lighter mass the whole projected 140 GeV disk C≤1.1 has incoming norm A<3.161 at 170 GeV. For all q_c between −5000 and 5000 at each of five renormalization scales, zero displacement and velocity at 10 TeV give A>5 in the specified matched family. The two sets cannot intersect. For both central masses the entire cold disk reaches the earlier barrier. These are Arb certificates with analytic transport and Lean algebra. The arbitrary displacement version uses the central histories.
2. **Never light.** A smooth launch out of de Sitter can avoid a large initial oscillation. With H_inf/m=.1, width 2 and Γ/H_inf=.3 the vacuum plus dust energy at 170 GeV is still .713 times the bath. Comoving entropy grows by a further 64%. Among 1,071 exploratory exits at fixed mass, four lie within 1% of target. The best point shifts to 1.177 under a different high-temperature join. No physical prior selects these points.
3. **Mass and force.** An isolated, fully reheated crossover with negligible incoming wave still fits 5.43157 meV and 36.33 μm. Five examples with explicit reheating refit to 4.870–5.235 meV and 37.70–40.52 μm. One other example has no crossing on the 3–7 meV grid. These are numerical and depend on the assumed continuation.
4. **Independent thermal test.** For f=(ρ−3P)/T⁴ the contrast f(700 GeV)−1.46 f(2000 GeV) lies below .004 throughout the continuous running model. Six fitted histories allowed by the marginal errors give above .021. Even [strict monotonicity](shape/README.md) does not eliminate the rivals. Higher-order and correlated matching errors are still open.
5. **Perturbations and records.** A [light trigger field](inflation/README.md) shifting an identical release predicts f_NL=.0146 and zero cold isocurvature from timing alone, with no natural trigger coupling yet. [Finite ranging](arms/README.md) limits aliases under explicit hypotheses, with a prohibitive physical record budget. Absolute time and distance are supplied. An equal-record fundamental metric remains possible.

The [linear bound](linear/switch.md), [Gaussian challenge](exit/README.md) and [portal alternative](portal/README.md) distinguish mathematically smooth inputs from a successful microscopic preparation. No observed new force, particle or unified theory is claimed. The manuscript stays on hold.

## Replay

Use Python 3.12.16 on Linux with [pinned dependencies](requirements.txt). In the extracted study run `bash replay.sh --skip-lean` for Python, Z3, Arb, data and hash checks. For the full run set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout and use `bash replay.sh` with Lean 4.19.0. The replay uses concurrent processes, including five workers on the interval cover. [Manifest](MANIFEST.sha256) includes both the earlier review scripts and the new independent tests. No network is needed for computation. Historical links use the repository checkout.
