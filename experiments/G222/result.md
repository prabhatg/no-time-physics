# G222 · What does a finite reset cost after a return-triggered thermal measurement?

Stopping on a thermal trigger biases the one-bit pointer. On both live fixtures its one-state occupation at stop was **0.468428**. Raising the gap for one bath contact and lowering it again reduced the occupation to **0.148466**. A positive-heat transfer and a successful clean reset are different experimental outcomes for this instrument.

| Finite reset quantity | Live fixture, per original launch |
|---|---:|
| Work supplied by the gap drive | 0.639923 energy quanta |
| Heat deposited in the bath | 0.959884 energy quanta |
| Change of bit energy | −0.319961 energy quanta |
| Irreversible entropy production | 0.688771 in units of kB |
| Minimum further work to prepare a clean bit | 0.271573 energy quanta |

The measured stroke satisfies ΔE = W − Q_bath across all four initial/final bit pairs. At raised gap, the conditional up/down ratio was 0.0497871 = exp(−3) in the supplied bath units. The final row is a reversible free-energy bound for full cleanup without side information. It was not performed by the finite drive. The passed mean forecast with the largest absolute discrepancy across registered reset quantities and matched worlds was the entropy-production prediction, with error 0.001796.

On live basalt the receiver counted 3.217892 primary entries per launch and registered 0.152192 primary returns, leaving **3.065700 missed entries per launch**. The fraction of launches that saw a primary visit and ended without a primary read was 0.847808. Latch, read and capture drives spent another 0.296549 energy quanta. Before reset, the neutral thermal readout strokes absorbed 0.468428 energy quanta from the bath on average. The latest accepted primary spin on basalt carried a mean signed Zeeman change of −0.053478 quanta. The separate mechanical spring lost 4 quanta, partitioned as 3 retained and 1 heat. These local meters omit preparing the source, storing records and operating the mechanical supports.

The thermal generator assumes one bath temperature, detailed balance, a two-state energy gap, and a gap-independent relaxation factor. The 0→1 and reversed 1→0 comparison concerns a single thermal contact in this apparatus. Stopping on a measurement and erasing its external controller would require additional degrees of freedom to evaluate the full apparatus entropy.

## Calibration and scope

The seven stochastic preparation, arbitration and readout constants each used 524288 local Bernoulli attempts. Their fitted single-rate standard errors range from 0.000530 to 0.000686. The paired-pulse, rod and spring measurements are ideal supplied local records. All held values are finite-ensemble expectations; the uncertainty in these forecasts comes from short calibration and model choice. The comparison assumes a known docking protocol, per-contact pulse laws, prepared topology and a seven-grant horizon. Neither an absolute metric nor evolution through unobserved idle time was obtained.

[Registered protocol](protocol.md) · [All comparison scores](scores.csv) · [Figure](figure.svg)
