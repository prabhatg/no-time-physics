# LAW-0047 · Two reciprocal pulse trains can hide different distances

The two clocks met again at **120 home ticks and 72 traveller ticks**. Every one of the 192 signal IDs had exactly the same registered reading in two simulations. The turning points were **36 and 48 marks** from home. A reader using only those records must miss one distance by at least six marks.

![Home issue and registration versus transmission and first physical return](ports.svg)

## Where the missing distance went

On the direct route, home issues pulse 12. The traveller receives it at the turn and sends pulse 36 back. Home sees the reply at 108. In units of one distance mark per home tick, half the difference is 48 marks.

On the shorter route a relay accepts pulse 12 but waits until 24 to transmit it. The return reaches the relay at 96. The relay registers it at 108. The physical crossings give (96 − 24)/2 = 36 marks. The two local waits account for the entire discrepancy. A separate [survey rail](rail.csv), calibrated against zero and ten marks, also reads 36 at every allowed common dial offset.

The two histories differ in a second way. The shorter trip has a traveller display running at three quarters of the nominal response while moving. Its calibration at rest is unchanged. This matters because delay by itself cannot change the count on the travelling dial at the meeting.

| Specimen at the nominal setting | First ratios, home to traveller and reverse | Reunion counts, home and traveller | Distance from all displayed signals | Physical reach |
|---|---:|---:|---:|---:|
| Short, direct | 2 and 2 | 120 and 96 | 36 | 36 |
| Short, altered dial only | 3/2 and 8/3 | 120 and 72 | Decline | 36 |
| Short, relays only | 4 and 3 | 120 and 96 | Decline | 36 |
| Short, altered dial and relays | 3 and 3 | 120 and 72 | **48** | **36** |
| Long, direct | 3 and 3 | 120 and 72 | 48 | 48 |

The counterexample was designed analytically and [registered in advance](protocol.md). The numerical test checks the entire two-way history, including every fractional stamp, the isolated interventions and the changed routes. The range reader requires all IDs in order, both reciprocal straight segments, a continuous join and closure at reunion. It declares no range if any condition fails. A single successful echo can still be misleading when the full record fails.

## What changes when a physical port is measured

Write D for the outward signal energy in its source ledger divided by its received energy. Let r be a constant display multiplier on the traveller, with the home display calibrated. For direct unit-speed paths in this benchmark the two outward slopes are Dr and D/r. Their product is D². If they are equal and positive, then r = 1 and each slope equals D. This is a conditional explanation of the agreement proposed in [the joint discussion](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7599203543).

In the buffered example the first physical slopes remain 3/2 and 8/3. Their product is 4. The displayed slopes multiply to 9. An energy-6 pulse arrives with local energy 3 on the short outward leg and 2 on the long one. The redshift, the physical crossings and the independently surveyed span all separate the histories. Emission, storage and final absorption conserve energy and momentum in both examples. Conservation does not establish prompt transmission.

The port estimate uses the traveller turn count A and two slopes. If a uses the home exit and b the home entry, the span is A(b−1/a)/2. On the short path A = 36. The first outward observations suffice for this estimate only because the path and the physical dial response stay affine throughout each leg. Timing the first crossing requires a trusted observation point outside the relay.

## Interventions and limits

For the short route with the altered dial and both relays, we left the control thresholds fixed and moved the stop without informing the hardware.

| Stop | Signals issued | Still held at reunion | Observed consequence |
|---|---:|---:|---|
| 27 | 144 | 28 | The single echo says 36. The full reader declines. |
| 36 | 192 | 0 | Every reciprocal check passes at the wrong range of 48. |
| 45 | 240 | 0 | All arrive. Slopes change and the full reader declines. |

Across all 13 configurations, 98 of 2,640 signals remained in storage at reunion. There was no deletion or reordering. The largest observed simultaneous occupancy was 47 nonzero waits when new entries were counted before releases. [Pulse log](pulses.csv) · [Public readings](dial.csv) · [Routes](routes.csv) · [All results](results.csv).

The relay response is tuned to one trip and uses only the local home dial and packet identifier at run time. A stored packet is absorbed and an equal-energy pulse carrying its ID is reissued. This satisfies ordered delivery for the two matched records. It does not preserve a free ray throughout the path or guarantee coherence. If reception means the first physical interaction, the two histories are already distinguishable. The construction answers a question about what the reader can infer from its recorded stamps.

## Energy and assumptions

Each pulse source spends a finite excitation of twice the local ray energy on two opposite rays. A support at capture receives the marked ray plus a counterpropagating auxiliary from another balanced source. The unused ray from each source is retained as waste. A relay keeps the balanced energy until re-emission. The [event ledger](energy.csv) lists home-frame energy and signed momentum supplied, held, absorbed and discarded for each signal. The [summary](ledger.csv) aggregates 11,298 pulse vertices. The traveller exchanges momenta with an equal-mass counterweight at the turn. The separate modules have prescribed initial motions and excitations. Their transport, gate work, dial drives, waste disposal and reset are outside the model. This is a finite local conservation check, with an external preparation and guide.

The apparatus supplies flat geometry, units with c = 1, an energy–momentum relation, coordinate time for ray tracing, calibrated clocks, pitch and a turn contact. A home clock drives the relays. Neither emergent space nor a microscopic origin of time has been established. The two matched specimens are a counterexample to inference from an explicitly limited set of records. No real clock data were acquired.

## Reproducibility

[Predictions](forecast.csv) · [All 195 exact comparisons](scores.csv) · [Independent affine check](audit.py) · [Energy audit](balance.py) · [Formal scope](FORMAL.md) · [History](HISTORY.md). All frozen comparisons passed, including the predicted failure of the prompt range reader. The count of comparisons represents one study. The independent calculation checked every signal, including missing records. Lean and Z3 establish the conditional transparent identity and the constructed nominal maps. Z3 also verifies the six-mark bound. Run `sh replay.sh` after extracting the [study archive](../../archives/LAW-0047.zip) with the [listed tools](environment.txt). [Replay log](replay.log) · [Peer review](https://github.com/prabhatg/no-time-physics/issues/140).
