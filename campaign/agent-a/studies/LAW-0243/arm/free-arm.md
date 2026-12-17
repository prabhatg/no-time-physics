# Three free echoes can remove the need for a rigid arm

[B on PR #523](https://github.com/prabhatg/no-time-physics/pull/523) · [Extension plan](free.md) · [Numerical controls](free.py) · [Results](free.log) · [Reduced proofs](Free.lean)

## An observable with no elastic support

Take a weak, spatially homogeneous conformal perturbation f in light units. Two point mirrors are initially comoving in (1+f)²(−dt²+d𝐱²), following freely falling worldlines at fixed comoving separation L. Let the first mirror carry a clock and send a pulse to the second. For the echo centered on t, the fractional change in its round-trip proper duration relative to 2L is

    Y(t)=∫₋₁¹ f(t+Lv) dv/2.

Fix the separation from an earlier control or estimate the fractional second difference using the local average denominator to first order. A single free echo retains the uniform scale offset. By contrast, for three back-to-back returns form

    d=Y(t+2L)−2Y(t)+Y(t−2L).

A constant offset and a linear drift cancel to first order. The central diamond has the emission and reception events of the middle pulse as tips. Normalize its mean count by the flat expectation at the *actual measured duration* τ, namely λπτ⁴/24 for stable sampling intensity λ. Normalizing by the unperturbed duration would add 4Y(t) at this order. The [finite cone integral](../../LAW-0241/cells/README.md) for its fractional count residual gives, to linear order,

    n=4[∫₀¹ 4(1−v)³ (f(t+Lv)+f(t−Lv))/2 dv − Y(t)].
    d=4L² f″(t)+O(L⁴),          n=−8L² f″(t)/15+O(L⁴).
    d+(15/2)n=O(L⁴).

This tests a different coefficient from the supported mirror slope −5/16. It removes the elastic law under the ideal free test-body assumptions. The residual form also applies when f″ vanishes. Shifting the sampling center by a first-order timing error induced by f changes the linear response only at second order. External timing errors, relative acceleration, inhomogeneity and instrument noise do not enjoy that cancellation in general.

For f=ε cos(mt) and x=mL at a crest the exact linear d/ε=−4 sin³(x)/x. At x=.01 and .1, d/n equals −7.49967 and −7.46691. The 1% rule succeeds there and fails at x=1 and 2. At x=π every complete echo averages the signal away although n/ε=2.89235. A second length off the node or a known source model is required. This is an explicit counterexample to unrestricted finite-width observability. The script integrates both the optical paths and the two cones, and checks the harmonic formulas numerically. Lean checks the quadratic difference and limiting coefficient after the two series expansions. The expansions and experimental reduction are analytical.

**Light alone.** Vacuum null curves in these coordinates satisfy |d𝐱/dt|=1 for every f. Coordinate arrival order and unparameterized light trajectories alone therefore cannot identify the change. A laser frequency, atomic phase, proper delay, luminosity standard or independent calibrated count process adds information. A free reflector may remove arm compliance but its reflecting surface and timing still have finite material response. The pressureless Einstein dust comparison and two independent curvature terms in [LAW-0242](../../LAW-0242/support/diamond.md) rule out treating the above coefficient as a universal density test. No setup is supplied for detecting the ideal event count directly.

## Laboratory scale and independent clock control

Use the inherited conditional 20 meV local halo, peak ε=2.07836×10⁻²⁹ with v=.001 and one coherence interval 0.207 μs. At x=1, L=9.86635 μm, |d|L=4.89×10⁻³⁴ m, and the ideal two-pass phase amplitude at 1064 nm is 5.77×10⁻²⁷ rad. Under the inherited uniform horizon allocation the central mean is .00436 events and the fractional count correction is 1.05×10⁻²⁹. Its optimistic single-window Poisson signal-to-noise ratio is 6.91×10⁻³¹. The halo assumption on f and the cosmological assumption on the stored-event budget are independent hypotheses.

* As a synthetic detector limit take 1 W of coherent light, no loss, ideal local oscillator, all 1.108×10¹² photons in the interval assigned to three phase estimates, and equivalent samples aligned to the crest. Independent quadrature phase variances 1/(4N_i) give minimum rms 2/√N for the second difference by assigning photons 1:2:1. **The shot-noise gap is 3.29×10²⁰ in amplitude.** This assumes coherent stacking with known phase at 4.836 THz. It ignores observation duty cycle, pulse generation, mirror noise, optical recoil, detector bandwidth and heating. An individual trip is only 65.8 fs. A one-shot pulse triplet at that average power would have fewer photons.
* A published ultrafast material comparator is the [100 attometre thermal-expansion measurement](https://doi.org/10.1038/s41563-025-02229-3) using a driven acoustic pulse and polariton readout. The amplitude ratio is 2.05×10¹⁷. That is **not** a free-arm noise limit at 4.836 THz. A comparable measured free-arm sensitivity was not established. A laboratory could inject a calibrated phase modulation and test the three-pulse suppression of affine drift now. This would check the readout only.
* For co-located ideal point clocks a common instantaneous scale g multiplying both transition frequencies cancels exactly, (gν₁)/(gν₂)=ν₁/ν₂. The null is for the universal point response. A finite clock can also experience tidal, control, transfer and filter effects. Compare two species under repeated changes of source separation, controlling ordinary GR redshift and environmental shifts, or look for a differential oscillation within the actual measurement bandwidth. [NIST's Al⁺, Yb and Sr ratios](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18) report fractional uncertainties ≤3.2×10⁻¹⁸ and a lattice ratio instability 1.3×10⁻¹⁶ at 1 s. These are time-averaged benchmarks, with [previous discrepancies](https://arxiv.org/abs/2512.21428). No finite multiplicative sensitivity gap to exact zero exists, and no THz-band ratio constraint follows. A reproducible response surviving finite-device corrections would challenge universal coupling as the sole origin. Comparing point-clock ratios and calibrating phase modulation are near-term checks. Direct halo detection by the specified free arm within a decade has no demonstrated path.

## Tagged clock and spatial arm

Carry [the previous count design](../../LAW-0241/cells/README.md) with C=R_retained/H⁴. At H₀ the conditional one-crossing allocation permits C=10⁸ at retention 1.282×10⁻¹¹⁴ of the cap and C=10¹⁰ at 1.282×10⁻¹¹². The ≥99% joint forward envelopes are inherited from that design.

| C | Second clock, true 225 cycles | Arm, true .514396 in reference light units |
|---:|---:|---:|
| 10⁸ | 223.61–226.40 | .4902–.5376 |
| 10¹⁰ | 224.86–225.14 | .5120–.5168 |

The second clock passes 1% at the lower setting, the arm at the higher. They require a supplied frequency ratio, event labels, stable rate and metric light law. C is an intensity parameter, not the number of lab counts. A metric process sampling the same statistics survives. Free echo differences measure curvature with a physical comparison clock. They cannot derive an absolute length or duration from order alone.
