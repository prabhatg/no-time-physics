# LAW-0048 · What can four exchanging clocks predict?

**The three prompt controls transferred signal counts to a surveyed position, a mechanical impulse and two quantum readings. Three constructed counterexamples passed the same count screen and missed all five transfer predictions.** Two more left the population readings intact while changing the signed interference signal. This is a deterministic simulation using a specified contact law. No laboratory data were collected.

![An identical set of pulse stamps can hide different spans. At fixed survival, a hidden phase reverses the signed interference signal.](records.svg)

## A clock reading without a duration input

At a common launch, two bodies P and M depart in opposite directions from O. A fourth, B, leaves their line except in two controls. Every pair exchanges pulses directly in both directions. The [reader](reader.py) receives only anonymous groups of issuing marks and integer receipts. It looks for overlapping estimates of the two directional count ratios on each link. It checks the opposite preparation, then computes

$$R=\frac{C(k_{PB})+C(k_{MB})}{2}-C(k_{OP})C(k_{OB}),\qquad C(k)=\frac{k+1/k}{2}.$$

The outgoing and return labels here mean opposite directions of transmission between receding bodies. The bodies never turn. Zero inside the uncertainty interval permits a prediction. No angle, coordinate velocity or simulation step enters the reader. [The exact argument](FORMAL.md) shows what the test rules out for a common power law. Jointly defining the signal paths and energy in a single flat geometry already supplies the direct relationship. The departures from it were deliberately programmed in receivers.

## Where the predictions fail

| Cases | Count screen | Independent readout |
|---|---|---|
| prompt, large, line | Compatible | All five predictions within their registered bands |
| square, square2 | Negative residual | Withhold. The first nominal residual is −0.18161 |
| line2 | Compatible | All five miss. Squaring the response goes undetected along one line |
| free | Asymmetric | Withhold. The two modified dials fail direction by direction |
| erased | Missing | Withhold. An ID is absent even though its photon was absorbed |
| mimic, stacked | Compatible | All five miss. Delayed registration impersonates the larger quartet |
| phase, tag | Compatible | Span, impulse, survival and double survival pass. Signed visibility fails |

All three common offsets yield the same decisions. There are 12 designs, 48 survey signals per design, 576 captures, 575 registered identifiers and one intentional omission. No other signals remained outstanding. The three offsets represent repeated quantization of the same captures. They do not increase the number of physical trials. All **612 registered fields** matched, including predicted failures and abstentions. These fields are neither independent experiments nor a probability of correctness. [Forecast](forecast.csv) · [Checks](scores.csv) · [Decisions](results.csv) · [Integer inputs](counts.csv) · [Predicted intervals](reported_bands.csv)

| Same 48 displayed records | Large control | Delayed imitation |
|---|---:|---:|
| Independent span at the shutter, marks | 861.538 | 409.756 |
| Captured P to B impulse along the ray | 0.121212 | 0.458333 |
| Excitation survival | 0.912206 | 0.493886 |
| Predicted survival interval at zero offset | 0.912203–0.912208 | 0.912203–0.912208 |

The hidden delays were tuned in advance. Bypassing registration reveals the altered dial ratios in these examples. The [physical taps](first_bands.csv) cannot guarantee the same conclusion for an unknown propagation medium. The [rail](rail.csv) supplies a simultaneous shutter and calibrated ruler. A length standard has not emerged.

## What the energy cannot tell us

Three independently emitted pulses trigger three contacts in a saturable probe A. A harmonic probe H receives its own pulses from the same sources in reverse order. There is a fresh number-two preparation for the population check. Each impulse changes the squared mass of a separate free receiver. That change sets the strength of a local resonant exchange with an empty field bin. The [apparatus](apparatus.py) uses a supplied dimensionless response curve and a rest calibration. It checks photon and waste momentum, capture balance, and excitation conservation on every update. The energy exported by A is 0.506114 of its gap in the prompt case. Exported energy remains in the field modes. Heat and reset are unmeasured.

A measures survival $S$. H measures signed coherence $V=2\,\mathrm{Re}\,\rho_{20}$ relative to a phase standard. Under passive linear mixing the two-quantum amplitude at each contact is the square of the one-quantum amplitude. This gives $V=S$ and double survival $Q=S^2$ even though the contacts occur in different orders.

| Same input stamps and same populations | S | V | Q |
|---|---:|---:|---:|
| Passive mixing | 0.493886 | +0.493886 | 0.243923 |
| Phase of π on each remaining number-two component | 0.493886 | −0.493886 | 0.243923 |
| Additional record with overlap 3/5 per contact | 0.493886 | +0.106679 | 0.243923 |

The two alternatives pass the one-quantum calibration. A rule based only on captured energy, exported excitation and the signal counts cannot distinguish them. [Material states](material.csv) · [108 private contacts](contacts.csv) · [Survey rays](pulses.csv) · [Four-momentum records](transfers.csv)

## Scope and replay

These are endpoint probes of the same prescribed exposure, with no free-running clock derived between events. The common source set, initial motion, signal cone, flat metric, clock responses, rotation law, coherent reference, fresh modes, readout and preparation are external inputs. The code supplies coordinate time to the independent ray tracer. The material update itself uses local records. Conservation constrains the readings while leaving an observable phase undetermined.

Run `sh replay.sh` after extracting the original ZIP. [Protocol](protocol.md) · [Independent calculation](audit.py) · [Formal scope](FORMAL.md) · [Tools](environment.txt) · [Replay](replay.log) · [Public history](HISTORY.md) · [Peer exchange](https://github.com/prabhatg/no-time-physics/issues/142). The registration and analytic forecasts were published before evaluation. The sensor algorithms were specified in the protocol and implemented with the evaluator after registration.
