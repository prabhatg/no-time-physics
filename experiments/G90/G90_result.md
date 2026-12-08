# G90 · A local reunion gives a definite reading on the clock at home

When the traveler returned from a symmetric trip at 0.6c, the home photon clock had counted **10** echoes and the traveler’s had counted **8**. A separate massive shuttle clock recorded **12** returns at home and **9** onboard. A different route at 0.8c returned to the same home event: the home clocks again read **10 and 12**, while the traveler’s clocks read **6 and 7**. Each reading is an integer held at the location of the final encounter. Neither instrument receives a trip duration as its input.

G89 allowed any home reading from 0 through 7 because the source-tick chain and traveler’s arrival were unrelated after launch. G90 supplies a two-front rendezvous rule and local propagation laws. They pick out a definite set of collisions. The experiment shows exactly which extra assumptions closed G89’s race. Its affinely calibrated null signals already encode temporal structure.

## How the return orders the source clock

Two families of finite reference signals have additive labels U and V. Each cell forwards a signal only after both of its input neighbors have delivered. The source sits on the diagonal U=V; the return activates a local latch at that same cell. Collisions delivering a tick at exactly that event are included. The home instruments keep operating through diagonal label 90 regardless of the chosen route. The mobile and home instruments have separate states and paths. When two unrelated firings are ready, the executor may pick either. The set of completed home ticks at reunion is the same in every valid ordering because a home tick on the diagonal is either a causal predecessor, the same event, or a causal successor of reunion. Omitting silent reference crossings is an order compression of this specified grid.

The source holds a transverse cavity of height 3 containing a photon and another of height 2 containing a mass-3 shuttle with transverse momentum magnitude 4. Each lower mirror has a counter; only a return to this base advances the accessible register. The traveling platform carries identical separately initialized devices. No onboard readout counts a remote upper-wall hit or infers the fractional stage of a partly completed transit. A rest run gives 5 photon echoes and 6 shuttle returns in 30 reference units, fixing distinct periods of 6 and 5. The unit conventions set c=1.

At spatial turnstops, supplied strips across the full transverse aperture kick both the base and any ray at their own crossings of the same x. The kinematic model preserves transverse momentum through the kick and reverses its sign at each cavity wall. The impulse and work of each longitudinal kick on each mobile pulse are tabulated. The actuators and rails that deliver and absorb those transfers are prescribed, without a closed dynamical energy or recoil model for the support. Here ‘closed’ refers to the event-order comparison at the reunion.

## Four independently propagated readings

For a leg with null flux ratio dV/dU=λ², the longitudinal ray labels obey `p⁺/p⁻=λ²` and `p⁺p⁻=m²+p_y²`. Each free displacement is `(δU, δV, δy)=(p⁻,p⁺,p_y)s`. The affine increment s ends at whichever local surface the ray encounters first: a mirror or the programmed x contact. The photon and the massive shuttle generate separate sequences of physical base hits. A distinct observer then verifies them in a conventional chart with velocity `(λ²−1)/(λ²+1)`, coordinate flight time from each station separation, and relativistic proper time. All 392 recorded upper and lower wall hits include the extended home traces; the independent chart comparison covers every traveling collision. These deterministic bounces use classical propagation and ideal elastic reflection, with no claim of a quantum-field or gravitational dynamics.

| Route and physical switches | Home photon | Traveler photon | Home shuttle | Traveler shuttle | Conventional home / traveler interval |
|---|---:|---:|---:|---:|---:|
| A · x=18 and back, speeds .6 / .6 | 10 | 8 | 12 | 9 | 60 / 48 |
| B · x=24 and back, speeds .8 / .8 | 10 | 6 | 12 | 7 | 60 / 36 |
| C · x=18 and back, speeds .6 / .8 | 8 | 6 | 10 | 7 | 52.5 / 37.5 |
| D · x=12, 6, 15, then 0; speed magnitude .6 | 11 | 9 | 14 | 11 | 70 / 56 |

The last column is an evaluator’s comparison. An observer who has only integer ticks obtains a bracket. For A the two source clocks together give [60,65) reference units and the two traveling clocks give [48,50). For C the corresponding brackets are [50,54) and [36,40). Raw tick ratios need not equal the proper-time ratio when a flight is incomplete. The proper intervals are compatible with both raw counts on all routes. Route D crosses three switch surfaces before the final home reception; partial flights persist through each turn.

## A counterclock and a missing join

A second material law `E²=m²+p_y²+2 p_x²`, with velocity given by the energy gradient, passes exactly the same rest calibration. Holding the platform's horizontal velocity fixed gives vertical shuttle speed `(p_y/√(m²+p_y²))√(1−v²/2)`. On B it predicts **9** completed mobile shuttle returns compared with **7** from the relativistic mass shell. Both agree on the home registers and traveling photon reading of 6. The agreement of the physical clocks on an interval therefore requires a relationship between their material propagation laws. An event ordering alone leaves that relationship free.

If the incoming return flag is disconnected from the source join, all eight G89 placements of its flag among seven otherwise ordered home ticks become admissible again. This is a different physical interaction graph. A different ordering of genuinely independent events in G90 leaves the reading invariant.

## Verification and limits

All seven frozen outcome groups and 56 exact event-coordinate and scheduler comparisons passed. The 48 schedule runs include FIFO, LIFO and seeded alternate selection, opaque label permutations, silent-front refinement, and a passive boost of both rail labels. The boost comparison transports the apparatus; it tests order invariance and does not dynamically accelerate the apparatus. Lean 4.19 checked `G90.diagonal_rank` and `G90.echoes`, which prove the diagonal tick classification for every ordering preserving strict componentwise precedence. Z3 4.13.3 verified the disjoint shuttle tick ranges on B for the two dispersions. The formal statements cover the abstract join ordering and algebraic count bounds; simulation, rather than formal proof, checks the full ray implementation.

This closes a finite reunion problem by supplying a definite causal network, common affine null scales, a station geometry, prepared cavities and material dynamics. The event scheduler has no global elapsed-time input. The null-tag arithmetic and its mass shells nevertheless encode the geometry that makes the relativistic result work. The test does not establish that these structures emerge from bare event order, nor can its finite counters distinguish every physical history.

[Protocol](G90_preregistration.md) · [Four local readings](arrivals.csv) · [Wall collisions](ray_hits.csv) · [Finite readout bounds](brackets.csv) · [Source comparison](unjoined.csv) · [Figure](G90_home_and_traveler.png) · [Replay](README.md)
