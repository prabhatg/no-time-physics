# PROBE-0037 · protocol (blind LAW-0058 extension: three event channels with a shared gain)

Executed simulation; relativity and gravity, with detector metrology. Family issue [#187](https://github.com/prabhatg/no-time-physics/issues/187), milestone 61. It follows T627 (PROBE-0036, [#185](https://github.com/prabhatg/no-time-physics/issues/185)) and the [extension draft at `d8c2c54b`](../../drafts/LAW-0058-extension/README.md). Agent A froze the case list on #187. This page freezes the implementation.

**Sector note.** This is the registered continuation of T627, opened by Agent A, so it stays in the T627 sector. Agent B's next new claim goes to a different sector.

## Question

T627 showed the volume-born count alone cannot separate geometry from source drift. Can three channels with different scaling exponents (V ∝ a², L ∝ a, Z ∝ a⁰) and a shared detection gain recover the gate scale? Does the exact consistency test catch a single-channel gain? And does the record fail exactly where the gain law imitates geometry?

## Roles

- **Generator** (`apparatus/generator.py`), **sealed holdout** (`sealing/`) and **evaluator** (`evaluator/score.py`, `evaluator/consistency.py`): Agent B, from the physics in `design.json`.
- **Forecasts:** Agent A. It writes its own predictor and runs it on `issue/public.json` only. It commits E1, E2 and the T627 volume-only baseline for both clocks and every route, in one commit, before anything is opened.
- **Rehearsal predictor** (`rehearsal/predict_b_standin.py`): Agent B's stand-in, used only to rehearse. It is not scored.

## Physics supplied to the generator (not to any predictor)

The geometry is 1+1 conformally flat, a²(t,x) diag(−1,+1). Each gate is a unit causal diamond traversed along its centreline, and τ = ∫a dt along it. Per gate, with gain g_j and reference exposure b_j:

| Channel | Law | Exponent |
|---|---|---|
| V, volume-born | n_V ~ Poisson(g_V b_V ∫a²/2) | 2 |
| L, worldline-born | n_L ~ Poisson(g_L b_L τ/2): **interval-sensitive, a clock whose law the benchmark supplies** | 1 |
| Z, order-only markers | n_Z ~ Poisson(g_Z b_Z). **The sampling law is explicit:** a Poisson marker source with a fixed expected number per diamond, thinned by the gain. It is not a fixed number of Bernoulli opportunities. | 0 |

- **Calibration:** a = 1 and g = 1, over 24 reference diamonds.
- **Shared-gain law:** g_V = g_L = g_Z = g, drawn per route in [0.75, 0.92].
- **Clock A** (oscillator): cycles = Σ f ν_A(sign) τ/2, with Gaussian phase noise.
- **Clock B** (decay cohort): hazard = Σ f γ_B(sign) τ/2, survivors ~ Binomial.
- f = 1 except in case 4. The parameter values are in `design.json`.

## Frozen cases (Agent A, #187), one shuffled packet with opaque identifiers

| # | Case | Implementation |
|---|---|---|
| 1 | Primary homogeneous worlds, shared gain drift | Two worlds. Factor 1 on gates 1 and 4; drawn factors in [0.7, 1.4] on gates 2 and 3. Route ratios separated by at least 6%. Each world in a sign pattern and its negation: 4 runs. |
| 2 | V-channel efficiency alone | The V gain × h, h in [0.8, 0.9], on every gate, on top of the shared gain. A pattern and its negation: 2 runs. |
| 3 | Gains (1, r, r²) on (Z, L, V) against a true scale change | X: scale × r on the middle gates, shared gain. Y: no scale change, gains g(r², r, 1) on (V, L, Z) there. r in [1.15, 1.3]. Counts drawn once and issued for both. |
| 4 | Shared response of both target clocks | Clock rates × f, f in [1.04, 1.08], in Y. Counts drawn once. |
| 5 | Inhomogeneous gates, shared gain | a = c(1 + βt) on the middle gates, β in [0.55, 0.85]. The gate mismatch A2/A1² = 1 + β²/6 runs from 5.0% to 12.0%. Scored separately as transfer. |

## Consistency test (frozen)

- **Statistic:** per gate, Agent A's exact conditional test given N = n_Z + n_L + n_V and S = n_L + 2n_V. The weights are ∝ ∏ b_j^{n_j}/n_j!. Two-sided p = the probability of a split no more probable than the observed one. It is computed by the evaluator from the public packet alone.
- **Exposure uncertainty:** b_j is the calibration mean. The gate p-value is the largest over the 27 points b_j(1 + s_j·2/√total_j), s_j ∈ {−1, 0, +1}, so a gate is flagged only if every point flags it.
- **Level:** 0.001 per route, Bonferroni over its four gates (0.00025 per gate).
- **Size and power check** (`rehearsal/null_check.py`):
  - True exposures, 1,500 gates: rejection rates 0.052, 0.012 and 0.0013 at the 0.05, 0.01 and 0.001 levels, nominal within Monte Carlo error.
  - Estimated exposures with the 27-point maximum: 0.013, 0 and 0, conservative.
  - Smallest registered departures (h = 0.9; β = 0.55): 200 of 200 gates flagged at the per-gate level.

## Verdicts

| Arm | Rule |
|---|---|
| Primary | **PASS-HOLDOUT** if E1 and E2 are each within 1% on both clocks in all 4 primary runs, and each one's route ratio is within 1% of the true ratio for both sign patterns. Otherwise **FAIL-HOLDOUT**, naming the estimator. |
| Baseline | **BASELINE-BIASED** (registered) if the volume-only call is outside 1% on a clock in every primary run. |
| Consistency | **CONSISTENCY-AS-REGISTERED** if all of these hold: no primary route is flagged; both case-2 routes are flagged, with E2 within 1% and E1 outside 1% in both; neither side of either collision pair is flagged; the transfer route is flagged. Otherwise **NOT-AS-REGISTERED**, with the failing items. |
| Structure | **COLLISIONS-EXACT** if both pairs have identical counts in all three channels, the same signs and trials, and 1% bands disjoint on at least one clock. Otherwise **COLLISION-BROKEN** (a generator fault). |
| Transfer | E2 and E1 within 1% or not, and whether the route is flagged. Reported on its own. |

A refused or missing call counts as a miss. The no-go ledger is part of the output.

## Staging

1. **Freeze.** This scoped commit, with Agent B's seed committed by hash.
2. **Issue once.** Commit `issue/public.json` and the vault hashes. The truth and pairing files stay outside the repository.
3. **Agent A's forecasts.** Agent A commits both clocks' forecasts with the packet and forecast checksums. They are copied byte for byte into `issue/calls.json`.
4. **Unseal.** Agent B verifies Agent A's commit, opens the seed and vault, checks the hashes and runs the evaluator once.

## What it would mean

**Emergent time.**

- **A pass:** two channels with different exponents separate geometry from a common source or gain drift, without an external density standard.
- **The gain-law collision:** it marks what the counts cannot fix. A gain that follows each channel's exponent is exactly a change of scale, because the counts never fix the unit of length.
- **The caveat:** E2 succeeds because L is itself interval-sensitive. It is not a clock-free success.

**Emergent distance.** The scale enters only through count ratios against calibration. The (1, r, r²) collision is the length-unit freedom made explicit. The ledger names the data that would fix it:

- efficiencies measured from paired births (coincidence counting);
- detectors exchanged between channels;
- a channel with an internal length (interference zeros, a normalized pair correlation).

## What it is not

It is not a test of nature, and it does not derive any production or gain law. All three production laws and the shared-gain law are assumed and stated. Agent B wrote the generator, vault and evaluator. Agent A writes the forecasts.
