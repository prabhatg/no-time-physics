# LAW-0013 · One collision law predicts two types of clock reading after an occupied-sector calibration

At the third return, the single-excitation clock read the negative port on **0.073140** of issued preparations in the zero-phase setting and **0.073727** in the active setting. Its common frozen forecast was **0.073780**. In a separately prepared two-excitation clock, the latched fraction changed from **0.641050** to **0.703152** on the same programmed route. With the occupied-pair phase calibrated beforehand, the frozen predictions were **0.639239** and **0.702436**. Extrapolating the first clock's sector alone assigned 0.639239 to both. These are simulated preparations.

| Setting | Interferometer negative port | First-catch fraction by reunion | Sector-only rival, all first-arrival bins and marginals |
|---|---:|---:|---|
| One lap, one bath contact | 0.147073 | 0.374040 | Survives |
| Three laps, bath disconnected | 0.853240 | 0.875040 | Survives |
| Four laps, double bath mix, active | 0.021279 | 0.783719 | Fails earlier arrival bins |
| Three laps, double bath mix, zero | 0.073140 | 0.641050 | Survives |
| Three laps, double bath mix, active | 0.073727 | 0.703152 | Fails |
| Four laps, single bath mix, active | 0.357271 | 0.893652 | Fails |
| Four laps, single bath mix, zero | 0.356273 | 0.844477 | Survives |
| Zero laps | 0 | 0 | Survives |

The registered shared collision dynamics passed all 46 columns across eight configurations. The extension from isolated single-excitation calibration passed 36/46 and all channels of five configurations. The terminal four-lap fraction on the active double-mix route was 0.783719 against 0.784783 for that rival. Its third-lap clicks tell the mechanisms apart: 0.140035 of issued preparations clicked in that lap. Full arrival times and every uncaught preparation appear in [readings.json](readings.json). The shared calibration correlations are recoverable from the Jacobian and input covariance in [forecasts.json](forecasts.json).

Each row used 480,000 preparations of each clock, or 3,840,000 per mechanism in total. We accounted for all issued preparations and all excitation quanta. The source and catch together held two quanta for every arrival. The clock ensembles were prepared independently and received identical programmed causal schedules. The six finite pilot panels fixed the one-contact angle, its sign branch and both two-particle reference phases before the acquisition. No external timestamps enter the implementation.

## What the result adds

LAW-0012 supplied separate primitive odds for rotor marks and a decay event. Here the catch hazard follows from the same local energy-conserving exchange that produced the interferometric reading, together with the independently calibrated action of that exchange when both interacting sites are occupied. No independent decay-rate parameter was tuned. Changing the number of bath contacts between recollisions changes first-arrival statistics from that one scattering rule. The complete single-excitation evolution cannot identify the occupied-pair phase: single-excitation experiments have exactly zero amplitude on the affected basis state. At the nominal contact angle the derived three-lap catch probability is (45−4 cos(3φ))/64. Any common forecast across φ=0 and φ=π must err by at least 1/16 on one setting. The second endpoint is an exact model witness; the scored switches were 0 and π/2.

The finite network, path order, coherent reference, unit excitation gap, storage sectors, exchange unitary and irreversible latch are physical inputs. Realizing a given collision with an arbitrary longer contact duration and weaker interaction leaves the registered gate unchanged. The result predicts response per local encounter and supplies neither a duration in seconds nor a proof that dissimilar free-running clocks share one interval. No spatial instrument featured in this test. A subsequent discriminator would preserve the single-gate scattering calibration while introducing an independent three-excitation preparation, then predict both first-arrival spectra and interference under reordered neighbor contacts before calibrating any extra many-body phase.

[Protocol](protocol.md) · [Finite commissioning counts](calibration.json) · [Exact third-lap identity](exact-forecast.log) · [Raw issued counts and energy ledger](readings.json) · [All scores](results.json) · [Figure](figure.svg) · [Replay](replay.sh)
