# A fifth gap can expose a second pole

[Protocol](plan.md) · [Instrument extension](extension.md) · [Lean](Rank.lean) · [Axioms](Rank.log) · [Code](force.py) · [Checks](force.log)

**Two positive force poles can impersonate a composition signal in the opposed-source test.** Independent one-sided readings at five equally spaced gaps can reject the pair's single-pole interpretation. This is a proposed discriminant, without a demonstrated sensor or likelihood.

## Which pole lies near a published limit?

Assume mₙ²=nχ/(M mₚ) with M=2.435×10¹⁸ GeV, mₚ=.938272 GeV and χ^(1/4)=75.5±.5 MeV from [Grilli di Cortona et al., Eq. 24](https://arxiv.org/pdf/1511.02867). Take α=1/3 in V=−Gm₁m₂(1+α exp(−r/λ))/r and λ=ℏc/mₙ in natural mass units. This gives a single pole per hypothesis. The three n values are alternatives. The coupling, pole relation, unscreened static limit and absence of additional forces all require independent physics.

[Lee et al.](https://arxiv.org/abs/2002.11761) tested separations down to 52 μm and excluded unit gravitational strength above 38.6 μm at 95%. Use the [Eöt-Wash experiment](https://www.npl.washington.edu/eotwash/inverse-square-law) and [Lee's dissertation, §11.4 and Table 11.4](https://digital.lib.washington.edu/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download). The absolute-value column bounds the central interval from −|α| to +|α| enclosing 95% of a fitted normal distribution. The separately published positive contour uses Δχ²=6.17. They differ. Use log-log interpolation of the printed limits and report both. The [previous absolute interpolation](../../LAW-0248/diagnostics.log) at 4 and 5 meV is reproduced within 2×10⁻⁸.

| n | m in meV | λ in μm | absolute 95 | positive 95 | absolute gap | positive gap |
|---|---:|---:|---:|---:|---:|---:|
|1|3.77120|52.3247|.36646|.43024|1.099×|1.291×|
|2|5.33329|36.9991|1.17634|1.43004|3.529×|4.290×|
|3|6.53192|30.2097|2.67563|3.26798|8.027×|9.804×|

A gap is the interpolated bound divided by the assumed coupling. Over the specified χ box the n=2 range spans 36.514–37.494 μm approximately, and the absolute gap runs from 3.357 to 3.709. For n=1 the absolute gap runs from 1.057 to 1.143 and reaches unity under extrapolation of the χ input to 74.296 MeV within the same interpolation segment. **Neither central hypothesis is excluded by this comparison.** These are conditional sensitivities. They include no error model for interpolation, table rounding, M or extra couplings. A joint two-pole limit requires a new fit to correlated torques. No independent likelihoods are multiplied.

## Calibration and hidden alternative

Use the [earlier slab geometry](../../LAW-0257/nuclear/README.md), G=6.67430×10⁻¹¹ SI, 19300 kg/m³ uniform 100 μm W source, 20 μm test foils. The extra acceleration magnitude at 52 μm for unit strength is

    F(L) = 2πGρ L exp(−52/L) (1−exp(−100/L)) L(1−exp(−20/L))/20

with all ratios in μm and the first L in metres. Compare five raw readings at 52,82,112,142,172 μm on one side. Retain the same alignment throughout. For the central poles let x,z,y be exp(−30/L) for n=1,2,3 respectively. Thus x>z>y. Compare D zʲ to a xʲ+b yʲ+c+e j, where D=F(L₂)/3. An arbitrary affine component may appear in either apparatus. Differencing twice yields d zʲ versus u xʲ+v yʲ, where d=D(1−z)², u=a(1−x)² and v=b(1−y)². Choose

    u=d(z−y)/(x−y),    v=d(x−z)/(x−y).

Both are positive. Pick c,e to match readings zero and one. The next two agree by construction. The alternative requires strengths .098727 and .274969, total .373696. This total is free. An independent constraint on the sum would change the calibration. The relative affine component has c=−1.7881×10⁻¹² and e=3.1479×10⁻¹³ m/s² per step. These are allowed nuisance parameters, with no claim they originate in Newtonian gravity alone.

In a separate test of the *same* alternative, subtract backgrounds and oppose equal sources at a common gap of 52 μm. A miscentering h gives product divided by its centered value

    1 + 2ab [cosh(h(1/L₃−1/L₁))−1]/(a+b)².

This follows by multiplying the two offset responses. A Ti offset 5.96467 μm with centered Pt produces 1.0017134 despite universal composition. This spoofs the paired product alone, leaving individual side asymmetry visible. An independent centering bound below that offset rejects this specific alternative. With one pole the correction vanishes.

## Held-out prediction and stability

The withheld reading shifts by d(x−z)(z−y)=4.804×10⁻¹⁴ m/s² to 7.368×10⁻¹³. Let bⱼ be successive second differences. Form H=b₀b₂−b₁². For a single pole H vanishes at **every** range. For the positive pair H=uv(x−y)² and H/b₁²=.04466. More generally integrating the squared difference of two step factors against the product of the nonnegative weighted spectrum gives 2H. Thus a positive spread is detectable in principle. Signed residues or a curved background can defeat this result. A Z3 witness uses factors .6,.5,.4 and weights 1,−1,1/3.

If each raw reading changes by at most r, each second difference changes by at most 4r. For nonnegative bⱼ, the perturbed H is bounded below by H−4r(b₀+2b₁+b₂)−32r². This stays positive up to r<5.7086×10⁻¹⁵ for the matched pair. Giving each hypothesis 2.5×10⁻¹⁵ per reading keeps their boxes disjoint. No independence of errors is needed. A common gain multiplies H by its square. A common gap zero changes weights and a common pitch error changes x,y,z but neither creates curvature for one pole. The numerical error threshold uses the nominal pair only.

## Instrument stress and independent scales

A finite edge changes even the Newtonian background. At normal depth s and edge distance R along a transverse ray, integrating the missing force from radius R to infinity gives relative missing terms s/√(s²+R²) for Newton and s exp((s−√(s²+R²))/L)/√(s²+R²) for Yukawa. Average over direction, depths and foil positions in a rigid convex slab with no holes. For minimum clearance R, s≤293 μm, the leading Newtonian term s/R_ray is affine in gap. Its residual is bounded by (293/R)³/2 plus gap jitter divided by R. Multiply by g=2πGρt=8.094×10⁻¹⁰ m/s². The on-axis check averages over thickness using the primitive of √(s²+R²).

- **Failed design.** At 1 mm radius the on-axis Newtonian second difference already reaches 3.97×10⁻¹³. Also 10 ppm dwell uncertainty acting on the total signal allows 8.29×10⁻¹⁵. Accurate subtraction of only a constant cannot repair these errors.
- **Conditional revision.** At minimum 40 mm clearance and ≤1 nm jitter the residual Newtonian bound is 1.793×10⁻¹⁶. Yukawa jitter adds ≤4.900×10⁻¹⁶. A .5 ppm dwell error gives ≤4.144×10⁻¹⁶. With another 10⁻¹⁵ for all remaining errors, the total is ≤2.084×10⁻¹⁵ at nominal inputs. Other backgrounds must be independently bounded, including electric patches, surface forces, alignment, variation of density and order-dependent source motion. The numbers do not establish feasibility.

An ideal momentum balance records reflected photons of wavelength 1064 nm while a reference oscillator counts equal dwell cycles. The photon count required for a 100 mg foil is acceleration times mass times dwell divided by momentum 2h/λ_opt. The nominal Poisson rms reaches 10⁻¹⁵ m/s² at .01033 s, about 6.87×10¹¹ reflected photons per channel, assuming a perfect counter and only the source load. This rms is not a deterministic error cap. A real run needs longer dwell, separate support of terrestrial weight, a servo and noise calibration. No quantum readout advantage is assumed.

Equal dwell counts and equal spatial steps give the dimensionless determinant ratio without an absolute second or metre, conditional on oscillator stability and linear travel per count. On the isolated Yukawa component a hidden 6.975% final dwell increase **or** a −2.495 μm final gap shift reproduces the last-point excess. Timing therefore needs an independent frequency comparison. Distance separately requires a travel monitor. Recovering a pole in meV uses ℏc and a length scale. A fundamental metric with identical records remains possible.

Run bash replay.sh or add --skip-lean. Twelve Lean results cover the algebra. Z3 checks four exclusions and four witnesses. Arb at 128 and 192 bits encloses the arithmetic, with monotonic endpoint evaluations for χ. The force law, geometry integrals, noise model and continuum spectral generalization are analytical assumptions or derivations outside Lean.
