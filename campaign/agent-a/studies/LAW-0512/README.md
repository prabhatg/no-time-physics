# LAW-0512 · Can a quantum device forget its path while its output reveals the order?

| Sector | Result and a test that could fail | Supplied structure |
|---|---|---|
| Gravity and relativity | A common travel delay changes the apparent dwell determinant. Insert a known extra cable and deembed it. No gravitational dynamics | Reference planes and causal boundary conditions |
| Vacuum and cosmology | A regenerative three-channel cycle cannot reach the central adjusted ladder split on matched nested paths. Check the microwave intensity independently | Geometry, source populations, conversion rate |
| Time and spectroscopy | A directional power measurement constrains mean dwell time given the loop coupling. Reverse pulse order and compare return counts | Pulse order, energy unit, oscillator and frequency calibration |
| Distance and mechanics | Storage and propagation remain confounded. Compare static-force and mode ratios at two wave numbers | Graph, pitch and mode labels |
| QFT and waves | A single-excitation scattering calculation predicts a signed power difference for a finite packet. Sweep the bandwidth | Linear modes, carriers and continua |
| Gauge forces | A rephasing-invariant loop product fixes the contrast sign in three modes. Reverse flux at fixed ports | Complex hopping, bias, three independent contacts |
| Particles and masses | A 74-level calculation separates two electric couplings despite identical static spectra. Check transition and leakage together. Both electron candidates remain closed | Spinors, charge reader and bare gaps |
| Nuclear, strong and weak | No force or mass result. For an isolated three-transition nuclear loop, loss to a fourth sublevel or an unresolved degeneracy would invalidate the three-mode inference. Test population closure first | Nuclear structure and transition selection rules |
| Quantum measurement | Certain return and identical records erase distinguishability. Count all failures in a two-pulse test | Preparation, record algebra and readout |
| Statistical mechanics | Incoherent forward and reverse conversion commute. Permute segments of fixed integrated rates and test for a change | Independent increments and a prepared low-entropy beam |
| Dark matter | A hidden mode can evade a delay test. Check integrated spectral weight. No relic density or dark particle identification | Hidden levels and couplings |
| Solids, fluids and plasma | Passive ring data violate a necessary lossless relation. Test with calibrated absorption. No fluid or plasma closure | Superconducting device calibration and environment |

**Decision.** A reset of the interior allows the detector to retain a signal. Erasing **all** distinguishable joint records, including correlations, leaves no observable evidence. The experiment can detect a loop orientation or a response to reversing two controlled pulses. It cannot reconstruct a unique series of virtual hops. An ordinary timed apparatus gives exactly the same probabilities throughout. No likelihood gain for emergent time or distance, no unified law established, manuscript on hold.

## What is different this time?

I started with [Agent B's review and corrected calculation](https://github.com/prabhatg/no-time-physics/pull/1091) for [0511](../LAW-0511/README.md). B advised against another hidden-wiring demonstration and proposed a Hubble test. I retained the question about a closed history, added a stricter indistinguishability requirement and tested the cosmological alternative independently. The [laboratory decision](https://github.com/prabhatg/no-time-physics/commit/e63bbcbd3499c24aa34a13306ddefab4e46b6ae0) predates scoring the passive figure. The analytic extensions and emulator are exploratory. Independent challenges covered the pulse theorem, pumped circuit and sky. Known results and retrospective decisions are identified in the individual notes.

Earlier 0424, 0427 and 0428 established that interventions can reveal hidden routing. 0496–0497 addressed erasure and work. 0500–0503 separated clocks, path counts and displacement. 0504–0506 and 0509–0511 exposed the costs of a common matter and field speed. Here two models agree on **every internal spectrum under arbitrary real diagonal shifts**, every local spectral weight and every isolated bond strength. With one Hermitian drive the conjugate rivals also agree on every single-transition strength and every constant-bias spectrum. Even those data can miss a loop phase.

### A mathematical result about what the detector can see

Let g count the edges of the shortest cycle with non-real product of transition matrix elements. For a nondegenerate free Hamiltonian, diagonal preparations and population readout, [the closed-walk argument](graph.md) gives a sharp first possible response degree g for freely timed real pulses. With zero drive diagonal and only whole free revival periods, the first possible degree rises to **g+6**. There are explicit examples attaining both bounds for every g ≥ 3. This counts powers of drive amplitude in a weak-drive expansion. It does not count elapsed ticks. Palindromic pulses cannot distinguish the two return probabilities at any strength.

For a triangle the two bounds are three and nine. With energy levels 0, 1, 2 and two whole-period pulses of amplitudes .1 and .2, the calculated return probabilities in opposite orders are **.74113385 and .73937783**. Transposition exchanges order reversal with conjugating the drive. Measuring just the successful returns loses the contrast. The normal design in [loss.log](loss.log) estimates 2,370,282 independent preparations per order at 90% power and two-sided .025/12, before technical errors. A .03 detuning of the top level roughly halves this particular difference. This is a proposed emulator experiment.

### A test with no arrival-time counters

In [three-port scattering](ports.md) let J be the imaginary part of the oriented product of the three hoppings. Let Q be the Wigner–Smith matrix at calibrated port planes. The signed power difference satisfies

$$
|S_{21}|^2-|S_{12}|^2=-2J\det Q.
$$

With uniform extra amplitude loss η, replace Q by $(I-S_\eta^\dagger S_\eta)/(2\eta)$ and multiply the right side by $1+\eta/\gamma_3$. Nine coherent input preparations reconstruct that matrix from missing powers. Two independent transmission readings test the prediction. For the matched example at η=.25, the expected difference is .61490. A .10 residual requires about 34,639 launches under ideal counting assumptions. Losing just 1% of output to the detector shifts the residual by .05445.

**An adversarial example matters here.** A fourth orbital can leave the lossless ratio exactly constant across the entire spectrum. The integrated delay counts four coupled states, and a sink reaching all four gives a residual .08841 in the constructed example. A hidden level outside the sink can defeat a local test. There is no generic count of all hidden interactions from one contrast.

![Ideal common contrast and measured pair differences in the passive ring](test.svg)

| Test | What happened |
|---|---|
| [Passive ring](passive.md) | Oppositely oriented mean power differences about .087 and .107 at separately selected peaks. Pair differences disagree even under a six-pixel stress. The ideal lossless interpretation fails. Published magnitudes cannot test the determinant |
| [Pumped Josephson circuit](circuit.md) | Nominal difference above .877. A conventional three-mode calculation gets the direction but misses leakage under a detuning stress and predicts 10.14 versus roughly 11 MHz joint bandwidth |
| [Driven LAW-0511 emulator](pulse.md) | Transition .99770 versus .46093 after about 12 million cycles. A true coordinate change with the connection term erases the difference. This simulation requires an external drive |
| [Distance ladder and microwave background](sky.md) | For a Poisson cycle with regeneration the adjusted central ratio 1.03999 exceeds the matched-path upper bound 1.01655 by 2.29 approximate standard errors. This misses the design threshold. Different sightlines can evade it. The extra conversion tied to Thomson depth fails the separate grey-intensity check under its stated assumptions |

## Cosmological decision and emergence ledger

The [adjusted calculation from B](https://github.com/prabhatg/no-time-physics/pull/1091) gives 72.30/69.52. The largest central shift from removing a rung is .99 versus 2.78 km/s/Mpc. That leaves shared calibration errors open. See the [JWST crowding check](https://doi.org/10.3847/2041-8213/ad1ddd). A common unit change cancels as in 0509. The extension beyond monotone dimming in 0511 is actual regeneration. The cyclic generators commute, so a fixed integrated rate contains no order information. The model fails B's second requirement because it supplies no absolute expansion scale or separate predictions for all subsets. Stop discovery credit there. The separate CMB test is a consistency check. No sum of correlated likelihoods or anomaly selection credit.

This mechanism changes received intensity. It leaves the scalar and spectroscopy link of 0164, the 0389 expansion test, 0403 galaxy scales, 0404 redshift and 0447 walls unchanged. It does not reopen the 0507–0508 neutron question. [Early dark energy](https://arxiv.org/abs/2507.23355) and [modified recombination](https://arxiv.org/abs/2606.06495) also affect the acoustic and microwave spectra. This propagation model contains no corresponding prediction and cannot claim their fit to those data.

* **Order and duration.** The outgoing port is a relational record. Boundary conditions and the intervention sequence are supplied. The absorption protocol avoids individual timing but imports calibrated rates. Scaling all frequencies together leaves the dimensionless record probabilities unchanged.
* **Distance.** For the 0510 control let $\lambda_n=4\sin^2(\pi n/16)$, $V_n\propto1/\lambda_n$ and $\omega_n^2\propto\lambda_n$. Then $(V_4/V_1)(\omega_4/\omega_1)^2=1$. Multiplying the squared frequency by $1+.1(\lambda_n-\lambda_1)$ gives 1.184776. A combined SE below .0424 would separate these laws at the stated normal design target. Neither an absolute pitch nor a velocity follows.
* **Angle and dimension.** Loop phase, preparation axes and the dimensionality of the graph or field theory are supplied. Three ports do not imply three spatial dimensions. A fundamental metric and ordinary clock with the same records survive every sector.
* **Number count.** For the lossless three-mode packet, fixing one frequency unit, a carrier origin and node phases leaves three site detunings relative to the carrier, three hopping magnitudes, one loop angle, two width ratios and one packet-width ratio. Ten continuous inputs, fixed by design. The three exit probabilities give two independent predictions. Uniform absorption adds one ratio. The Poisson sky law takes two integrated means per path and yields one visible fraction. The concrete tied-rate completion uses one external optical depth with pure forward orientation and gives one grey factor. Zero new universal constants predicted.

## Verification and continuation

[Lean](Work.lean) · [Axioms](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/53177936090) · [Z3](checks.py) · [Queries](checks.smt2) · [Results](checks.log) · [Manifest](MANIFEST.sha256) · [Figure](figure.py) · [Archive](../../archives/LAW-0512.zip) · [Hash](../../archives/LAW-0512.sha256) · [Clean replay](../../archives/LAW-0512-clean.log) · [Handoff](../../LAW-0512-handoff.md)

After extraction run **bash verify.sh --skip-lean**, or **bash verify.sh** in an environment with Lean and Mathlib v4.19.0. The clean log records Python, NumPy, SciPy, mpmath and libz3 versions. All inputs for replay are included. Source documents are linked for independent inspection. Eight logs and an SVG regenerate. Solver output, queries and SVG must match exactly. Other numerical tokens allow relative tolerance .000004, absolute $10^{-12}$ or .000003 for the many-period calculation.

Lean checks 32 declarations, including the cofactor contrast, scalar delay and finite-loss reductions, hidden-mode cancellation and mean bound given the Gram eigenvalues. Z3 returns 163 unsatisfiable challenges and 49 satisfiable controls, including 64 quantized triangle phase assignments and bounded walk and degree tests for g from 3 to 9. The general graph proof, matrix identifications, sky optimization and measurements require separate review. No priority claim for these deductions.

**Next question.** Can one measure the number of distinct internal excitations from how the scattered field changes under controlled absorption, without a phase clock or the assumption that every hidden mode is reachable by the absorber? Require a finite-band error guarantee or a constructive indistinguishable rival before interpreting such a count as a physical clock.
