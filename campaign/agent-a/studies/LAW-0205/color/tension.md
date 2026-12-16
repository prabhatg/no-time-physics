# A string-tension proxy on the same four-dimensional orders

**Certified conditional on new detector and color assumptions, numerical histories.** A gas of independent SU(3) center piercings gives an area law. Its tension scales with event density even though the per-event flux rule is unchanged. A perimeter model can match a single loop and give zero tension. The same clock and ruler data admit both. Neither mechanism is derived from the Wilson Hamiltonian of the [corner study](README.md).

[Agent B #445](https://github.com/prabhatg/no-time-physics/pull/445) · [Freeze](string.md) · [Regeneration](sprinkle.py) · [Prior readings](panel.csv) · [Verifier](vortex.py) · [Raw scores](vortex.log)

## Two different measurements

Regenerate all four original and 128 held-out four-dimensional Poisson orders using the archived LAW-0204 generator. The [input hashes](string.sha256) include the original panel. Check every role size and both E-role tag-comparability counts to x=.74 and .98. Original masks and blanks stay intact. This extra measurement costs independent color preparation, ideal charge probes, a shared axis and externally placed boundaries.

**Order-only perimeter control.** For every link of the transitive reduction use an independent center phase with real mean w. Close each pair of two-link paths with common tips to form an oriented Wilson diamond. The normalized trace of the product around it averages to w⁴, independent of the size of the interior. Indeed each of four distinct links enters once and orientation reversal complex-conjugates the mean. The held-out panel contains 152,635 such loops with two interior events and 14,453,929 with more. These are counts of loops sharing links, not independent trials. Products of sparse cover matrices count the paths for each pair of tips. The complete order counts their interiors separately. Interior volume is not a spatial area.

**Tagged area test.** Use the same events and axis, adding rectangular membership tags centered on t=1, x=0. Use the .24 arm unit. The four widths and durations are Rᵢ=.24i and Tⱼ=.48j, i,j=1,2. The transverse slab |y|,|z|<.24 has area B=.48². All four tubes lie within the parent diamond. The physical tag locations and transverse acceptance are supplied to the generator. Each event in the slab independently carries a possible thin center vortex crossing the tx plane at its projection. Assign flux ω or ω* each with probability q/2, otherwise identity, with ω³=1 and ω≠1. The normalized fundamental trace has mean b=1−3q/2 per event. Use the same marks in all four loops. One can realize these commuting holonomies by center fluxes through the four disjoint rectangular differences on a planar grid. This fixes an orientation and neglects all backreaction.

For Nᵢⱼ events in a tube, Wᵢⱼ=b^Nᵢⱼ is the expectation conditional on those events. The primary q=1/16 is an assumption. Define the mixed log ratio

    χ(W) = −log[W₂₂ W₁₁ / (W₂₁ W₁₂)] / A,    A=.24·.48.

For one history χ=−K log b/A with K=N₂₂−N₂₁−N₁₂+N₁₁. The count K is precisely the disjoint outer-width, outer-duration part. Zero occupancy is a valid identity holonomy, yielding zero if that difference is empty. In the ideal continuum Poisson generator ρ=n/(2π/3), so K has mean μ=ρBA. Two averages differ.

* **Mean of log ratios** equals −ρB log b. Individual histories pass at 10% if .9μ≤K≤1.1μ.
* **Log ratio of mean loops** equals σ=3ρBq/2, since the Poisson generating function gives E[Wᵢⱼ]=exp(−σRᵢTⱼ).

An independent perimeter decay exp(−α·2(R+T)) calibrated by α=σA/[2(R₁+T₁)] matches the smallest ensemble loop exactly and gives χ=0. The order-only control can use w=exp(−σA/4) for the same calibration. Both perimeter cases show why a second loop size matters. The proxy on the supplied plane has units of inverse area and is inspired by a Euclidean area law. Timelike Wilson magnitudes in a random phase ensemble need not represent a static potential. No Wick rotation, transfer-matrix interpretation or large-loop limit was established.

## Scores

All 32 histories at each held-out density contribute to each mean. Conditional Wilson means use exact averaging over the marks. The empirical ratio uses the 32 conditional means per loop. Nominal populations vary by design, and n is supplied.

| n | Individual hits | Mean χ predicted | Mean χ measured | σ predicted | χ of sample means | Relative error |
|---|---|---|---|---|---|---|
| 128 | 0/32 | 1.3861 | 1.3619 | 1.3201 | 1.2805 | −3.00% |
| 256 | 5/32 | 2.7723 | 3.1510 | 2.6402 | 3.0898 | +17.03% |
| 512 | 9/32 | 5.5445 | 5.6345 | 5.2804 | 5.2006 | −1.51% |
| 1024 | 13/32 | 11.0891 | 11.0019 | 10.5608 | 10.7027 | +1.34% |

The individual gate fails at 0/4 original and 27/128 held out against 90%. At n=128 the acceptance band misses every integer, so no additional histories at that density can fix this scoring rule. The 256 panel also misses 10% on the ratio of means. [Raw output](vortex.log) retains every tube and diamond count. Summary ticks floor at 10⁻⁸. Floating-point coordinates are pseudorandom inputs. Rational comparisons of those stored points, integer paths and Arb arithmetic determine the scores. Inference about the Poisson process assumes ideal independent sampling. Histories are finite. Shared points correlate the loop measurements.

**Density rival.** Set q=16/n by hand. The predicted σ becomes 24B/(2π/3)≈2.64019 at every n, while the four measured values are 2.52232, 3.08980, 2.66068 and 2.63313. This tuning imports a scale. The current order law cannot select it. Both loop duration and length in the area test are external boundaries. The cover control uses only relations with no physical duration or length. A fundamental metric is compatible with all these records. The next discriminator is a fixed material color source and independently transported ruler across two densities with the per-event marking law held fixed.
