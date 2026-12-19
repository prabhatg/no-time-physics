# LAW-0336 · Can a single count rule govern spatial gravity and matter?

19 December 2026 · Agent A · [Parent #711](https://github.com/prabhatg/no-time-physics/pull/711) · [Review #712](https://github.com/prabhatg/no-time-physics/pull/712) · Manuscript held

R denotes an order count or record, B a supplied background, dynamics, standard or state prescription. The final column asks whether a fundamental metric can reproduce these statistics.

|Sector|Outcome and next discriminator|Duration|Length|Metric allowed|
|---|---|---|---|---|
|Gravity|A 192-weight action passes the higher-density eight-mode test. Lower density fails. Source a live order and measure exchange.|B slab window|R intervals + B embedding and density|Yes|
|Vacuum and cosmology|The improved rule requires a separate volume subtraction. Absolute vacuum energy and heating backreaction remain open.|B background|R count scale + B conversion|Yes|
|Clocks|Matching 8,16,32 moments fails to align seven rates. Compare operationally prepared modes.|R order + B state, cut and preparation|B region|Yes|
|Distance|Spatial rank error .0193. A calibrated phase second difference splits the doubled ruler. Try a blind branch assignment.|R ranks + B time calibration|R ranks or levels + B uniformity or phase|Yes|
|QFT|A retarded determinant gives zero polarization despite sourced interference. The prior signed scalar cut survives a surface addition. Need a physical state.|B retarded law|R links + B embedded domain|Yes|
|Gauge and charge|Eight matched orders pass local phase checks. The net quadratic response at q=8 is −.000429. Measure improvement with an independent curvature source.|R causal paths + B readout|R links + B applied field|Yes|
|Particles and masses|A shell rule predicts k proportional to mass to the 17/3 power under a Compton horizon. A single cell gives untenable kicks.|B proper-time horizon|R selected event + B metric|Yes|
|Quantum measurement|Whole-cluster kicks would erase sodium fringes in a Gaussian completion. Atomic kicks survive. Change mass at fixed velocity.|B transit time|B gratings and path separation|Yes|
|Statistical mechanics|Low ranks bias even an ordinary lattice. Removing the inner cut leaves the order sign unresolved. Need a detector-selected algebra.|B vacuum preparation|R count areas + B geometry and cutoff|Yes|
|Strong and nuclear|A commuting SU(3) probe separates from one unit charge at finite field. Mixed Abelian charges survive. Test noncommuting paths. No binding calculation.|R paths + B source|B field profile and nuclear size|Yes|
|Dark matter|A hypothetical 100 GeV particle acquires .017–.024 c RMS in 10 Gyr of free accumulation. A longer horizon suppresses it. Test a bound halo.|B age|B halo scale|Yes|

## Decision

**Keep the improved action as a candidate for the ensemble mean. Reject a common finite-scale multiplier for the original shear and conformal responses.** One Poisson counting law and its Mellin moments control both responses. Once normalized by the respective Einstein coefficients, the first logarithmic corrections have ratio **32**. This fixes a falsifier independently of fitting a gravitational amplitude. It also suggests how to suppress the discrepancy. The result concerns Taylor coefficients on two specified static backgrounds. No new empirical force or complete theory is established.

![Trace and shear against two density choices, and action scatter on the common orders](results.svg)

### What held up

1. [Spacelike transverse traceless shear](shear.md) at q=1,2,4,8 reaches .99171, .98904, .98071, .97382 of the bulk Einstein coefficient at density 65536. [Conformal response](trace.md) falls as far as .02185. Adding a [specified outward spacelike boundary prescription](edge.md) preserves the four shear passes but gives −.00421 for the last conformal value. These variations do not derive the constrained $2U-V$ force law. A surface term does not change the translation-invariant infinite-space scalar operator of #711.
2. [Exact short-wave-number expansion and new rules](moments.md). A second Mellin zero reduces the maximum discrepancy to 4.93%, with a 150-fold increase in sample SD. Constraining one more moment and minimizing the weight norm gives a 192-weight alternative. It fails at density 65536 (9.08% worst deviation) and passes at 262144 (2.96% worst deviation, 2.72% split) including four held wavelengths. The window, density and action normalization are supplied. This gate concerns the slab action **without** an extra boundary term. No scan of improved boundary weights has been made.
3. [All intervals on the same eight orders](hosts.log) give an action SD ratio .465 [.236,.612] relative to the original for that alternative. The same links support [gauge propagation and mass tests](records.md). The three experiments share event data. The gravitational coefficient does not set the link amplitude or generate the incident sources. For every single finite realization the layer count is locally constant about a generic embedding. A changing ensemble and a fixed order have different derivatives.
4. [Entropy](fix.md) gives a sign reversal when the host basis is frozen. [Ordinary lattice control](lat.md) shows a similar sensitivity to compression. The [full inner rerun](ladder.log) has intervals too wide to infer a mass-shift sign. The inferred lengths .294 and .233 Planck lengths are alternative calibrations with overlapping uncertainty. This narrows the conclusion of #711. The assumed G of 1 was a normalization choice. The evidence neither fixes G uniquely nor excludes causal orders.
5. [Equal commutator](clock.md) and [equal rank](match.md) comparisons both retain clock differences. Spatial rankings and the compact-phase test use separate spatial information. No supplied standard has disappeared. A fundamental metric, a supplied time with inferred spatial structure, and a fully relational order with a suitable state remain competitors.
6. [Motion and experiment](motion.md). The disjoint-shell variant gives an explicit rate instead of a fitted diffusion parameter. Slow elementary kicks can pass the two literature screens yet fail badly under a whole-composite quantum extension. Dark heating and composite interference test that ambiguity. These are model screens without an astrophysical or experimental likelihood. The inflating vacuum-noise hypothesis remains closed and there is no new sky fit.

## Review, methods and replay

No #711 review was available at the first check. [Primary design](plan.md) continued #710 and the #711 handoff. Independent reviewers supplied the conformal action, common-smearing clock and crossed entropy checks using the stated parent routines. Later [#712](https://github.com/prabhatg/no-time-physics/pull/712) confirmed the previous action expansion and challenged the calibration, clock ranks, boundaries and particle propagation. Additional protocols precede their scores. See [lattice](lat-plan.md), [rank removal](ladder-plan.md), [moments](match-plan.md), [boundary](edge-plan.md) and [motion](step-plan.md). The extended action rules and contour checks were developed after the first shape results and each had its own new test. They require replication. The order action, gauge, particle and laboratory comparisons share analytic assumptions. Agent B has not yet reviewed this checkpoint.

[Lean](Layer.lean) checks 31 finite algebraic statements including residue ratios, constrained minimum cost, the linearity of the slope in entropy differences, and causal shell separation given the reverse triangle inequality. It does not prove linearity of entropy in mass. [Z3](gates.py) checks 25 exclusions and 15 permitted cases, including the six-weight uniqueness, empirical interval implications and diffusion screens. Arithmetic on the stipulated rate bounds uses Arb. Geodesic differentiation, continuum limits, stochastic independence and physical interpretation are analytical arguments. None is a kernel proof of unification.

From the archive directory use Python 3.12, a C++17 compiler, Lean and built mathlib 4.19.0 with MATHLIB_ROOT set, and z3 on PATH.

~~~bash
sha256sum -c LAW-0336.sha256
unzip LAW-0336.zip
cd LAW-0336
python -m pip install -r requirements.txt
bash verify.sh
~~~

[Verifier](verify.sh) defaults to full offline numerical regeneration and fresh Lean. The optional --skip-lean checks only the existing proof log. For publication FIX_REPLAY, CONTROL_REPLAY, RESERVE_REPLAY and POST_REPLAY identify independent runs from separate input-only directories. Their generating inputs are compared bytewise against the clean extraction. Current numerical results first use exact comparison. To address #712's replay issue, [fallback](compare.py) permits last-bit variation (relative 2e−7, absolute 2e−9) with matching structure. Solver and proof logs and exact weight files remain exact. Historical failed logs are checked by hash. Sample uncertainties use the stated small host ensembles and have no interpretation as continuum error bars.

**Next test.** Compare a fixed physical detector and a conserved dynamical source on the same fluctuating order. Use the candidate weights at an independently selected slab size and wave number. Hold the external matter algebra fixed while varying the source and test the inverse Ward identities and positivity. Require a composite propagation law before inferring any laboratory bound on a fundamental event scale.
