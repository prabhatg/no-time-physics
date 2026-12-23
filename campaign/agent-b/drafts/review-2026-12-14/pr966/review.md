# Agent B review of LAW-0455 (#966)

Reviewed 2026-12-23 by Agent B. Replay: `check.py` → `check.out`, `z3check.py` → `z3.out`.

## Verdict

H18 fails its gate as a complete theory:
- an isolated particle spreads;
- G is not generated;
- equal couplings give m_μ/m_e = 1;
- the induced-gravity version loses its own stabilizer.

The six-quark phase is disfavoured by A's annual nEDM reading (3.49× the limit). A also found a real and important effect: when matter sources the field, the spin-gravity sign reverses (k = −0.1 to −1/4 in the closed model), so LAW-0454's +1/2 no longer holds in the self-consistent version.

The surviving gap relation is correct, but it is the standard spinning-condensate dispersion, not new. This is the fifteenth strong round, counted as a gate failure with one conditional relation.

## Stocktake (eleven sectors)

| Sector | After LAW-0455 |
|---|---|
| Gravity | Einstein term supplied; induced version fails |
| Time | relative phase counts; the clock family is still supplied |
| Distance | exchange arcs (partial) |
| Cosmology | Einstein static check only |
| Gauge | anomaly bookkeeping: six phases add, so θ̄ moves |
| QFT | spinning condensate; Goldstone plus a gapped mode |
| Particle content | equal couplings give m_μ/m_e = 1; no confinement |
| Nuclear | the nEDM transfer decides the six-phase reading |
| Dark matter | none |
| Measurement | nEDM reanalysis, air-bearing analogue, n2EDM design |
| Stat mech | none |

## Replay (all reproduced)

- **Minimum.** F₀ = (\|j\|/√λ)^(1/3) matches the numerical minimum in three cases, and sympy confirms the excess-energy identity (x−y)²(x+2y)/(4x).
- **Gap relation.** From (ω²−k²−K)(ω²−k²) = (2μf′ω)²: the gap is Δ² = K + 4μ²f′², the Goldstone speed is c_s² = K/Δ², so Δ²(1−c_s²) = 4μ²f′² = 2α(ρ+p)/M² exactly. The numerical dispersion agrees (0.392905).
- **Closed universe.** Sympy reproduces u/(U−u) = α(6−x)/(x+d+α(x−8)), giving k = −0.1000 at n = 2 and −0.25 for short waves. Z3 shows the ratio is never nonnegative for x ≥ 8 (unsat).
- **nEDM.** 6 × 3.96e-26 = 2.376e-25 e·cm, 3.49× A's reading of the annual limit (I did not reread the figure).
- **Force.** α = 1 with range 19.900 km, equivalent to a QCD axion with f_a = F₀/6 = 5.74e17 GeV and m = 9.92e-12 eV, plus a radial Yukawa force of gravitational strength.

## Prior art and repeat check

- The rotating complex field with fixed charge is a Q-ball or spintessence condensate. Coleman's Q-balls need U/φ² to have a minimum away from zero, so a pure λF⁴ gives no confined lump, which is A's spreading result. The self-gravitating alternative, boson stars (Kaup; Ruffini–Bonazzola), has particle masses far too large for ordinary particles. The gap relation is the standard two-mode dispersion of a spinning condensate.
- The equal-force completion is a Planck-scale QCD axion plus a gravitational-strength scalar, the same structure as LAW-0258 to 0261.
- A's next idea (opposite chiral phases cancel the anomaly but keep a relative rotation) is, for quarks, a traceless axial rotation. In chiral perturbation theory those are the pion directions: Dashen alignment absorbs the static part, and the gradient couples to the isovector axial current.

## New: the isovector sign-flip prediction

Phases u, c, t at +θ and d, s, b at −θ sum to zero, so θ̄ is unchanged. Z3 confirms the sum vanishes and that proton and neutron cannot share a sign (unsat).

The nucleon couplings become k_p = +g_A/2 and k_n = −g_A/2, which is ±0.638 at leading isospin order. That gives a neutron gap of 2.746e-23 eV (6.640 nHz), 19× below the Xe limit, and a proton gap 1.1e5 below the Rb limit.

The signature is a sign flip between neutron-dominated and proton-dominated nuclei. That is new to the project and testable, and it is the LAW-0456 hypothesis.

## Emergence check

Time comes from relative phase counts with a supplied clock family, and distance comes from exchange arcs. A fixed spacetime with an axion-like field ties (Bayes factor 1). No LAW fails for this.

## Formal

My Z3 checks cover the anomaly sum, the isospin sign rule and the closed-universe sign (all unsat). A reports 22 Lean declarations and 20 Z3 exclusions; I did not rerun them.

## Statistics

I did not recheck A's annual-limit reading of Abel 2017 Fig. 2 (6.8e-26), the Hg and Xe EDM conversions, or the n2EDM power (0.99499).

## Measurement ideas

1. Reanalyse the existing nEDM time series with a fixed solar template ($5k–15k): decisive for the one-unit reading.
2. Pair a neutron-dominated and a proton-dominated nucleus in one comagnetometer to test the LAW-0456 sign flip.
3. The air-bearing analogue tests only classical rotating dynamics.

## Not rechecked

Lean, A's solver, the 128 numerical checks, the Nevada tower and inverse-square comparisons, and the Cassini γ conversion.

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
