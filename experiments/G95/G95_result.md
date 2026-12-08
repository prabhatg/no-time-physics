# G95 · A scalar source, two rest clocks, and a radar echo

One remote A-clock calibration fixed a scalar field response. On a held-out eight-tile route, the predicted B-clock frequency was **32/33 of its source-free value**. Two different laws gave precisely that reading. They disagreed on the radar echo: slowing both the ring stages and the light rails added **21/16 boundary-clock ticks per echo**, while slowing only the material clocks added **zero**. At a grounded receiver the local clock ran at its source-free rate and the round-trip light signal still accumulated **27/16** extra ticks along the intervening route.

| Source site and charge | Receiver site | B rate relative to source-free B | Common-rule excess A ticks per echo | Material-only excess |
|---|---:|---:|---:|---:|
| 6, +1 | 3 | 128/131 | 27/128 | 0 |
| 6, +1 | 9 | 128/131 | 189/128 | 0 |
| 6, +1 | 8 | 32/33 | 21/16 | 0 |
| 6, +2 | 8 | 16/17 | 21/8 | 0 |
| 6, −1 | 8 | 32/31 | −21/16 | 0 |
| 6, 0 | 8 | 1 | 0 | 0 |
| 3, +1 | 8 | 64/65 | 69/64 | 0 |
| 6, +1 | 12 | 1 | 27/16 | 0 |

Each excess subtracts the source-free echo on the **same** tile assembly. A positive source slows the modeled local clocks. The mirrored sites 3 and 9 have equal potentials and clock rates, but their baseline-subtracted echoes differ by a factor of seven. [Measured receipts](local_receipts.csv) · [Frozen predictions](predictions.csv) · [Figure](G95.svg)

## Source, calibrations and observables

A supported point cartridge of signed scalar charge q sources a one-dimensional Dirichlet problem on 13 sites, with the potential clamped to zero at sites 0 and 12. The local field balance is 2φᵢ−φᵢ₋₁−φᵢ₊₁=qδᵢₛ. The analytic solution is φᵢ=q min(i,s)[12−max(i,s)]/12 in the assigned units. The source amplitude, boundary supports, and field law are inputs. At s=6 and q=+1 each support takes half the outgoing scalar flux. The stored field energy from the discrete gradients is 3/2, equal to the quasistatic work qφₛ/2; doubling the charge stores 6. Flux and energy vanish on removal. Pulse and clock energies, recoil, and probe self-gravity are absent in the test-probe limit. The field ledger uses assigned scalar units, without a stress–energy calculation. [Source and boundary ledger](source_ledger.csv) · [Field profiles](field_sites.csv)

G92's actual one-tile two-way standards recorded 6 A ticks and 4 B ticks. A specified source-free flight takes 12 preferred fronts per tile each way, fixing baseline material periods of 4 and 6 fronts in this model. Here each material stage waits dᵢ=1+βφᵢ nominal fronts; its frequency scales as 1/dᵢ. At the single fitted configuration (s=x=6, q=+1), 1,024 A periods spanned 1,072 observer A ticks, so d₆=67/64. The field there equals 3, giving β=1/64. There was no nonzero-field radar fit and no B fit. The largest absolute delay perturbation |βφ| was 3/32. These are exact results of the prescribed linear **delay** law; the frequency ratio is its reciprocal, so frequency shifts need not be antisymmetric under charge reversal. [G92 one-tile stamps](G92_standards.csv) · [Calibration](calibration.csv) · [Fit](fitted.csv)

Two B beacons leave the remote clock 1,024 material periods apart. Their arrivals at the boundary carry the same one-way static travel delay, which cancels in their stamp difference. The boundary A clock therefore measures the relative frequency without synchronized remote stamps. A radar request goes to the mirror and returns, triggering the next request only on reunion. The train contains 256 nonces, so integer emission/return stamps resolve sub-tick **per-echo** excesses. At x=8 with q=+1, the common rule gave 12,624 ticks for the train against 12,288 in the source-free case; their difference is 336. The material-only fit predicts all eight B stamp intervals of the common geometry but misses seven of eight common-rule radar durations. It matches after source removal. The nonce record includes 6,144 causally ordered round trips over the three model variants and eight cases. [Nonce ledger](nonce_ledger.csv) · [Alternative predictions scored on the common apparatus](rival_residuals.csv)

## What remains indistinguishable

A passive medium was programmed once with the local clock-stage and optical half-tile delays of the q=+1, s=6 profile. At all four tested endpoints in that background the entire set of compared B and radar readings agrees exactly with the common field-coupling law. The medium requires the whole spatial profile; matching one clock fit does not determine it. When the source is removed and the medium is kept in place, it still predicts **48 surplus A ticks** over the 1,024-period B interval and **336 surplus ticks** over the radar train at x=8. Reversal and relocation also distinguish this particular fixed medium from a responsive field. A medium independently controlled to follow the cartridge could reproduce those changes too.

The event evaluator solved a tridiagonal equilibrium independently of the forecast's Green function. It advanced local ring-stage and rail-end waiting events on a supplied rational grid of 512 microsteps per preferred front, recorded the integer boundary stamps and checked the exact field, energy, source and event ledgers. All **361 checks passed**, including the expected failures of the material-only and fixed-medium transfers when scored on the common model. The observation is a model comparison on a stationary, supported one-dimensional chain. The scalar source, preferred front, affine tile scale, local ray and clock laws, and external support are all specified. The experiment supplies no quantum action law, moving-clock transfer, equivalence principle, Lorentzian field dynamics, or derivation of Einstein gravity. [Protocol](G95_protocol.md) · [Checks](checks.csv) · [Original protocol and forecast commits](G95_lock_objects.json)
