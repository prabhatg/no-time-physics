# LAW-0070 · Torque handoff and reciprocal light bending

[Registration #214](https://github.com/prabhatg/no-time-physics/issues/214) · [Primary protocol freeze](https://github.com/prabhatg/no-time-physics/commit/69d3c004209c0f7df41dc23f15957d0980149ba2) · [Primary forecasts](https://github.com/prabhatg/no-time-physics/commit/b3a8f448ecbfe409d07a61808063d47e053054df) · [Follow-up registration and preserved primary failure](https://github.com/prabhatg/no-time-physics/commit/0f73856f6bd8eedb7b247bf89a60c86d6cd78c58) · [Follow-up forecasts](https://github.com/prabhatg/no-time-physics/commit/4de948bdaaa305c9265ea392e74e467a9da0496e)

The **primary run failed one registered distinction criterion**. The two clocks and both angular predictions matched all 8,840 comparisons exactly, and the predicted arrival order matched on all 72 cases. Both ray directions distinguished the transient routes in 30 of 32 matched pairs. The +x ray also distinguished the remaining two pairs, while the −x traces were exactly equal. The independently issued follow-up **passed** using the reciprocal half-difference, including all 12 exact single-ray nulls.

| Check | Primary | Follow-up |
| --- | ---: | ---: |
| Clock and full-angle predictions against the indexed reference | 8,840/8,840 | 5,712/5,712 |
| Exact settled endpoint collisions | 32/32 | 24/24 |
| Both individual ray directions distinguish the routes | 30/32 | 12/12 near null, 0/12 at exact null |
| Correct single-ray cancellation and a distinction in the other ray | 2 retained failures of the original criterion | 12/12 at exact null |
| Reciprocal half-difference distinguishes the routes | 32/32 after reveal | 24/24 with frozen forecasts |

![A retained one-direction cancellation](optical-null.svg)

## Local torque ledger

Rotors A and B start with integer energy and angular momentum inventories. At departure A debits both quantities into an explicitly tagged carrier. Its two mirror arms have opposite linear momentum and unit lever arms, so their contributions to angular momentum add. Each ordered guide handoff moves that same packet to its named receiver. At capture B consumes the tag and adds both quantities. The rotor spin changes are unequal in sign and equal in magnitude. The internal energy balance uses prescribed inertia I=32 and an exact remainder test, 2IE−J²≥0, at every rotor observation. A supplied guide/support model carries the balanced transverse reactions and cancels diagonal spatial stress in the scored apparatus.

The primary 72 cases had 529 tagged guide handoffs and 1,105 mechanical states including preparation and settled holds. The exact total energy and angular momentum were conserved at every state. Reversing the presentation order of the mechanical, relay, and witness records changed zero predictions. For example, the pair `2a545d5c0c07` and `f43662e14193` began with rotor inventories (98,26) and (98,−8) and exchanged a packet (44,−12). Both ended at (54,38) and (142,−20), with total (196,18). Guide angular onsets exchanged between witness marks 5 and 7. The source-A angular onset was mark 2 at the near station and mark 5 at the far station in both routes.

## Coupling and optical derivation

For the supplied collinear boost, local stress moments (E,P,S) transform with the matrix below, divided by 9. A normalized linear directional response (1,α,β) must be a left eigenrow with weight 9 for the +x null covector. The square of its scale is supplied by the local Lorentz kinematics.

```text
 25  -40   16
-20   41  -20
 16  -40   25

25 − 20α + 16β = 81
16 − 20α + 25β = 81β
```

Solving these two coefficient equations gives α=−2 and β=1. Substitution satisfies the remaining momentum equation. Direction reversal flips α. The optical bond variation across the two parallel pitch lanes is therefore computed from the difference of 2κ(E−2sP+S) between the lanes, where s is the travel direction. The stationary clock normalization uses −κ(E+S) with the previous Ramsey and decay gains. No independent optical current strength was adjusted.

For the local guide geometry, the pulse contribution is 3κe to the even turn and −18κj to the reciprocal half-difference. At e=6|j| the two terms cancel in just one direction, for any nonzero j. The primary pair IDs `b7784a264076`/ `4584c0f76dde` and `29f0f3385992`/ `e489b9d9a11b` hit e=36 and j=−6. Their entire −x traces are identical across their matched routes. Both clocks and the +x ray still registered the route. A separate post-reveal analysis of the primary run found that the reciprocal half-difference also distinguished those pairs. The new holdout registered that criterion before its records and forecasts were issued.

Both conserved optical rivals, α=0 and α=−1, missed all 1,521 primary observations with a nonzero reciprocal contrast. Eight energy-matched zero-torque controls preserved the two clock traces and had zero reciprocal half-difference. The field sampler used the graph's opaque parent links and the supplied common witness ordering. The independent benchmark computed delayed observations from indexed source histories. Its schedules and observations stayed in the sealed synthetic vault, with no external custodian.

## Interpretation

The relative momentum coefficient follows within the normalized, locally null-covariant linear response class. Angular-momentum conservation alone permits the rivals. The graph, relay topology and weights, Lorentz boost rule, stress cancellation, optical bond normalization and independent angular axes are supplied. Relay records transmit a passive readout; their dynamics carries no additional modeled field energy or momentum. The experiment therefore establishes a conditional coupling and a causal transfer check in a supported graph. An autonomous model of the support and the gravity field, including exchange of field momentum and the origin of the null-covariance condition, remains open.

| Area | Evidence or supplied law | Open discriminating test |
| --- | --- | --- |
| Mechanics | Exact transfer and tracked spin change | Yielding guide support with recoil and torsional radiation |
| Relativity | One supplied local boost law fixes the covariant optical coefficient | Resolve the same transfer in a changed observation frame |
| Quantum matter and measurement | Calibrated Ramsey and decay shifts | Predict trial distributions from a microscopic probe response |
| Electromagnetism | Linear optical bond response and reciprocal turn | Polarized wave transmission through the same graph |
| Strong interactions | No dynamics in this checkpoint | Torque transfer across a bound many-body carrier |
| Weak interactions | Decay enters as an instrument model | Common prediction for independently modeled decay channels |
| Statistical and many-body physics | Deterministic event records | Reliability with finite counts and incomplete guide visibility |
| Condensed matter | Specified inertial and support reservoir | A material model of the support energy and stress |
| Fluids | Specified guided transfer | Torque redistribution in an independently modeled fluid |
| Plasma | No plasma dynamics in this checkpoint | Separate refractive and geometry-induced reciprocal bending |
| Gravity | Conditional current coefficient and finite causal guide propagation | Transfer momentum to a propagating field with a conserved joint ledger |
| Astrophysics | No measured source in this checkpoint | Finite lens observations with known source motion |
| Cosmology | No expanding background in this checkpoint | Clock and optical transfer on a changing causal graph |

## Verification and replay

Lean 4.19.0 checked inventory conservation, mirrored torque, endpoint equality, coefficient uniqueness, the absence of early relay delivery, and the one-ray null with nonzero reciprocal response. Z3 4.13.3.0 checked coefficient uniqueness and consistency, the mechanical transfer obstruction, the allowed half-strength rival, the endpoint bypass, and the difference between shared and directional angular offsets. The hit/miss counts and chronology are reproducible computations on the frozen data.

Verify the ZIP checksum, extract the archive into a clean directory, and run `bash LAW-0070/verify.sh` with Python 3.12.16, Matplotlib 3.10.8, Lean 4.19.0 and the system `libz3`. Set `LEAN` to the Lean executable if needed. The replay regenerates both sets of apparatus records, predictions, target files and scores and verifies their committed hashes. It compares the summaries and figure byte for byte. The replay package contains code, hashes and aggregate reports. The original public and forecast ZIP files remain available in their respective forecast commits. [Replay package](../../archives/LAW-0070-replay.zip) · [Checksum](../../archives/LAW-0070-replay.sha256)
