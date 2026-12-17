# Distributing two references

**Decision.** The [previous prepared-state benchmark](../../LAW-0208/order/README.md) survives a calibrated lossy reference network at the highest exposure only. Clock and phase records support different inferences. Neither fixes the launch standard. Both require metric inputs. A fundamental metric reproducing the records remains possible.

[Forecast](plan.md) · [Frozen inputs](freeze.sha256) · [Additional audit](audit.md) · [Lean](Signals.lean) · [Z3](formal.py) · [Replay](replay.sh)

## Conditional signal model

Take two classical massless fields in 1+1 dimensions. On each independent right-moving link let u=t−x, w=.1 and prescribe the derivative vector of the field as

    √(2/w) sin(πq) e,   q=(u−u₀)/w+1/2,   0<q<1,

zero elsewhere, e a unit polarization. Any such profile solves the wave equation. Its energy flux is the squared derivative. The packet carries one energy unit, half by u₀ **(exact symbolic integration)**. An ideal calibrated receiver triggers at half the expected received energy. Known gain and speed, binary erasure and noiseless discrimination are assumptions. Missing or incomplete pairs invalidate the record, including a start without a stop.

An emitter at x=−1 launches midpoints at −1 and −1+(1−v)T. The station x=vt receives them at 0 and T. Use v=0 and 1/√2 for clock stations, T=.96 or log(2)/.00011638. Both pairs have distinct nonoverlapping packets. A separate stationary lab station operates the P=5 spatial test with its own two trigger pulses. A third packet arriving earlier carries a local phase reference θ by e=(cos(θ/2),sin(θ/2)). Splitting into calibrated polarization analyzers at 0 and π/4 gives normalized energy differences cos θ and sin θ. Set θ=0 for the accepted reference. A coherent transducer and phase alignment to the translation apparatus are supplied. This signal never carries the unknown length.

**Certified boost checks.** Transform energy-momentum and events by the same matrix with diagonal c=5/4 and off-diagonal −s=−3/4. Then u′=2u, packet width doubles and energy halves. Recalibrate thresholds. [Z3](formal.log) checks light propagation, proper intervals and invariance of Et−Px for each component. [Arb](boost.log) checks actual stations and both masses, including spectral edges. Displayed integer scales are 10⁻⁸. Transform the whole preparation and projection hypersurface. Fixed momentum across the spectrum in one frame generally becomes mass dependent. For the spatial translation (0,L), the transformed time component is −sL. Using only P′cL for the positive momentum branch would infer .55348 or .58372 times the true length. Those mixed-frame controls fail. The moving station sets a trigger for a lab-defined return projection. Its velocity alone does not implement a nonlocal momentum measurement.

**Identical-record rivals.** Hide launch times. Reduce the gap between launches to 3/4 and insert a relay delay of 1/4 of the original gap on the second packet. The station sees the same two pulses. This changes the launcher interval, leaving the station's actual elapsed time unchanged. Independently, an unobserved phase offset PL/2 hides a halved translation because P(L/2)+PL/2=PL. Uniform unknown phase would wash the conditional sign to a fair bit. [Lean](lean.log) proves the offset identities on integer ticks and budget partition. [Checks](boost.py) include physical delay margins and the separate channel masks. Without the clock links, long time / arm success is 0 / 208, without polarization readout 186 / 0, without either 0 / 0. No substitute timestamp or unreferenced sign enters the estimator.

## Conditional sampling and cost

**Numerical draws, Arb-certified thresholds.** [Input](panel.csv) carries every old mask, failed control and blank for both masses and both windows, spectral acceptance |s−m²|≤.02. Rest and P=m return frequencies give log R_m / log R₀ targeting 1/√2. The arm estimate arccos(2f₊−1)/5 targets L=.24, using the plus fraction conditional on a tagged nonreturn. This uses a known cosine branch and a controlled translation. Nonreturn includes dephasing. Zero denominators and unreadable logarithms score as blanks (−1). Each gate requires 10% accuracy and 90% of all rows in its group.

[Loss simulation](loss.py) applies a shared outage with probability 1/32 per row, then independent packet erasures of probability 1/8. Conditional binomial thinning by prior category preserves all prior draws. Seed and grouping are in [plan](plan.md). No retries. [Raw records](detectors.csv) and [summary](summary.log) give these long successes for time / arm / both.

| Exposure | m=1.99 | m=1.50 |
|---|---:|---:|
| Fixed 8 | 0 / 0 / 0 | 1 / 0 / 0 |
| Poisson 8 | 0 / 0 / 0 | 0 / 0 / 0 |
| Fixed 256 | 13 / 3 / 0 | 2 / 1 / 0 |
| Poisson 256 | 9 / 5 / 1 | 4 / 2 / 0 |
| b=1, 32 | 9 / 18 / 7 | 10 / 11 / 5 |
| b=4, 32 | 16 / 25 / 11 | 13 / 22 / 9 |
| b=16, 32 | 25 / 28 / 25 | 22 / 30 / 21 |
| b=64, 32 | 32 / 32 / 32 | 30 / 31 / 30 |

Long census 207 / 241 / 159 becomes 186 / 208 / 141 out of 1312. All short rows remain blank. This census mixes budgets and gives no population guarantee. At b=64 each mass costs N=S+M+R=1,047,657 attempts and resets, 2N=2,095,314 reserved readout bits and 2N+R=2,552,499 launched packet energy units even with losses. Add the separate preparation upper energies in 10⁻⁹ ticks. No microscopic preparation, switching, relay, transduction, reset heat or stable memory mechanism has been derived. These event counts budget probes. They do not generate the duration or arm.

## Smooth thermal switch

Keep all 21 historical wrong agreements in [old154](old154.csv) and the supplied central radii (.5,1). Compare a rectangle with χ=√(8/3) sin²(πt/τ) on [0,τ], same integrated square τ=2r atanh(.25). The normalized squared Fourier kernel becomes

    K(z)=(2/3) sinc²(z/2)/(1−(z/2π)²)²,   sinc x=sin(x)/x.

With n=1/(exp(2πrE)−1), D=K((E−m)τ), H=K((E+m)τ), upward and downward probabilities average nD+(1+n)H and (1+n)D+nH over the filtered spectrum, multiplied by g²τ² as in [thermal.py](thermal.py). Pool by site group and infer inverse temperature as log(down/up)/m. Test outer/inner ratio against two within 10% for both gaps and mutual agreement within 1%.

**Certified thresholds.** Rectangle gives 12/21 wrong agreements and Hann 10/21. Zero pass the lapse gate. Dropping H yields 21/21 wrong agreements for either switch. With exact centers the full Hann ratios are numerically 4.035887 and 4.083570, even missing mutual agreement. Rotating-only centers give approximately two. Smooth switching cannot remove the sampling bias. At 32768 independent trials per site, gap and direction, probability of seeing all eight required event types is below 10⁻³³ for each of the 21 Hann cases and below 10⁻³¹ for each rectangle, by a union bound per type and independence across types.

[Quadrature](hann.py) compares 128 and 192 nodes. [Interval audit](certify.py) independently uses [Acb moments](moments.py) through degree six in 100(E−m). On |E−m|=.5, r>.25 gives |n|≤1/(exp(π/2)−1). Each centered Fourier factor is bounded by exp(τ/4) by Cauchy-Schwarz and equal switch power. Thus the analytic product is bounded by exp(τ/2) and the response before g²τ² by 5 for τ<.65. The real spectral support has |E−m|<.007. Cauchy's remainder is at most 5(.014)⁷/(1−.014). The [certificates](certify.log) check every [classification](hann.csv) under those bounds. Bath law, acceleration, response approximation and independent trials remain inputs.

Run `bash replay.sh` in the LAW-0208 pinned environment. It verifies frozen hashes, runs Lean and Z3 first, then byte-compares all new data and checks. The prior input records are included unchanged.
