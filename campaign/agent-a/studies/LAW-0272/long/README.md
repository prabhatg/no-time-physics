# A larger box crosses, and a lattice channel closes

![Count including zero](chart.svg)

[Design](design.md) · [Summaries](summary.log) · [Fits](posterior.log) · [Soft gains](partners.log) · [Lattice tests](lattice.log) · [Elastic control](../elastic/README.md)

Here m denotes the radial mass. Use the parent generator, flat local patch and centered leapfrog with mΔt=1/8. Measure J=m times the projected radial particle density divided by total energy density. Weight each radial shell by 1/√(1+k²), in m units, using the [same nonlinear energy partition](../response/projection.py). The count is a diagnostic. The field does not enforce its conservation. The supplied target .1745715662 comes from the parent conditional reheating argument. Every run reaches mt=20000. Maximum relative energy drift is below .00642. UV share stays below .03517. This is less than one millionth of an initial Hubble time in the prescribed local approximation.

| mL, N, seed | Final five mean J without zero | With zero | Individual snapshots below, without / with zero | Power / exponential P(floor below) |
|---|---:|---:|---:|---:|
| 32,56,268 inherited | .180219 | .180964 | 0 / 0 | .973 / .698 |
| 32,56,269 inherited | .176427 | .177834 | 2 / 0 | .983 / .798 |
| 32,56,270 new | .179819 | .180692 | 0 / 0 | .930 / .425 |
| 36,64,268 new | .172690 | .173554 | 19 / 8 | .996 / .914 |

For mt≥4800, samples spaced 160 apart. The three smaller-box means excluding zero give .178822 with sample SD .002084. The maximum difference in corresponding five-record blocks across seeds is .00509. For the shared seed between volumes the difference reaches .01479, failing the inherited .01 agreement test. The larger box has 42.4% more volume and 1.56% smaller grid spacing. It also changes the soft shell. There is no isolation of the volume effect. The large-box last-five value puts the conditional parent delay floor at .18487 if the count then freezes. Its log drain between the last two blocks is still 171,000 initial Hubble rates.

**Two probability questions.** For at least one recorded crossing among exchangeable mL=32 preparations, the observed 1/3 becomes posterior mean .40 with central 90% interval .098–.751 for a uniform Bernoulli probability prior. Include zero and 0/3 becomes .20 (.013–.527). Jeffreys priors give .375 and .125. For a final five-mean crossing the smaller box has 0/3 on either definition. One mL=36 realization does not establish a frequency. These intervals assume independent seeds and a fixed protocol.

For the extrapolated floor without zero, use the unchanged [finite-prior calculation](posterior.py). Fit b+A g(mt/4800) to complete five-point blocks, averaging g over each block. Take g(x)=x^(−p) or exp(−p(x−1)), discrete uniform p=1/8 through 2 by eighths, uniform b=0 to .24 by .002, and A uniform on [0,.5]. Arb integrates A at independent normal block noise .004. The last column is conditional on each such model. Equal-weight averaging over forms and smaller seeds gives .801. With .010 it gives .647. The corresponding larger-box values are .955 and .832. Earlier starts change the story, with exponential .094 for the first seed from 2400. Fitting the first 14 of 19 blocks on the third seed predicts the next five to RMS .00090 and .00049 with fitted floors .146 and .176 on opposite sides. No choice of these priors resolves the unknown tail, autocorrelation or particle interpretation.

## Where is the hard wave?

The new records include angular count in the first shell and hard angular energy fractions above 1.25 and 5. In units of the total instantaneous energy, call the first-shell count gain g. For g>0 compare the simultaneous change d in each hard fraction. Score Σ min(g,max(d,0)/threshold) / Σ g. A high value could be coincidental. A low value can reflect subsequent rescattering. This is a conditional net-energy measurement over 160/m, with no assignment of individual daughters. The thresholds are deliberately generous because p<.2 gives q≥1/(4p) or 1/p for free decay or pairs.

* At mt≥640 the third seed gives 85 increases in 121 intervals. In 60 the 1.25 band increases, five by enough to cover all the soft gain. Coverage .246 versus median .134 for nonzero circular shifts. The larger box gives 67 of 98 increases, 11 full, .214 versus .144. Starting at 4800 gives .286 and .202. Shift controls share a secular trend.
* At 5 the respective coverages are .0000237 and .0000332, with zero full matches. There is an important reason this cannot exclude physical pairs.

## Finite-spacing obstruction

For a nearest-neighbor Laplacian write k(q) as the norm of the three complex chords (exp(iqⱼ)−1)/d with d=mL/N. It is subadditive even under momentum wrapping. For total momentum P, incoming unit-mass energies obey E₁+E₂≥√(4+k(P)²) by the triangle inequality. With a daughter on the first shell along x of magnitude p and another of magnitude q, put b=k(P). The transverse terms cancel in q²−b² and the sine-difference identity gives q²−b²≤2p/d. Consequently

    (p+q)²−b² ≤ p²+2p(2√3+1)/d.

The right hand side is at most **3.105 and 2.800** respectively by Arb. A pair requires at least 4. Lean checks the triangle and final inequality given the chord bounds. This veto applies to free lattice modes with continuous time. The diagnostic UV cut alone would miss it.

With the actual leapfrog the free frequency is w(E)=16 asin(E/16). The convex increasing w gives a necessary pair floor 2w(√(1+b²/4)). For each output momentum within .03 of or beyond that floor, minimize the incoming sum over the whole discrete grid. Cubic symmetries reduce the remaining outputs to 812 and 590. [Numerical scan](lattice.py) finds a deficit of at least .03 in both boxes. A single radial instead comes within .000059 and .000007 respectively. These are free frequency comparisons, excluding nonlinear shifts, off-shell effects and broadening. As a refinement control, continuous-time daughter indices +1 and −37 versus two incoming −18 at N=384,L=32 give an outgoing excess .02931. At N=512,L=36 indices +1,−47 versus two −23 give .01630. These examples remove the strict threshold obstruction. They do not prove an exact discrete resonance.

The [three-channel continuum construction](../elastic/README.md) disposes of a purely kinematic argument for mandatory recycling above unity. It assumes control over collision sequences. A physical collision kernel and a dispersion-controlled continuum extrapolation are still required.
