# How much range does the first gravitational return tell A?

[Original protocol](plan.md) · [Additions](add.md) · [Evaluator](verify.py) · [Log](verify.log)

**Arrival times alone fail for the axial array.** One emitter at the near end of A and receivers an additional i d behind it read

    Tᵢ = δ + (2R + i d)/v.

The speed v, remote causal waiting time and any common processing time included in δ are assumptions or nuisance parameters. Changing R from 1 to 2 and δ from 2.5 to .5 at v=1 leaves every front unchanged. Using all emitter and receiver pairs only replaces i by i+j. An unknown common δ fixed across placements would permit changes of range at known speed. Imposing the specific oscillator with zero dead time and a known front is itself extra information. The witness concerns arrivals. The main study's complex response supplies information unavailable to this clock test. No event labels, causal diamonds or time readings at B are granted.

## Can A register the front at all?

Use the axial transfer of the main study with positive Laplace variable z. Write m² for 0,s,t. Strip the delay exp(−Rz), divide by G and z⁴, and put y=zR, x=R√(z²+m²). Each leg contributes

    exp(y−x) [1 + 2(1+x)/y² + C(x²+3x+3)/y⁴] / R,

where C=1 for the massless mode and 4/3 otherwise. The weights are 1, ±t/(t−s), s/(t−s). On the opposite leaf the weighted zeroth and second mass moments vanish and the fourth is st. Expanding at large z gives leading leg coefficients

    same       1/(p R),
    opposite   (st R²/8 − 1/(3R²)) / (R z²).

The final term comes from the trace coefficient. For a scalar omit the polynomial filter and the trace correction. A root of the opposite coefficient needs another order in the expansion. Neither test radius is a root.

Use a causal test response χ=1/(z+1)² at B, normalized axial input 1/z⁹ (scalar 1/z) and read the first return. The input can be tapered after the early test window. Convolution or inversion of the leading powers gives at lag u after the geometric front a same-leaf rise u²/(2 p² R²), versus

    (st R²/8 − 1/(3R²))² u⁶ / (720 R²)

on opposite leaves. This is a front asymptotic in a prescribed linear point model continuing to arbitrarily high frequency. It does not establish the front of a UV completion. The de Hoog inversion in [the log](verify.log) factors the delay analytically and checks the full tails. At u=.0001 all eight scalar and tensor ratios to the leading powers lie within .001 of unity. For R=1 the axial readings at u=.00005 are 1.669×10⁻⁵ and 1.027×10⁻²⁶ in normalized units. A 10⁻¹² level detector sampling then would miss the latter. Its leading predicted crossing is about .0107 late. The full opposite signal by .02 reaches 4.15×10⁻¹¹. G², physical gains, finite profiles and actual noise are additional. There is **no demonstrated .00005 timing instrument**. Reversing the sign of either transition reverses the linear leg but leaves the reciprocal round trip unchanged. A second echo, unknown preceding tail or absent target can leave the arrival unresolved.

## Additional spatial test with a transverse aperture

This requires extra local receivers. Place A at offsets 0,d,2d transverse to a known broadside direction, use the central emitter, and return every tag to a single A register via paths of equal delay. The remote front must be common to all channels. Take both offsets along x for Q=diag(1,−1,0). In the high-frequency ray limit the unit tensor factor for aligned probes is 1−nₓ²+(1−c)nₓ⁴/2 from contracting the conserved stresses, c=1/2 or 1/3. Its opposite-leaf sum is −nₓ⁴/12, nonzero away from the axis. Thus even the orders of rise can differ between receivers. The front assumption is stronger than a shared voltage threshold. Removing the direct path and other backgrounds at the required resolution is open.

Write Δᵢ=Tᵢ−T₀=(√(R²+i²d²)−R)/v. From (vΔᵢ)²+2RvΔᵢ=i²d²,

    r = Δ₂/Δ₁,   R/d = (r²−4)/(2√[(4−r)(r²−r)]),    2<r<4.

This increasing inverse removes the common unknown latency, uniform clock factor and propagation speed. It becomes ill-conditioned as r approaches 4. Even without known speed it distinguishes the two ideal placements. For known v=1 the first offset alone suffices. A rival at R=2 with additional delays .178146 and .407641 in the two offset lines matches the R=1 excess arrivals. To match absolute arrivals too lower its common latency by 2 as in the axial example. This leaves all delays nonnegative using the 2.5 and .5 pair. The five Z3 tests give three witnesses and two exclusions with the equations in [verify.py](verify.py). The rival uses more freedom. A local swap of the dispatch lines tests hardware delays, but cannot remove directional phase or scattering at B.

## Duration and spatial calibration separately

Use the [parent count model](../../LAW-0230/tags/README.md). An ideal A service supplies all marks in a local flat 3+1 causal interval, with Poisson mean λ T⁴ and λ=10¹² per reference duration of 1. It needs complete access to A's local sampling region, including off-axis events, without a service from B. A single worldline recording its own transitions cannot supply this automatically.

* Duration in reference units is the fourth root of the interval count divided by the reference count, taking the ratio before the root. Measure a local phase cycle relative to an exactly tagged reference and invert for angular frequency using 2π radians per cycle. Mark the phase return within ±.00005. For .25, 2.5, 3.5 and 4 the worst relative frequency error is below .000037. The reference, uniform sampling and stable drive are inputs. No claim about maintaining phase over many cycles.
* Spatial calibration uses two equal-arm overlap measurements at A. For each spacing independently take a common tip and simultaneous endpoints with arm proper duration ℓ=1 and d=1 in the generator. The arm count L and intersection J satisfy E J/E L=h(d/ℓ), with h(x)=q²(3−q)/(1+q) and q=((√(x²+4)−x)/2)². Read d as (L/reference)^(1/4) h⁻¹(J/L). This needs a supplied flat rest slice, exact endpoint identities and alignment. It uses no return from B or assumed signal speed to infer d. The shared reference links the two units via the flat volume law. The resulting d lies in [.999981,1.000019] after outward display rounding. Each spacing meets the main ±.1% statistical target separately. Their actual equality and alignment are design assumptions in the transverse test.

For ≤32 fixed count readings including both ends of every timing tolerance, take ε=√(3 log(6400)/(λ h(1))) and b=((1+ε)/(1−ε))^(1/4). Every mean is at least λ h(1). Poisson Chernoff and a union bound guarantee simultaneous relative count errors ≤ε with probability ≥.99. No independence between counts is necessary. By monotonicity an arrival within j=.00005 of each design time T is read within j+(T+j)(b−1). This is a design bound for bounded registration error, with no selection on favorable count outcomes. If registration can fail, charge its failure probability separately. At frequency .25 the count service must handle about 4×10¹⁷ marks in one cycle.

In the transverse design at δ=.5 and v=1, bound each excess by twice the largest timing error, form extreme ratios and apply the increasing inverse. Including local baseline error gives R in [.99829,1.00172] or [1.99117,2.00891] respectively. These are analytical probability bounds evaluated numerically, conditional on the instrument premises. **At unit causal speed and d=1, equal physical dispatch to the midpoint needs at least 1.** Thus .5 is a computational timing benchmark only for simultaneous single-register dispatch. See the longer-delay check below.

Doubling the intensity of new entries after the central return transforms late T to (2T⁴−T₀⁴)^(1/4), yielding apparent R/d=.573 or 1.228 at the nominal .5 delay. More generally, doubling every duration while dividing density by 16 keeps count means fixed. The bare clock cannot calibrate absolute duration. A fundamental metric reproducing the same records remains allowed for both time and distance.

**Exploratory correction for causal dispatch.** Use delay 1.5 from each receiver to the midpoint through equalized A paths, plus a common B latency 1. The same count argument yields [.99804,1.00196] and [1.99004,2.01006] for the two placements. This geometric correction preserves the 1% target. It does not solve front detection, path matching or the cost of transmitting marks. The unequal-line witness still applies with an identical physical dispatch delay added to both scenarios.
