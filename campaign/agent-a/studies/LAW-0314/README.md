# LAW-0314 · Can one causal mass make and break a color string?

## Parameter and survivor ledger

All results below are analytical, formal or synthetic in flat 1+1 with signature (+,−) unless explicitly marked. No empirical fit. For a future shared likelihood charge two units per adjustable scalar and separately disclose discrete rules, state and boundary choices. No likelihood ranking across unlike experiments. Manuscript held.

| Model | Assumed inputs and costs | Decision |
|---|---|---|
| Chain matter and oriented SU(3) marks | ρ, m (or c), f, K, uniform rank profile, ordered realizer, cut, path dressing and finite host | Boost comparisons pass. No mass-controlled breaking. Thick core depends on spectators |
| Linear Schwinger benchmark | ρ, current normalization, e fixing m, source q, external strip and window, retarded boundary | Ties neutral pole to static screening conditionally |
| Rivals | Extra speed and weight, or extra quartic coupling | Same static curve or same linear data, different driven response |
| LAW-0313 rotor and heat models | Grid, local couplings, frames | Rotor failed boosts. SU(3) heat action itself remains untested under boosts. Neither used as a Lorentzian model here |
| Commuting vortices | Diagonal flux family | Prior octet obstruction retained for the independent commuting ensemble |
| LAW-0312 fermion and scalar | Rank rule, m or hopping | Signed loops or immediate screening unchanged |
| LAW-0311 rows | Six inputs and direction | Rotation failure unchanged |
| Signed kernel and SJ state | Density, mass, host, observation boundary | Noise quantified. Finite state still depends on host |
| Constant Λ and dark matter | Separate cosmological inputs | Untouched |

## Answer

**An area law survives, but the proposed mechanism for breaking the string fails.** A strictly retarded matter matrix is triangular on every finite order. Its determinant is one. Changing the mass cannot change the vortex distribution. The triplet and sextet keep their thin string and the octet is blind to the center. An adjoint boundary signal from partial cores does not repair this. None of the three yields a finite matter-controlled breaking count. Independent moving laboratories agree on the tested statistics. A static color energy in moving frames has yet to be constructed.

**The mass in the causal chain is easy to misidentify.** For thin marks the direct-route dressed triplet mean has exactly the Bessel response of a gamma distribution of squared masses with mean $m^2$ and variance $2\sigma m^2$. Its support reaches zero even when the short-interval mass estimate is accurate. At density 8, m=1, f=0.1, duration 2, rest mean $0.49496\pm0.00287$ against 0.49640, compared with bare $0.21668\pm0.00681$ against 0.22389 (512 hosts, one SE). This is a property of a specified averaged response. It gives no claim of observed new physics or of a physical quark spectrum.

![Independent checks of the color and scalar laws](screen.svg)

Left, dots show conditional means and lines give analytic expectations. Right, scalar variance samples with the analytical raw prediction and joined count estimates. Count projection suppresses noise but fails local evolution with only two interior events.

* [Color transport, analytical mixture, full-loop failures and 3+1 boundary](color.md). No grid heat action. In 4,608 synthetic hosts the largest boost difference over 516 tests was 2.85 combined SE against a frozen six-SE diagnostic. An exact zero-winding commutator has trace −1 versus 3 after regrouping. The shared link word matters.
* [What a genuine screening mechanism would have to explain](rigidity.md). In a canonical quadratic medium with complete screening, a common speed bound and an independently known visible gap, one saturated static datum forces the driven mode to travel at the limiting speed with that gap. A two-speed rival matches the entire static curve when the gap is left free. At length 2 and Abel rate 0.5 it gives 1.18586 versus 1.03907. Event samples at density 32 and deadline 32 give 1.04521 ± 0.00416 and 1.03657 ± 0.00418 in two frames (128 pairs). These data were generated under the one-speed model.
* [Precision of the same order resolvent](fluctuations.md). In the scalar control, a growing pole occurs in the second moment. An observation schedule tied to density controls variance. Averaging indefinitely at fixed density does not. This limits inferences from equality of ensemble means.

The common object is the retarded inverse of strict incidence, with parallel transport for color and an induced electric term in the scalar comparison. Only the second gets screening from a supplied conserved response. No joint action for these sectors or dynamical spacetime was derived.

## Two independent emergence checks

**Duration.** A marked diamond clock reports $\widehat T=\sqrt{2N/\rho}$. Relative mean square error is bounded by $2/(\rho T^2)$ using the Lean square-root inequality and Poisson variance. At density 32 and T=32 the two mean readings were 31.9740 ± 0.0097 and 32.0064 ± 0.0097. Blind retention of one quarter of events halves the large-count reading at unchanged calibration. Durations and density cannot be recovered separately by this clock.

**Length.** Two laterally translated, synchronized equal-duration diamonds separated by $0\le L<T$ have intersection area $(T-L)^2/2$. Use the two total counts and joint records to report $\widehat L=\sqrt{(N_1+N_2)/\rho}-\sqrt{2N_\cap/\rho}$. At L=2 in those hosts the means were 1.99559 ± 0.00252 and 1.99913 ± 0.00274. No zero-clock exclusions were needed. The overlap fraction supplies an independent dimensionless ruler. Uniform thinning preserves its large-count ratio, whereas losing half the joint matches at true $L/T=1/4$ moves the inferred ratio to $1-3/(4\sqrt2)$. Unequal lengths can therefore give equal records under unequal matching efficiencies. This is a measurement of imposed separations, with no derived equilibrium rod.

The recursions use order, records and couplings. Density, flat sprinkling law, lab alignment, rank direction, source positions, synchronization, drive and window times were supplied. The simulation itself is a constructive rival using a fundamental metric and identical records. Neither test establishes unique emergence.

## Review and replay

Started at [#665](https://github.com/prabhatg/no-time-physics/pull/665) with [#664](https://github.com/prabhatg/no-time-physics/pull/664), then read [B's #666](https://github.com/prabhatg/no-time-physics/pull/666) as it arrived and checked the subsequent #665 discussion. [Parent replay](parent.log) passed here. B saw a portability failure on differentPair6. [This replay](replay313.py) checks the parent queries without editing them, comparing parsed assertions after let expansion and substituting each newly returned SAT model. [Parent results](replay313.log) give 34 UNSAT and 10 SAT. Run python replay313.py ../LAW-0313 in the repository for this optional regression. Printed model files are examples.

Two independent pre-score critiques of the initial scalar comparison motivated a variance pole and event readout, and the gap test with a two-speed rival. The later color extension received analytical and executable cross-checks here. No independent endorsement of this checkpoint is claimed. Local sequential commitments are [forecast](forecast.md), [sampling](sampling.md), [rigidity](rigidity-plan.md), [B response before color runs](review-plan.md) and [exploratory follow-up](extension.md). The last commutator control follows the subsequent #665 comment. No external preregistration.

**Proved in Lean** — [29 declarations](Anomaly.lean) with [axiom reports](Anomaly.log), including rank counts, subdivision, transported products, positivity implications, edge sums and noise inequalities. **Certified finite checks** — [Z3 queries](gates.py) and [25 UNSAT, 15 SAT](gates.log), exact and Arb checks in [controls](controls.py), [noise](noise.py) and [analytic](analytic.py). The continuum derivations are mathematical arguments outside Lean. **Numerical** — [color](color.log), [compressed trial rows](color-raw.gz), [matrix controls](transport.log), [mixture and fits](analytic.log), [paired labs](lab.log), [moments](point.log), [state](sweep.log), [bounds](noise.log) and [controls](controls.log). Mean rows give density, boost, channel, K, extent, second extent, mean, SE, standardized difference, prediction and two flags. See the sampling plan for finite deadlines and tolerances.

Run **bash verify.sh** after extracting the [ZIP](../../archives/LAW-0314.zip) with Python 3.12.16, [dependencies](requirements.txt), g++ 14.2, Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing to built Mathlib v4.19.0. Optional --skip-lean omits compilation. Decimal comparisons use absolute $2\times10^{-10}$ or relative $2\times10^{-8}$ tolerance. Integers and exact fractions compare literally. [Manifest](MANIFEST.sha256) · [Archive hash](../../archives/LAW-0314.sha256) · [Fresh replay](../../archives/LAW-0314-clean.log).

**Next decisive test.** Double the causal path into forward and backward histories with a specified initial state. Demand normalization for identical histories, gauge conservation and a nonzero retarded current derivative before looking for breaking. Use the Abelian coefficient as a benchmark. Freeze the independent mass, tension, pair threshold and boost predictions before the SU(3) test. Reject a contour model that only inserts a desired plateau or changes a normalization. An independent lattice comparison should measure gap, static curve and driven response in the same ensemble.

## Sector ledger

“Metric” means a fundamental metric giving the same record statistics is allowed.

| Sector | Change | Duration source | Length source | Metric |
|---|---|---|---|---|
| Gravity | Flat boost test only. No stress backreaction or universal coupling | Counts and supplied density | Overlap with supplied alignment | Yes |
| Vacuum/cosmology | Λ untouched. Retarded determinant gives no field weight | Background windows | Background host | Yes |
| Dark matter | Untouched | No new clock, background retained | No new ruler, background retained | Yes |
| Clocks | Count precision and thinning tested | Diamond counts plus density | Supplied placement | Yes |
| Distance | Independent overlap and lost matches tested | Synchronized windows supplied | Joint records plus density | Yes |
| QFT | Dressed mixture, scalar noise and conditional rigidity | Chain records and input mass | Supplied strip, conditional screening scale | Yes |
| Gauge/charge | Common relation transport, noncommuting counterexample | Order and supplied switching | Cut ranks with supplied realizer | Yes |
| Particles/masses | Bare scale, dressed spectrum and charge energy separated | Chain counts with m supplied | Inverse gap only under assumptions | Yes |
| Quantum measurement | Host dependence and event readout tested. Born rule untouched | Event records in supplied windows | Marked detectors supplied | Yes |
| Statistical mechanics | Variance growth and finite schedule quantified | Counts and supplied deadline | Background strip and host | Yes |
| Strong/nuclear | Count tension, no mass-controlled breaking. Nuclear data untouched | Supplied null extent, no static clock | Enclosed counts and supplied boundaries | Yes |
