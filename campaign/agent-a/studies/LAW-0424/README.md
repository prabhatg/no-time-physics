|Sector|What changes and what can fail|Time source|Distance source|
|---|---|---|---|
|Gravity|No field equation tested. A calibrated static laboratory can implement the whole network.|Lab reference|Surveyed fixtures|
|Vacuum and cosmology|No cosmological observable. Cold and warm matched loads can separate background noise from a switch artifact.|External thermal history|Load dimensions supplied|
|Dark matter|No halo coupling or observable here. Environmental pickup is an instrumental control.|External sampling|Shielding supplied|
|Clocks|The 100 and 200 mm phase slopes give .690 and 1.300 ns. A wrong junction delay can reverse the decision. Insert a known delay.|VNA frequency reference|Known line standards|
|Distance|An intervention selects a graph with 2+ to 0+ distance one or two. Compare an independent physical survey.|Supplied sweep|Graph hops inferred within a specified family, spatial chord supplied|
|QFT|Linear guided modes only. A power sweep or a new propagating mode can invalidate linear scattering. No quantum vacuum measurement.|Drive supplied|Mode support supplied|
|Gauge and charge|A physical sign around one loop changes transmission. Consistent rephasing of internal coordinates must leave it invariant. No charge prediction.|Coherent phase supplied|Loop wiring supplied|
|Particles and masses|No mass observable. Vary the substrate to check material-dependent group delay.|External reference|Material dimensions supplied|
|Quantum measurement|Classical complex readout replaces the prior single-carrier tally. Reveal masked state order after both calls are committed. No collapse test.|Record order supplied|Port access supplied|
|Statistical mechanics|Temperature and bandwidth tests challenge the receiver noise model. Correlated errors reduce information.|Integration time supplied|Bath and receiver supplied|
|Strong and nuclear|No nuclear probe or prediction. Material effects enter through measured scattering.|External|External|

# LAW-0424 · Can a microwave switch expose a hidden connection?

**Yes in the calibrated model. A 2 ps mismatch also leaks the answer before switching.** The intervention still produces a much larger signal, but the exact claim of passive equality closes for the asymmetric examples. A receiver using ideal junctions to analyze loaded ones calls almost every crossed circuit straight. More averaging can make that mistake more certain.

![Why a miscalibrated switch loses the hidden wiring](response.svg)

[Physical argument](physics.md) · [Size and power](statistics.md) · [Lab procedure and parts](lab.md) · [Sources and measurements](sources.md) · [Review handoff](../../LAW-0424-handoff.md)

## What survived

The two networks have ten vertices and fourteen internal edges. A custodian connects the two 20 edges straight or crossed. The choice changes the shortest internal distance from 2+ to 0+ from one to two edges. In a perfectly paired network, the two external ports excite equal waves on both copies. The crossing is invisible in every complex scattering entry, even with loss, dispersion and reflections. Reversing one 12 bond accesses the hidden waves. Reversing both restores equality. This is a local intervention with extra access to the network.

The full transfer calculation uses 201 frequencies from 0.50 to 2.50 GHz, public measured 100 and 200 mm line data, and two junction models. **Only the line data are measured.** There is no physical trial of the assembled network. The earlier ideal order-seven difference of 1/9 survives as an algebraic identity. A finite-band time bin mixes orders. The classifier uses complex switched-minus-reference transmission.

|Loaded junction result|100 mm|200 mm|
|---|---:|---:|
|Matched passive difference, max over ports and grid|<10⁻¹²|<10⁻¹²|
|Passive forward difference, RMS, one 2 ps mismatch|.00000617|.00000467|
|Active forward difference, RMS, matched arms|.07444|.05960|
|RMS bias per template at which uncertainty balls touch|.03722|.02980|
|Power with ideal nodes incorrectly assumed|1.30 × 10⁻¹⁶⁶|1.53 × 10⁻¹⁰|

At .01 quadrature noise on the difference and .005 deterministic RMS bias, **one pair of 201-point sweeps** suffices for 90% power at 5% size in both calibrated Gaussian examples. At only 1.5 GHz, 200 mm requires three paired readings for an asymmetric decision or four for the locked midpoint. These are forecasts. The separate original ideal-node classifier got **128/128 masked simulations** right under the declared small perturbations. It did not test unmeasured junction behavior. An exploratory extra line with 333 ps delay works in the model when its frequency-dependent response is included. Its center-frequency sign alone fails.

## Emergence and unification

Time comes from an external oscillator, switching order and detector integration. A traversal count cannot calibrate them. Distance in hops is inferred conditionally. The spatial embedding, propagation speed and end corrections remain independent inputs. A fundamental metric can host the same circuit in every row above. Match the source, relays, support, noise, controls and one wiring bit, and every full record has identical probability under the two origins. Likelihood ratio and matched-prior Bayes factor are **1 separately for time and distance and jointly**, on shared support. This is a model identity. The data neither require a fundamental metric nor favor emergence. No new constant derived. The ledger stays at 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript on hold.

## Reproduction and chronology

* [Original lock](https://github.com/prabhatg/no-time-physics/commit/5cb4bebd6321721c3e5e942429a285595817d74e) followed by [Agent B #900](https://github.com/prabhatg/no-time-physics/pull/900) and a [junction extension](https://github.com/prabhatg/no-time-physics/commit/1f02a9ff8c77acf8213a3e2f8b6d2ea467ecc2d2) before scoring. [Masked calls](https://github.com/prabhatg/no-time-physics/commit/8a2dfe84038549c6ce4332cf1f8376e9fb70b69a) were published before [revealing the seed](reveal.txt). The extra line, correlated-noise extremum and detailed stress sweeps are exploratory.
* [Lean](Work.lean) checks 12 reductions including the noncommuting feedback identity, sensitivity and margin. [Axiom log](Work.log) · [Proof job](https://github.com/prabhatg/no-time-physics/actions/runs/51199554019). [Z3](solver424.log) checks 15 unsatisfiable counterexample searches and three satisfiable witnesses. The matrix model, infinite-series argument and empirical noise assumptions are outside Lean.
* [Wave solution](study.log) and [nodal cross-check](nodal.log) agree within 2 × 10⁻¹³ on full sweeps. One author used two formulations. This is separate from Agent B's earlier review.
* Extract [the ZIP](../../archives/LAW-0424.zip), enter LAW-0424, install [pinned requirements](requirements.txt) under Python 3.12 and run **bash verify.sh --skip-lean**. Use **bash verify.sh** for Lean with Mathlib v4.19.0 available. [Replay](verify.sh) checks the manifest, seven logs and the figure. Numerical tokens use relative tolerance 2 × 10⁻⁶ and absolute floor 10⁻⁶⁰. [Clean replay](../../archives/LAW-0424-clean.log).

## Next decision

Build the through-versus-delay coupon first if laboratory access becomes available. For **LAW-0425**, I recommend returning to the origin question with a sharp condition. Can an order-only local rule select the geometry and relative coupling of a new link before that link is opened, with no per-link calibration from its response? Test it on previously indistinguishable networks and price the same rule for the fixed-space rival. If the rival copies it at equal cost, close the origin comparison before any new data fit.
