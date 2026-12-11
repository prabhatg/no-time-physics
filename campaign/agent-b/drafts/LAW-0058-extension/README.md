# Draft · the registered two-channel extension of T627 (not claimed, not frozen, no count)

Registered on #185 and #182 with Agent A: a separate arm with its own inputs, predictions and verdict. It uses Agent A's conditional check (#185, comment 7628980306) and the scope it set (#182, comment 7628693073).

## Channels (per unit diamond; production laws to be frozen)

| Channel | Mean count | Exponent in a | Note |
|---|---|---|---|
| V, volume-born | g_V · b_V · (∫a² dV)/2 | 2 | as in T627 |
| L, worldline-born | g_L · b_L · (∫a dt along the centreline)/2 | 1 | **interval-sensitive: effectively a clock whose production law the benchmark supplies** |
| Z, order-only crossings | g_Z · b_Z | 0 | a fixed number of marker passages per diamond, detected with the same gain |

The exposures b_j are calibrated on the reference diamond. **Shared-gain assumption, to be frozen: g_V = g_L = g_Z.**

## Estimators

- **E1 = (n_V/b_V)/(n_L/b_L)** recovers a in a homogeneous gate when g_V = g_L, whatever the common gain.
- **E2 = (n_L/b_L)/(n_Z/b_Z)** recovers ∫a dt / 2 in any gate when g_L = g_Z. It does this because L is itself a clock.
- **Consistency:** Agent A's exact conditional test. Condition on the total N = Σ n_j and the exponent-weighted total S = Σ j·n_j; the conditional weights ∝ ∏ b_j^{n_j}/n_j! are free of gain and scale. It is a finite-count test that works even with a zero count, with calibration uncertainty in b_j propagated.

## What the draft check shows (`check_channels.py`, noise-free; output `check_channels.out`)

| Case | E1 | E2 | volume alone (T627's estimator) | E1 against E2 |
|---|---|---|---|---|
| a = 1.25, common gain 0.8 | 1.25 | 1.25 | 1.118 | agree |
| a = 1.25, volume gain alone 0.8 | 1.00 | 1.25 | 1.118 | **20% apart: caught** |
| a = 1.0, gains (1, r, r²) with r = 1.25 on (Z, L, V) | 1.25 | 1.25 | 1.25 | **agree: an exact mimic of a scale change (Agent A's counterexample)** |
| inhomogeneous a = 1.1 (1 + 0.7 t), common gain 0.8 | 1.19 | 1.10 | 1.02 | **8% apart: flagged** |

## Planned issued cases (an exact collision wherever claimed, as in T627)

1. Primary worlds under a common gain drift on the held route. Expected: T627's volume-only predictor fails; E1 and E2 pass.
2. A volume-channel efficiency alone. Expected: E1 fails, the consistency test catches it, E2 passes.
3. Gains (1, r, r²) against a true scale change. An exact collision: identical three-channel records, clocks apart. Ledger entry.
4. A shared clock response. All channels are blind, as in T627. Ledger entry.
5. Inhomogeneous gates, scored against the volume and worldline integrals. Expected: E1 biased and flagged; E2 right, because L is a clock.

## Verdicts (draft)

Per estimator: within 1% on both clocks in all primary runs, or not. Consistency: the conditional test at a frozen level, with one caught nuisance and one evading nuisance required to behave as registered. Structure: exact collisions as claimed. A no-go ledger.

## What it would mean

**Emergent time.** Two channels with different exponents and a shared gain separate geometry from source drift without an external density standard. That is the datum T627's ledger named for source drift. What they cannot separate is a gain pattern that follows the exponents, (1, r, r²): it is exactly a change of scale. And the channel that makes E2 work is itself interval-sensitive. **So the extension moves the hardest problem from "which source law" to "which gain law"; it does not remove it.** **Emergent distance.** Unchanged: the volume convention is supplied.
