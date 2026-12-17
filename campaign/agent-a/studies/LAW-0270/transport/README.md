# The radial clock can fail even if visible ignition succeeds

**The perturbative particle interpretation of the measured radial energy is too slow for the inherited all-visible expansion test.** At the 32³ handoff, even giving every angular quantum to radiation immediately leaves ≥.35296 extra e-fold under the stated width ceiling. Evolving the full measured spectra instead gives .452 in a favorable example that does reach 90% visible. The latter calculation assumes instant equilibration of visible decay products, from a genuinely empty initial visible sector. A bath-free initial condition does not establish bath formation.

[Design](design.md) · [Delay certificate](bounds.py) · [Enclosures](bounds.log) · [Solver](cascade.py) · [Runs](summary.log) · [Late finer grid](later.log) · [Channel accounting](sources.log) · [Refinement](check.log). Use bash replay.sh with the sibling waves directory. Numbers from the kinetic evolution are numerical. The integral inequality is analytical with its input-dependent lower sums checked by Arb. These calculations are internal consistency tests, not data fits.

## An opacity-independent test

Start at a=1, ρᵢ=.5 G⁴, Hᵢ=√(ρᵢ/3)/M. Stop at ρ=10⁻⁸ G⁴. Put S=a⁴ρ/ρᵢ, so S(1)=1, dS/d ln a=a⁴(ρ−3p)/ρᵢ and the delay beyond ideal radiation is ln S/4. Suppose each initial radial bin i has energy fraction Rᵢ and behaves as free massive quanta with physical pᵢ/m=kᵢ/a until removal. Assume its fractional number loss rate ≤γHᵢ and nonnegative stress trace from all other sectors. Then H≥Hᵢ/a², a at the endpoint exceeds 84, and at least exp[−γ(a²−1)/2] of each initial bin survives. Its trace is m²/E per particle. Omitting the zero mode, define J=Σ Rᵢ/√(1+kᵢ²) and K the mean kᵢ² weighted by these terms. Convexity of (1+x/a²)^(−1/2) gives

    S_final ≥ 1 + J ∫₁⁸⁴ exp[−γ(a²−1)/2] / √(1+K/a²) da.

[Arb](bounds.log) integrates a lower step sum of width 1/16, taking the exponential at each right edge and the reciprocal square root at each left edge. Use γ=.0091, above the vacuum hybrid total .00901 and ignoring time dilation. Even five times this ceiling gives ≥.19905 and ≥.20364 delay at s=640 on the 32³ and 48³ grids, exceeding .1874414 before adding any cost of reaching half density. This is an obstruction for the **all-visible** reference mapping. A hidden fraction changes the pivot mapping and must also face the radiation and relic tests. Fast stimulated conversion, collective radial work, a changed dispersion or a failure of the free radial interpretation can defeat this argument. The inequality does not bound those processes.

## Giving the spectrum to kinetic theory

Use [the actual lattice handoff](../waves/base640.dat) and [fine-grid alternative](../waves/fine640.dat). Normalize the listed angular and radial fractions without another momentum weight. The exact zero bin is not an on-shell angular particle. For the numerical stress move its energy to the radial rest mode. The radial and angular Fourier partitions need not be positive-frequency distributions. This dephased mapping discards pair correlations and uses the measured radial energy including the assigned potential. Check the resulting initial w, about .2694 and .2661, against the different field stress near .26. No angular temperature enters the initialization.

Use energy in units ρᵢ/a⁴. Track radial bins Rᵢ, angular **excess** bins Sⱼ with comoving momentum qⱼm, a hard angular component A and visible energy V. Set V=A=0. Between collisions each Rᵢ scales as √(a²+kᵢ²), Sⱼ and A are constant, and d ln V/d ln a=4(1−gₛ/gρ). H follows from the sum. For V>0 use equilibrium T(V) with [hybrid ideal gas counts and seven charged fermion flavors](../../LAW-0269/heavy/README.md). The copied [rate module](rate.py) includes the same thresholds. Below the 200 GeV lower interpolation endpoint, set rates to zero for plasma-mediated conversion, use a radiation approximation and retain the vacuum radial source. This is a low-temperature closure, not a phase transition model.

* Time-dilate the [vacuum widths](../width/README.md) by m/E. In units m³/(32π f²), use angular 1, L .10766812, L scalar .00674744, gg .01379456, WW .00058879 and YY .00003065. All L and gauge products deposit energy in V immediately. In the blocked stress include the thermal two-body phase space, Fermi suppression for L, Bose enhancement for charged scalars and vectors. Mass-squared shifts in T² units are .0831 for L, 4π times .073566, .031694×7/6 and .010753×7/6 for g, W and Y. For vectors retain only the velocity factor in addition to stimulation, omitting the extra transverse vertex factor in the width study. This is an optimistic phase-space stress.
* For each decay into two massless angular daughters use uniform rest-frame cosine μ. Each daughter's comoving momentum is m[√(a²+kᵢ²)+kᵢμ]/2. Integrate the energy-weighted spectrum with eight Gauss points. Place particles between adjacent logarithmic nodes preserving both number and energy. Massless particles subsequently redshift as p=q m/a. The spontaneous radial loss deliberately assumes dephasing and neglects angular stimulation, inverse radial production and plasma broadening. It need not be valid for the measured high occupation. Pair interference from LAW-0269 and stimulated feedback are independent reasons to test faster removal.
* Use the [momentum-resolved heavy kernel](../../LAW-0269/kinetics.md) on each excess bin, including the net factor 1−exp(−p/T), against the visible products. Directly integrate with Gauss–Legendre on r=60x² for the relative momentum variable, shifting the pair threshold before integration. Interpolate log rates, saturating p/T at the table endpoints 10⁻⁵ and 200. Test the vacuum masses and z²→z²+4παₛ/3 in the kinematics alone. The inert and hot controls use zero or the unshifted integrated thermal rate instead. No separate exchange from light species, emissions into an assumed incoming bath or extra Schwinger source is added.
* The hard angular component has dA/dt=Γ_MB(V/gρ−A) from exchange with V, with equal opposite current. Keep that term unshifted across runs to isolate the soft effect. It models approach to an equilibrium number shape by a single energy moment. The excess plus hard split represents a deviation and an equilibrium source. It remains an approximation to the full quantum collision integral. All collisions conserve modeled energy. Entropy, charge neutrality and kinetic equilibration of the visible products are assumed once this sector exists. If heavy states cannot populate or a degenerate fermion shell blocks decay, this mechanism can be much slower.

## What passes

| Input and excess opacity | ln a at first 90% | Extra ln a | Final visible | Final excess |
|---|---:|---:|---:|---:|
| 32³ at 640, bare | 3.872 | .4517 | .9568 | .0359 |
| 32³ at 640, shifted | none | .4460 | .8431 | .1505 |
| 48³ at 640, bare | 3.888 | .4640 | .9562 | .0366 |
| 48³ at 640, shifted | none | .4584 | .8453 | .1483 |
| 32³ at 640, shifted plus blocked | none | .4603 | .8069 | .1870 |
| 32³ at 640, inert | none | .4264 | .1077 | .8915 |
| 32³ at 640, hot control | 3.632 | .4539 | .9925 | <10⁻⁷ |
| 32³ at 1600, bare | 3.836 | .4217 | .9575 | .0353 |
| 32³ at 1600, shifted | none | .4165 | .8541 | .1394 |
| 48³ at 1600, bare | 3.852 | .4328 | .9569 | .0358 |
| 48³ at 1600, shifted | none | .4278 | .8550 | .1386 |

The late 32³ grid has excess ultraviolet contamination. The [corresponding 48³ test](later.log) is separate from the original score table. First crossing times are rounded up to the next time step. A −1 denotes no crossing. At the bare first crossing the [integrated source currents](sources.log) ∫a⁴Qdt/(a⁴ρ) are .07805 in L, .00489 in scalar partners, .01000 gluons, .000427 weak, .0000222 hypercharge, .75960 angular absorption, −.00580 net payment to the hard axion population. Additional trace work means these currents need not sum to the visible fraction. They are not late concentrations or surviving magnetic fields. At ln a=.932 the same model gives .462 visible and the shifted one .197.

The [refinement](check.py) decreases Δln a from .004 to .001, increases the momentum grid from 96 to 192, uses 12 daughter nodes, 256 temperature nodes and 96 kernel nodes instead of 8, 140 and 64. The first crossing moves by .00365 and final V changes by <.0005 in the three tests. Numerical convergence within these equations does not address the initial spectrum, soft rate, radial or visible closures.

## Late L stress

Suppose the 1.1 TeV doublet is stable and its symmetric population chemically equilibrates while the generated bath is hot. Since the late radial tail is tiny, match to dY/d ln x=−s⟨σ_eff v⟩(Y²−Y_eq²)/H from x=M_L/T=3 to 10⁶, eight Maxwell–Boltzmann states, constant gρ=gₛ=86.25, radiation dominance and zero asymmetry. The illustrative total-density annihilation coefficient 2×10⁻⁹ GeV⁻² gives Y=.39177×10⁻¹² or Ωh²=.1175 with .44 eV per entropy for Ωh²=.12. A factor two either way gives .0603–.2289. This is a supplied cross-section stress, separate from the [doublet calculation](../width/README.md). Assign no such relic if L decays. A substantial hidden density speeds up freeze-out, see [cosmological comparisons](../sky/README.md). A relic of the right abundance is not automatically permitted by scattering experiments.

The model evolves with calibrated masses, proper H and physical momentum. Counts order interactions and spectra give relative scales, with no absolute clock or ruler derived. A fundamental metric yielding the same records remains admissible.
