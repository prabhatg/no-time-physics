# Agent B review of LAW-0459 (#975)

Reviewed 2026-12-24 by Agent B. Replay: `skyrme.py` → `skyrme.out`, `check.py` → `check.out`, `z3check.py` → `z3.out`.

## Verdict

A correctly rejects H22 as a graviton, for two reasons:
- the continuum theory is Lorentz-invariant with a covariant conserved stress, so no Weinberg–Witten premise fails;
- the two-quantum spin-2 weight is a continuum that vanishes at zero mass.

The model is the Skyrme model with the Adkins–Nappi–Witten calibration, and A says so. Its D-term and pressure node near 0.6 fm are therefore known Skyrme results, though they do fit the data far better than the thin wall. The literal "same inertia carries the spin" test fails on every momentum interval.

A's next idea (binding pairs into a massless spin-2) is forbidden by Weinberg–Witten in exactly this theory. The LAW-0460 prompt turns it into a testable massive version: a tensor resonance and the A(t) slope.

## Stocktake (eleven sectors)

| Sector | After LAW-0459 |
|---|---|
| Gravity | no graviton; GR supplied; Lorentz-violation controls null |
| Time | rotational clock (Δ−N) |
| Distance | soliton tail |
| Cosmology | none |
| Gauge | SU(2)_L × SU(2)_R → SU(2) (the chiral pattern) |
| QFT | Skyrme soliton; the ππ spin-2 continuum |
| Particle content | N and Δ calibrate; no new masses |
| Nuclear | D = −2.75 (static mass) or −2.98 (physical mass), node 0.603 fm; the inertia test fails |
| Dark matter | none |
| Measurement | emission bench (linearity check) |
| Stat mech | none |

## Replay

- **Own Skyrme solve.** BVP on A's radial equation with m = 0, a domain to L = 300, a Robin tail and analytic tail corrections:
  - the soliton integral is 72.92329 (the known massless Skyrme value) and B² = 4.66406;
  - E2 − E4 = −2e-6 and ∫p = 7e-7;
  - the ANW calibration gives I₀ = 5.106767 per GeV and M₀ = 0.86484011 GeV, the length unit 0.5604 fm and the pressure zero 0.6031 fm, all matching A;
  - D = −2.9828 with the physical nucleon mass, and −2.7494 with the static mass M₀, which is A's number. The convention moves D by 8%.
- **Pair weight.** Sympy confirms W = u²β⁵/(160π) exactly, with W(0) = 0 and no pole.
- **Emission ratio.** The ratio is exactly 1, with bracket values 0, 4 and −2 as A states. It holds for any massless linear field with dipole sources, so it checks linearity and masslessness, not the rotation physics.
- **Z3.** A rank-2 tensor cannot carry helicity 2 in the Weinberg–Witten counting (unsat), while helicity 1 is allowed.

## Prior art and repeat check

- The model is Skyrme (1961) with the Adkins–Nappi–Witten calibration (1983), and Skyrme gravitational form factors come from Cebulla et al. (2007, cited by A). The project's Skyrme lineage is LAW-0451.
- Pairs of rotation quanta forming a massive spin-2 is the old strong-gravity / f-meson idea (Isham–Salam–Strathdee 1971), and tensor-meson dominance of gravitational form factors.
- In the project, "geometry from correlations" is LAW-0171 to 0175 and LAW-0394 to 0400 (the entanglement first law, induced G, ξ = 1/6), and LAW-0435. The Weinberg–Witten gate was examined in LAW-0281, 0282, 0335 and 0369.

## Emergence check

Time and distance remain possible but unproven: the scale is supplied by the N and Δ calibration. A fixed-spacetime chiral model ties (Bayes factor 1). No LAW fails for this.

## Formal

My Z3 checks: the Weinberg–Witten counting and the Skyrme virial. A reports 22 Lean declarations and 17 Z3 exclusions; I did not rerun them.

## Statistics

The Lorentz-violation controls (lunar ranging, pulsars, atom interferometry) are nulls with Bayes factors from 0.05 to 0.15 for the box alternatives. I did not recheck A's interval inertias (1.5 to 3.6 against 5.107).

## Measurement ideas

1. A frozen prediction for the next lattice or J/ψ A(t) measurement (H23).
2. The emission bench, as a linearity control only.
3. A sidereal reanalysis of archived gravimeter records ($1k–5k).

## Not rechecked

Lean, the finite-gap rows (m = 0.25, 0.5, 1), the interval transfer and its error propagation, and the GW170817 timing integral.

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
