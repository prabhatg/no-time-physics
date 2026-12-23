# Measurements ranked by what they can decide

These are exploratory protocols. No apparatus data or quotes were obtained. Resource numbers are planning estimates for an equipped lab.

## 1. A four-terminal test of emergent distance

**Hypothesis tested.** All six reciprocal optical ranges between four identical stations read one common multiple of effective resistance on a single passive network. Neither a gravitational-only distance with independent optics nor emergent distance in general is subject to this test.

Place four identical ranging heads near the corners of a 2 m square. Each head has a common surveyed center for transmission and retroreflection. Use two-way phase or pulse delays. Measure all six distances without imposing right angles or inferring diagonals from coordinates. Calibrate turnaround offsets separately at two known lengths. Reverse each path and interchange heads, rotate the apparatus, and check thermal drift, refraction, reflected paths, motion and directional offsets. Use identical stationary masses if testing the pair conversion. Log all failures. Use a single length scale fixed before the scan. Keep the six primary ranges free in the analysis. No Euclidean position fit.

Take 16 independent blocks, each a randomized complete scan. Use units of the fixed nominal side. Assume Gaussian errors on each block's six ranges with marginal SD ≤0.004, arbitrary within-block covariance, and calibrated total bias ≤0.002 on each mean. Include common calibration errors in that bound. A block with lost or ambiguous returns invalidates the primary test. Use simultaneous intervals of half-width $0.005+0.002=0.007$ around the six means. Reject the shared resistance rule if all four side intervals lie in [0.99,1.01] and both diagonal intervals lie above 1.37. The [grounded network inequality](geometry.md) excludes every point in this box.

* The two-tailed union bound on noise exceeding 0.005 in any mean is $12\Phi(-5)=3.44\times10^{-6}$. This bounds false rejection under the stated bias model. A positive four-cycle control has sides 1 and diagonals 4/3. A vanishing-noise square control gives sides 1 and diagonals √2.
* Power for a perfect Euclidean square requires all four side means within 0.003 of one. It is **not** given by interval coverage. With maximum bias 0.002 the remaining margin is only 0.001. To make a high-power design, require bias ≤0.00025 and SD ≤0.003 per block before data taking. Retain the original interval and rejection box. Now each side has at least 0.00275 margin (3.667 standard errors), and each diagonal has more than 40. The joint failure bound is below 0.0011. The code separately reports coverage and power. A misaligned square can reduce power, without changing the rejection bound.
* A high result rejects the proposed identity of optical and resistance distance. This is intentionally a stringent consistency test for an already implausible geometry. Agreement with a Euclidean square cannot distinguish the large-scale visit rule from ordinary geometry.

Allow USD 1k–5k for fixtures, reflectors, calibration and logging if suitable optical ranging hardware is available. The experiment does not resolve a microscopic clock or detect gravitational dissipation.

## 2. Test the hidden clock assumption on the bench

Build two matched switched-capacitor networks with one common reset or m independent staggered stores. Set identical static susceptibility. Use $m=16$, a 1 kHz update strobe and drive the equilibrium target sinusoidally at 62.5 Hz. Log incoming and outgoing voltages, charge, work at the source and energy dissipated in resets. Use an independent monitor for switching energy. For each linearized store with energy cost proportional to the square of the change, average over drive phase. With $z=\omega h$ the split/common power ratio is

$$
\frac{1-\cos(mz)}{m(1-\cos z)}.
$$

At the chosen frequency the split bank revisits the same phase, so the numerator is zero while common loss remains positive. At low frequency the ratio approaches 16. Repeat at off-null frequencies and sweep the phase to bound aliasing, jitter, finite settling and parasitic loss. This tests whether counting staggered reset opportunities fixes physical dissipation. It is an analogue and carries no evidence for gravity. Estimated incremental USD 0.5k–3k with source and digitizer.

## 3. Test the new gravitational channel

Pulsar timing is the cheapest discriminator of the area model and has already disfavored it. The most promising discriminator for V is secular circularization at extreme mass ratio. Use an eccentric inspiral injection with the parameters in [the forecast](timing.md). Compare GR alone, GR with V, and a general radial loss amplitude. Require a joint fit for mass, spin, environment, inclination, harmonics and calibration. The observable is the coupled eccentricity and period drift after subtracting ordinary losses. Failure to recover a blinded injection invalidates the sensitivity claim. A target single Gaussian discriminator needs model separation of 4.653 standard errors for 1% size and 99% power with known nuisance parameters. No instrument has been shown here to meet that target. A relativistic waveform implementation is likely a multi-month research effort.
