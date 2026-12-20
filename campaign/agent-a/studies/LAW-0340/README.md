# LAW-0340 · Can one causal kernel give local fluctuations and a positive quantum response?

|Sector|Change or failed test|Duration source|Length source|Same-record fundamental metric allowed?|
|---|---|---|---|---|
|Gravity|[Curvature](geometry.md) fixes a nonminimal scalar term. Bare shape selection fails.|Order counts with given density and conformal background|Same inputs|Yes|
|Vacuum and cosmology|[Count term](scales.md) cancels at leading order in the tested action. No residual Λ prediction.|Background box|Background volume|Yes|
|Dark matter|[Species rerun](scales.log) preserves the conditional mass scaling. No new relic.|Supplied expansion|Supplied horizon and spacing|Yes|
|Clocks|[Count clock](records.md) passes, chain misses. The old fixed calibration is closed failed.|Order counts plus density|External box|Yes|
|Distance|[Future intersections](records.md) pass with one anchor and fail near the cone.|No clock used|Order counts plus density and marked anchor|Yes|
|QFT|[Single-order inverse](spectral.md) in two dimensions. [Point fluctuation obstruction](four.md) in four.|Counts for propagation, supplied domain and units|Same inputs plus smearing|Yes|
|Gauge and charge|[Curvature response](gauge.md) distinguishes three covariant paths. No dynamical photon.|Background null coordinates|Background paths and field|Yes|
|Particles and masses|[Stable family](family.md) allows supplied masses. Direct four-dimensional inverse fails positive spectral weight.|Supplied momentum convention|Supplied regulator|Yes|
|Quantum measurement|[Separable input bound](split.md), [corrected dark ports](repair.md), [exterior loss](patch.md)|Ordered gates, external preparation and phase|Record-defined banks, supplied box|Yes|
|Statistical mechanics|[Layer counts](layers.md) show the role of the prior and [input cost](split.md) diverges.|No elapsed time in counts|Supplied ensemble and cut|Yes|
|Strong and nuclear|[1 fm noise screen](scales.md) and noncommuting [transport](gauge.md). No binding calculation.|Supplied field evolution|External fm and paths|Yes|

**Verdict.** A single count rule can have a controlled inverse and quantum covariance on typical flat two-dimensional orders. Its finite predictions are still inaccurate. In four dimensions, a stable averaged equation can fail both the particle spectral test and the single-order locality test. The former has a constructive candidate repair for a smooth target. The latter rules out one fixed scale for the minimal point-reading model over the specified range. These are conditional mathematical results. No new experimental law or unique theory of spacetime follows.

![Response, fixed-length fluctuation and order records](results.svg)

## Shared mechanism

Start from an ordered Poisson sample. Each causal predecessor contributes a binomially smoothed weight of the number of intervening events. The signed strict past matrix C gives $D=I-C$ and $G=D^{-1}$. In two dimensions the same weights give an action through the sum of D on constants at zero mass, retarded transport through G, and a commutator through its antisymmetric part. A unit-triangular circuit gives the conditional matter state and history overlaps. In four dimensions use the same layer construction with dimension-specific coefficients. Neither dimension, an ensemble of orders, ℏ=1, light speed, Newton normalization, the probe coupling, phase standard nor the SJ state is derived. A metric background producing the same order law survives every test.

[First protocol](plan.md) started from [#720](https://github.com/prabhatg/no-time-physics/pull/720) after checking review #719 and the then empty #720 thread. [Agent B #721](https://github.com/prabhatg/no-time-physics/pull/721) arrived during work. [Additional plan](b-plan.md) addresses it separately. The manuscript remains on hold. All data here are synthetic or calculated, with no laboratory samples or fitted experimental parameters.

## Main findings and adversarial checks

1. **Stability and positivity are independent requirements.** In the [Aslanbeigi–Saravani–Sorkin framework](https://arxiv.org/abs/1403.1622), [finite-layer families](family.md) admit a continuum with the infrared limit and no exponentially growing plane waves in both dimensions. The 4D existence proof approximates a smooth target while fixing seven moments and has no practical degree bound. [A second derivation](referee.md) independently checked the transform and cut. It also finds opposite signs at squared masses 2 and 8 for sufficiently close approximants. In 4D every bounded finite-layer profile loses its strict reciprocal as $O(s^{-2})$ at large positive squared momentum s, too fast for any nonzero positive scalar spectral measure. A positive finite SJ covariance cannot remove this obstruction.
2. **A candidate measurement law.** For the smooth 4D target alone, [one derivative at one port](port.md) multiplies the contact-subtracted reciprocal by $1+s/6$. This is the unique linear unit-intercept factor restoring positive weights at every supplied mass. It predicts total weight $4/(1+M)^2$. No such detector has been derived from the order. The equality of the physical source and detector couplings is an open challenge.
3. **One scale fails a separate test.** [The 4D proof](four.md) bounds the standard deviation about the mean above and below by constants times $\ell^2L^3/k^5$ in units of $L^{-2}$. It includes the change of every interval count caused by adding one point. [Scale table](scales.md) gives the assumptions, species dependence, a distribution check, precision screens and missing laboratory maps. The metre requirement for the minimal list is $k\ge8.35\times10^{-15}$ m at the nominal spacing. The shortest probe requires $k\le5\times10^{-19}$ m within the tested regime. The numerical contradiction does not extend uniformly to every layer list or smeared instrument.
4. **The inverse survives, with a boundary layer.** [Positive measure](spectral.md) bounds the finite-density mean by two. [Independent proof](proof.md) controls the inverse on individual orders and gives a counterexample to replacing the mean by its interior limit near the light cone. [Arb audit](audit.md) checks the series independently. The sampled SJ state converges on a fixed box. At 1024 events relative inverse errors are still 58.52% and 29.20%. The unit-mass trend goes the wrong way. [Geometry](geometry.md) and [gauge](gauge.md) likewise miss the 5% target. Gauge covariance alone leaves an orientation-dependent curvature coupling.
5. **A vacuum has preparation costs.** For two null probes of the continuum commutator, [the incoming banks](split.md) contribute opposite commutators. Every separable preparation has limiting product of standard deviations at least 1/960 in this realization. The target tends to zero. All 12 trials at 1024 events at each mass and both label conventions resolve the gap. This is a conditional input resource witness. Crosstalk or a different physical port would change its meaning.
6. **History and geometry remain conditional.** [Matched mass](repair.md) reduces the area-four complex error from .147308 to .001126 at 512 events. Significant residuals persist. The same switch with a [macroscopic past](patch.md) loses visibility in the limit. A compensator restores the isolated fringe but changes its response to incident signals. [Large-order classes](layers.md) distinguish entropy suppression from dynamical selection. Bounded height is rare under the rank prior. Independent marked bilayers retain their leading entropy under running bare and SJ amplitudes. The fully coherent multilayer question is open.
7. **Two instruments, two separate tests.** [Durations and lengths](records.md) use order comparisons with reference events. At mean 4096 the count clock and good ruler pass 5% RMS, the longest chain and near-null anchor fail. The [revised massless spectral clock](clock.md) fails on all 2048-event hosts. In a different limit, all seven gains pass in the continuum at exterior ratios 8 and 16 at fixed detector rank and occupation floor. This establishes no autonomous clock. The original fixed commutator/calibration failure stands.

## Audit and scope

Independent project reviewers received the common design. Separate implementations attacked the inverse comparison, series, preparation boundary, clock, curvature and transport. The 4D approximation argument received a second mathematical check after the initial proposal. The gauge coefficient calculation and spectral repair are follow-ups. The two-bank implementation, order reader, scale arithmetic and new response quadrature are in-team calculations, without an external replication. Agent B reviewed the parent study. No review of this checkpoint is presumed. Negative controls and first misses are preserved.

|Other domains|Present evidence and external input|Next discriminating test|
|---|---|---|
|Mechanics, waves, relativity|Retarded scalar propagation, supplied mass and null axes|Two fixed physical apertures at unequal boosts|
|Optics, atoms and molecules|Driven oscillator fringes with prescribed phase|Incoming coherent pulse with and without compensation|
|Electromagnetic, weak and strong interactions|External U(1) and SU(2) paths only. No chiral or color spectrum.|Dynamical conserved current with recoil and a bound-state pole|
|Condensed matter, fluids and plasma|No new transport law, temperature or collective dispersion|One coupling for longitudinal and transverse response|
|Thermodynamics, astrophysics and cosmology|Input-number cost and conditional heating screen. No closed bath or Friedmann solution.|Account for source work, entropy and gravitational stress together|

## Formal scope and replay

[Lean](Inverse.lean) checks 25 finite facts including the triangular determinant, defect bound, scalar spectral contraction, cost and separability algebra, linear-factor uniqueness, complex overlap reduction and count identities. [Z3](gates.py) runs 19 UNSAT and 12 SAT instances with [saved witnesses](smt). For the instability example, the two-dimensional quadratic deformation at c=3 preserves both moments. At z=1 its symbol equals $1-I+3(4-7I)<0$ with $I=e E_1(1)$ enclosed in [scales.log](scales.log). Its positive slope at zero forces a spurious positive-axis zero. The inference by continuity is analytical. The scale gate uses $x=k/10^{-19}$ at L=1 m and the weaker necessary $x^5\ge10^{23}$. The solver cases test stated algebraic implications, including controls, without deciding the full complex-plane condition. The concentration, operator, asymptotic, cosmological and quantum arguments are analytical. Ordinary quadratures and sample intervals are numerical.

Use Python 3.12.16, [pinned packages](requirements.txt), Z3 4.15.4 and Lean 4.19.0 with MATHLIB_ROOT pointing to built mathlib 4.19.0. From the [archive](../../archives/LAW-0340.zip) directory run

~~~bash
sha256sum -c LAW-0340.sha256
unzip LAW-0340.zip
cd LAW-0340
python -m pip install -r requirements.txt
bash verify.sh
~~~

The [verifier](verify.sh) checks the manifest, rebuilds the proofs and regenerates tables, logs and figure in a temporary directory. Optional --skip-lean and --skip-figure omit only those steps. Optional --tolerant allows numerical table/log differences up to relative 2e−10 or absolute 2e−12 across math libraries. The [clean replay](../../archives/LAW-0340-clean.log) uses strict defaults. See [calibration](../../calibration.md), [predictions](../../predictions.md) and [evidence](../../../../docs/evidence-law-0340.md) in the checkout.

**Strongest next falsifier.** Derive the corrected response from a conserved physical source and detector of finite aperture on the same orders. Compute the covariance between two detector points before claiming that averaging removes the four-dimensional obstruction. Require one fixed k, one energy budget, a positive state and no hidden dependence of the dynamics on the apparatus size. Resolve the separate legacy force decision at LAW-0341.
