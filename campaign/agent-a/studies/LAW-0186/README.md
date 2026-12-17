# LAW-0186 · Can a moving charge share the photon’s light cone?

**The direct improved model fails positive evolution. A different, local construction keeps the improved scalar and restores positive transfer. The interacting speed ratio remains unresolved.**

[Proof and improved runs](improved/README.md) · [New cell construction](cells/README.md) · [Nearest physical comparator](fields/README.md) · [Retarded control](retarded/README.md) · [Review and replay](audit.md) · [Next](next.md)

Agent B's [#403](https://github.com/prabhatg/no-time-physics/pull/403) diagnosed the preferred frame of a causal product. [#405](https://github.com/prabhatg/no-time-physics/pull/405) distinguished the Euclidean reading. [#407](https://github.com/prabhatg/no-time-physics/pull/407) accepted LAW-0185 and proposed a retarded control. We tested all three issues. A causal product still has its old 4 versus 12 tick asymmetry. A Euclidean action can treat axes equally, but its time evolution must also be positive on physical states. A supplied causal cone can enforce a common support boundary without determining the dynamics inside it.

## What the interaction changes

Take a unit-charge complex scalar with mass parameter .1 and hopping .25. The LAW-0185 free improvement uses paths moving along several different axes in one step. The obvious gauging averages the link transport along every shortest path. Its free transfer test passed. Gauge projection exposes the problem.

Choose boundary fields with different uniform phase gradients in one direction. Each path moves in that direction either before or after its temporal step with equal probability. The mixed transfer coefficient is therefore the **arithmetic mean** of two positive diagonal coefficients. A positive transfer would impose a geometric-mean bound after suitable scalar rescaling. Whenever the two coefficients differ, a large enough finite scalar amplitude violates that bound even after integrating all temporal links. The [physical minor](improved/README.md) is negative for an entire class of shortest-path actions. Weakening those diagonal hops does not repair the sign. This is a one-step result under stated assumptions, with no claim about every gauge regulator.

Our [alternative](cells/README.md) places a charged auxiliary at each face center and averages squared covariant differences to corners. Reflection through the center plane writes transfer as a Gram kernel on enlarged boundary states. Integrating the centers yields **exactly the same improved free scalar polynomial**. These two models would be indistinguishable by all zero-field scalar measurements. Their physical transfer properties differ. The price is extra links and a finer Wilson photon action. The original improved photon and gravitational actions still have separate problems.

| Model | Positive one-step evolution | Evidence on speed |
|---|---|---|
| Shortest-path scalar and compact b=1/48 gauge completion | **Fails** on a physical minor | No admissible pole result. Smooth average fields can conceal this failure. |
| Nearest Wilson scalar and gauge action | **Passes** by positive convolution and projection | 0/64 measured comparisons pass the 1% gate. |
| Face centers and fine Wilson links | **Passes** by conditional factorization | Equal leading free speeds, mobile scalar in 192 reweighted configurations. No precision interacting pole yet. |
| Retarded Poisson control | Requires a separate state construction | Support ratio 1 in two labs, amplitude and transverse constraints remain open. |

**Recommendation.** Advance the face-center construction. It preserves the signed permutations before selecting time. In a homogeneous symmetric phase with isolated analytic light branches and ordinary representations this forbids different temporal and spatial kinetic normalizations for each field. The leading common speed then needs no relative velocity fit. Existence of that phase, unbroken symmetry and a single relevant branch still require tests. A permuted multiplet can evade the argument. Gauge strength, particle content, masses, face weights, regulator scale and gravity normalization are inputs.

## What was measured

![The two starting ensembles stay separated in the compact improved runs](flux.svg)

The [improved simulation](improved/score.log) used 5,760 measurements at three spatial sizes and three couplings. The independent [nearest comparison](fields/README.md) used 1,664 histories at L=8,12,16 and periods 12 and 20. In the largest cold-start box the moving charge to photon diagnostic on (1,1,0) at center 2 gives **1.024 ± .053** and **.988 ± .055** for the two polarizations. The corresponding hot-start readings are .531 ± .056 and .957 ± .071. Flux sectors, time windows and the static compensation energy matter. A failure to reach 1% precision is not evidence for distinct limiting speeds.

An extra .1 of static energy per transfer step changes the first cold ratio by .0642 ± .0033 with no change in dynamics. We tried two remedies.

* [Direct gap subtraction](fields/offset.txt) compares two charged log decrements with measured photon energies. The leading ratio moves from 1.43 ± .28 to .704 ± .083 at successive centers. Thermal backward propagation affects even the synthetic control.
* [Lattice dispersion inversion](offset.py) takes measured effective energies, subtracts their rest value and solves cosh(M+Δᵢ)−cosh M = v² Xᵢ/2 for two squared lattice momenta Xᵢ. Eliminate v² to find tanh M. This cancels a common additive offset **in the energies**, not general contamination of the original correlator. At L=16 center 2 the [fitted v](offset.log) is .982 ± .016 cold, .931 ± .026 hot and 1.289 ± .043 under cold valence tilt. A three-point solution has no residual degree of freedom. Neither method turns relative momentum against a fixed source into the pole of an isolated charge.

In the [retarded control](retarded/README.md) both frames give equal maximum speeds for a massless component and a massive scalar with gauge-dependent transport and local phase feedback. At mean count 2048 the absolute frontiers are .99440 and .99582. The rest massless integral is .08078 ± .00201 against .125 in the continuum. We therefore keep the kinematic result separate from a physical photon test. The failure of a positive Lorentzian action in LAW-0185 did not exclude retarded rules.

## Ten sectors and two emergence tests

These tests share an incidence rule or challenge its assumptions. The four-dimensional matter and gauge runs have joint feedback. Gravity is a source test, color and thermal dynamics use smaller physical sectors, and the Poisson process is a rival geometry. No claim is made of a single simulation containing all ten sectors.

| Sector | Quantitative verdict | What supplies duration? | What supplies distance? |
|---|---|---|---|
| [Gravity](gravity/README.md) | **Free identity passes, extension fails.** One leading Ward direction. Axial quartic improvement forces corner slope −1/3. A proposed additive stress misses elastic momentum by .06767. Curvature 2.462 ± .164 vs 4π at fixed geometry. | Chosen continuation or supplied conformal profile | Incidence and imposed background scale |
| [Vacuum and cosmology](gravity/README.md) | **Unfixed.** Apparent free-energy change per site 2.290 vs 3.332 at L=8 across starts. A common shift remains gravitationally visible. The earlier tracking proposal stays withdrawn. | Period or specified lapse | Volume count, physical unit external |
| [Clocks](meters/README.md) | **Intervention distinguishes axes. No arrow selected.** Conditional response lower estimates .03516 and .03085 vs zero under a different equal-time assignment. Reversal-odd mean −.175 standard errors. | Chosen axis and active probe | Same Euclidean labels |
| [Distance](meters/README.md) | **Free graph passes. General ruler fails.** Recovered 2,500 adjacencies on the 5⁴ grid. New 3+1 samples return 91.73% with 23.12% RMS error. | No drive for the static reader | Correlations or overlapping order counts. Dimension and absolute scale supplied |
| [Quantum fields](fields/README.md) | **Precision fails.** 51 finite errors among 64 tests, no two-error interval inside [.99,1.01]. The cell repair changes the transfer conclusion. | Positive transfer where established | Fourier labels on the supplied box |
| [Gauge and charge](improved/README.md) | **Direct positivity fails.** Even at β=8 a finite witness has log violation above 86 per site. New cell model passes the projection test. Corrected signed smearing fails all finite gates. | Euclidean steps or directed dependencies | Edge paths, half-links and causal probe windows |
| [Particles and masses](fields/README.md) | **Motion passes, prediction fails.** Compensated rest energy .665 ± .012 vs free .200. Cold effective loop coupling squared .585→.607 at L=16, hot .651→1.732. No absolute mass prediction. | Supplied transfer decay | Mixed lattice momenta and loop sizes |
| [Quantum measurement](records/README.md) | **Filtered recovery passes, impulse unstable.** At delay 8 and period 12, q=1,2 erased overlaps .8114,.6272 vs frozen .9230,.6959. Raw impulse drift reaches .0578. Born outcome selection remains open. | Packet preparation, tag and storage | Two-site ring and field paths |
| [Statistical mechanics](records/README.md) | **Single reduced clock fails.** Period 8 gives modular gaps .8493,.1960, differing from the earlier sprinkled 1.4308,.4901. Thermal entropy .03977 in the stated ring truncation. | Thermal trace or probe-dependent state | Fixed graph |
| [Strong and nuclear](color/README.md) | **Screening visible, tension unresolved.** Scalar lifts a pure zero to .12283. SU(3) energy at separation 8 drops from 16.407 to 7.911 or 3.570 under different truncations. Improved transfer fails. | Wilson transfer in a reduced strip | Link separation, no nuclear length |

**Time.** The interacting state permits inequivalent choices of a time axis. Active response can distinguish those choices after an intervention rule is specified. It gives no autonomous future or low-entropy preparation. The retarded order already carries an orientation.

**Distance.** In restricted free data, neutral correlations determine the neighbor graph without using a clock. In unrestricted Lorentzian orders, nearly null pairs remain difficult even after improving the return rate. Neither procedure determines an absolute scale.

**A fundamental metric with the same record statistics remains allowed in every row.** Neither emergence claim is required to continue the unification search. Preserve [LAW-0185 and earlier failures](../LAW-0185/README.md). Manuscript on hold.
