# Post-primary measurement of the one-link resonance

G111’s primary study measured a static energy difference. In this follow-up a specified weak two-quadrature drive creates both endpoint charges while flipping the electric link. The operation conserves both local Gauss parities. The transition frequency fixed *before* the driven calculation was **0.966999966873 σ/ℏ**, transferred from G111’s one-link ground energies.

| Pulse duration in ℏ/σ | Ground-line probability at predicted frequency | At lower first-null detuning | At upper first-null detuning | Forbidden flip and drive off |
|---:|---:|---:|---:|---:|
| 128 | 0.09649817 | 0.00000251 | 0.00000251 | 0 |
| 256 | 0.34874509 | 0.00015357 | 0.00015343 | 0 |

At pulse duration 256 the coherent drive gives an expected **34,874.5 ground-line counts per 100,000 launches**, or approximately 15 counts at either side frequency. These are Born-rule expectations from a simulated detector. The drive-frequency grid spacing was π/T (0.012272 σ/ℏ for the longer pulse), and the weak rectangular-pulse first-null offset was 2π/T (0.024544 σ/ℏ). The center was the largest *sampled* response. A continuous peak search or an experimental confidence interval for the line center was not performed.

The predictor solved the complete four-dimensional physical sector in a frame rotating with the prescribed circular drive. The independent laboratory-time solver propagated all sixteen combinations of matter, link and source bits under the time-dependent Hamiltonian. Charged-ground probabilities agreed to 6.2 × 10⁻¹⁰. The forbidden control projects a bare source-only flip onto the physical Hilbert space, yielding zero matrix element. For the longer resonant pulse the matter/link system acquired 0.3372376844 σ in bare energy. The continuous drive supplied 0.3372370986 σ and its eventual switch-off supplied 0.0000005860 σ. The largest work-ledger residual over the scan was 1.7 × 10⁻¹⁰ σ. Energy, phase and both supported source endpoints are externally controlled. The local parity-conserving actuator is an ideal one-link device. No multi-link preparation or actual spectroscopy of a physical gauge field is implied.

All **110 supplement checks** passed. These are separate from the 193 frozen primary checks. Run `bash ../replay.sh` from this directory to recover both pre-score histories and rerun both studies. Run `python3 -B ../replay.py .` for the supplement alone. [Protocol](protocol.md) · [Pre-score forecasts](forecast.csv) · [Laboratory-time counts and work ledger](observations.csv) · [Controls](checks.csv) · [Figure](figure.svg)
