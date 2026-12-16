# What a prepared unstable state actually measures

**A pole does not specify a clock.** Two preparation windows on the same propagator give shallow rest return probabilities of .508 and .924 at the same closure. With the wider window the long moving clocks pass their 10% gates. Narrowing it makes all of them fail. The independent spatial phase is set by the preparation. The clock and ruler information do not transform as a Lorentz vector.

[Forecast](plan.md) · [Frozen sources](freeze.sha256) · [Review #451 extension](review.md) · [Spectral returns](spectrum.csv) · [Panel](score.log) · [Thermal](bath.log) · [Lean](Return.lean) · [Z3](check.py) · [Replay](replay.sh)

## Upper-lip spectral preparation

**Analytical reduction.** Use the [LAW-0207 local line](../../LAW-0207/action.md) with μ=.5, U=20, the old screened coupling, Z=0, and c=Re Π(n+i0), n=m². Both masses are separately calibrated. Use the charged cut, light, mixed and heavy vector cuts, and the on-shell triangle in [the original implementation](pole.py). No new vertex corrections from the parent checkpoint enter this control. For F=Π−c on the upper lip, prepare spectral probability

    dμ_w = 1{|s−n|≤w} Im[−1/F(s+i0)] ds / Z_w,
    Im[−1/F] = Im Π / [(Re Π−c)²+(Im Π)²].

Z_w normalizes to one. The source profile is a rectangular **probability** acceptance in squared mass, common to all momenta. It absorbs any additional phase-space factors in setting the state. In the one-excitation spectral Hilbert space the return probability is

    R_P(t) = |∫ exp{−it[√(s+P²)−√(n+P²)]} dμ_w|².

This is a projection back onto the prepared state at an externally chosen closure. Orthogonality includes dephasing into other modes. **A nonreturn is not a measurement of irreversible radiation.** Rates inferred by taking logs need not be constant. A sharp window requires frequency selection and potentially long preparation. No supply of infinitely sharp preparations within a short gate has been established.

**Certified conditional integrals.** [Acb integration](measure.py) uses s=n±r². Continue the upper-lip real and imaginary parts separately. The mixed-channel square root at n=2.25 factors as r/√(s−B) on either side with the appropriate branches. Below threshold write atan(y/h)=π/2−atan(h/y). Rationalize the energy difference to control subtraction. [Independent quadrature](spectrum.py) calls the inherited cut formulas directly at 192 Gauss nodes per side. All probabilities agree within 5×10⁻¹¹ numerically. The CSV stores midpoint ticks at 10⁻¹² for Z and R and 10⁻⁶ for the ratio. Interval comparisons decide the 10% gates, including small short-time logs.

The moving score is log R_P/log R₀ divided by d=m/√(m²+P²), inherited from the exponential clock. Short time is .96, T₀=log(2)/.00011638≈5955.896. No fit at the halfway point.

| m | w | Rest at .96 | Rest at T₀/2 | Rest at T₀ | Score at T₀, P=m | P=5 | P=6 | P=8 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1.99 | .02 | .999999832 | .718730 | .507623 | .98836 | .96682 | .94902 | .92123 |
| 1.50 | .02 | .999999851 | .802642 | .639271 | .99346 | .96499 | .94955 | .91978 |
| 1.99 | .0004 | .999999998 | .980624 | .924484 | .70557 | .36840 | .31357 | .24041 |
| 1.50 | .0004 | .999999998 | .978226 | .915803 | .70767 | .28776 | .24289 | .18456 |

For bounded energies the independent-pair cosine expansion gives 1−R=Var(E_P)t²+O(t⁴). Over a narrow band the variance ratio tends to d². This explains the short-time score near d. All short moving tests miss. Even at the intermediate closure the broad P=8 scores .861 and .858 miss. [Aging rival](aging.py) replaces t between .96 and T₀ by t+4(T₀−.96)u²(1−u)², u=(t−.96)/(T₀−.96). It preserves both endpoint laws and endpoint slopes. At the independent midpoint the broad rest probabilities differ by .11493 and .08671. A midpoint classifier on independent return bits needs at most 559 and 982 copies respectively for summed error ≤.05 by Hoeffding. This rivals the effective time standard through a modulated evolution, not an alternative isolated Hamiltonian.

## Which reading is cheaper?

The [same three records](../../LAW-0207/info/README.md) are return or nonreturn with ancillary sign ±. A controlled translation by ±L/2, L=.24, of a superposition of momenta ±P sets conditional plus probability (1+cos PL)/2. Total momentum is the translation generator. At fixed P it is independent of s. Use the same internal-state return test in each momentum component without resolving its sign. The ancilla marginal carries the phase even without the evolution. No argument that decay creates the length reading follows. An unknown linear phase offset exactly imitates a different arm. The inverse additionally assumes a known first cosine branch.

**Certified algebra and intervals.** With fixed P, log-duration and log-length Fisher entries are (tR′)²/[R(1−R)] and (1−R)(PL)². The cross term vanishes. They are information about parameters of a measurement, not spacetime displacements. For the old exponential with x=ΓdT₀ the equality is PL=x/[2 sinh(x/2)]. Thus x small gives momentum near 1/L. The right side grows more slowly than P here since its logarithmic derivative is (1−d²)[(x/2)coth(x/2)−1]<x/2<1. [Results](cross.log) for the old model and [Acb signs](roots.log) for the new one give:

| Mass | Old P | Old P/m | Old rapidity | Old equal affinity P | Prepared P bracket |
|---|---:|---:|---:|---:|---:|
| 1.99 | 4.151120 | 2.085990 | 1.481443 | 3.879803 | 4.14523…4.14524 |
| 1.50 | 4.162539 | 2.775026 | 1.744796 | 3.911886 | 4.20874…4.20875 |

The affinity column compares the earlier 25% alternatives before integer rounding of necessary sample counts, not exact minimum budgets. Doubling L moves the old Fisher roots to 2.06337 and 2.07719. Neither raw momentum nor rapidity is universal. [Numerical scan](cross.py) differentiates inside the new integral at T₀ and checks 128 and 192 nodes. [Endpoint certificates](roots.py) enclose a crossing, without excluding other roots. The old information difference of squares changes sign from P=1 to 8, as does the difference of squared binary lower bounds. [Z3](cross.py) verifies the necessary Lorentz norm identity, violated by both pairs. Varying P at fixed laboratory arm and closure changes the preparation. This directly rejects treating these costs as vector components and says nothing against a fundamental metric.

## The old preparations

**Numerical draws with interval-checked decisions.** [All 2624 rows](panel.csv) reuse all masks, seeds and triggers. S and M launch rest and P=m copies. E, or the ladder union of tags, launches P=5 copies. The recorded numbers of available events are budgets, not evidence of these new preparations. The two-dimensional control also supplies only budgets. [Sampler](panel.py) uses spectral returns rounded to 10⁻¹². [Checks](score.py) independently invert the empirical logarithm and the cosine. No trials without a tag or without a readable logarithm are removed. Below, entries are time / arm / both at T₀.

| Budget | Shallow | Deep |
|---|---:|---:|
| Fixed 8 | 0 / 0 / 0 | 0 / 0 / 0 |
| Poisson 8 | 0 / 1 / 0 | 0 / 0 / 0 |
| Fixed 256 | 7 / 5 / 0 | 9 / 0 / 0 |
| Poisson 256 | 16 / 9 / 1 | 6 / 2 / 0 |
| b=1, 32 | 10 / 20 / 8 | 10 / 17 / 8 |
| b=4, 32 | 15 / 29 / 13 | 18 / 30 / 17 |
| b=16, 32 | 29 / 32 / 29 | 24 / 32 / 24 |
| b=64, 32 | 32 / 32 / 32 | 31 / 32 / 31 |

All short preparations in this realization yield no tag. At b=64 the sampled joint scores clear 90% for both masses. The 1,047,657 copies per depth require initial energy between 3,729,710 and 3,736,995 shallow, or 3,341,560 and 3,350,722 deep from the spectral endpoints. Recorded costs are outward ticks of 10⁻⁹. No identification of all tagged energy with emitted energy. Ancilla preparation, timed measurement, interrupted evolution, resetting, acceleration and support remain additional work.

## Finite switching on accelerated sites

**Assumed local oscillator spectrum.** Use the primary prepared measure as a filter on proper frequency E=√s at each old H event. The same generated station radii r and rectangular exposure τ=2r atanh(1/4) are supplied. Take n_B=1/(exp(2πrE)−1), D=sinc²[(E−m)τ/2] and H=sinc²[(E+m)τ/2], with sinc x=sin(x)/x. First-order transition amplitudes integrated over the gate give the second-order response

    p↑ = g²τ² ∫ [n_B D + (1+n_B)H] dμ,
    p↓ = g²τ² ∫ [(1+n_B)D + n_B H] dμ.

Fix g²=Γ/[2π(dμ/dE)(m)] by a long-window vacuum golden-rule calibration to the earlier leading Γ of each depth. These are two independent calibrations. This rule does not derive the accelerated Wightman function from the gauged theory. Switching can provide the energy needed for upward transitions even in vacuum. The comparison setting H=0 removes the counter-rotating amplitude and is not justified by a long-window limit here.

Pool each direction at a station before forming log(Σp↓/Σp↑)/m. Both far/near ratios must be within 10% of two and their spread below 1%. [All rows](thermal.csv) · [Results](bath.log) · [Arb verification](enclose.log).

| Poisson panel | Readable ideal rates | Agreements | False agreements | Both gates |
|---|---:|---:|---:|---:|
| 256, full response | 205 | 174 | 169 | 5 |
| 256, H=0 | 205 | 66 | 46 | 20 |
| Previous 154 wrong, full | 154 | 133 | 129 | 4 |
| Previous 154 wrong, H=0 | 154 | 54 | 38 | 16 |
| Review #451's 21 still wrong, full | 21 | 12 | 12 | 0 |
| Same 21, H=0 | 21 | 21 | 21 | 0 |

The 21 are identified by the prior [per-ID ledger](old154.csv). With switching, nine now disagree and twelve remain false. **None is repaired.** Independent central probes at r=.5 and 1, with no aperture mixing at all, give ratios 4.12745 and 4.13426. They agree and are wrong. At short τ the vacuum and counter-rotating contributions nearly cancel in the log ratio, whose leading nonzero term is proportional to τ². The doubled duration therefore biases the ratio toward four. Dropping H at the centers gives about two, but needs over 7×10¹⁴ preparations at the far center for 90% probability of just one shallow upward event. The spatially distributed stations still differ from center readings, and the center is an extra reference.

**Certified conditional gates.** [Numerical quadrature](thermal.py) first checks both resolutions. The [independent enclosure](enclose.py) uses interval [moments](moments.py) of [100(E−m)]^j through j=6. Each thermal kernel is analytic for |E−m|≤.5. There Re E≥1, so |n_B|≤1/(exp(π/2)−1). The integral form of sinc bounds each squared magnitude by exp(.65/2). Thus 3 bounds either kernel. Actual |E−m|<.007, so Cauchy's remainder is bounded by 3(.014)⁷/(1−.014). All reported integer decisions agree. For 32,768 independent preparations per site, direction and gap, each needed sign has probability at most min(1,32768 Σp) of appearing. Multiply the eight bounds under independence. The mean chance of even this much information on the Poisson 256 panel is below 10⁻²⁹ with switching and 10⁻⁴³ without the counter-rotating term. This finite budget does not license identifying exact rate ratios with measured counts. No thermalization dynamics or absolute scale follows.

Run `bash replay.sh` with the pinned parent environment. The original exponential and Markov controls remain in [LAW-0207](../../LAW-0207/order/README.md). The copied trial script preserves the original seeds. The new sampler is panel.py. No physical observations or uniqueness claim are involved.
