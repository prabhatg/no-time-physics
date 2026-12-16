# A finite observation and an arbitrarily light source

[Independent proof and instrument](infrared/README.md) · [Two-port controls](checks.py) · [Exposure calculation](field.py)

The [parent bound](../LAW-0229/force.md) uses E=(−P+332H−20176J₃)/2835+C(1/64)/64. The definition of C requires the local slope c₁. If w and the compensating contact shift are unbounded, no uniform finite upper confidence limit follows from noisy record-only signals with finite drive budget and horizon. The adaptive proof and the finite aperture moment calculation are in the linked module. A very light pole can leave a finite force but negligible transient after the local slope shift. Even access to the in-pulse response need not resolve it.

**Independent calibration cost.** If a calibrated test supplies four reduced readings directly with unit sub-Gaussian noise and independent trials, use radius √(2 log(160)/n) for each. The four simultaneous intervals cover with probability at least .95. The [calculations](field.log) show how much the instrument matters for .1% and .01% fractional budgets respectively.

| Absolute signal in detector units | Trials per input at .1% | At .01% |
|---|---:|---:|
| Unit normalized | 10,150,348 | 1,015,034,764 |
| J₃≈.00189014 | 2.842×10¹² | 2.842×10¹⁴ |
| q²C≈.00015830 at q=1/64 | 4.051×10¹⁴ | 4.051×10¹⁶ |

These are rounded up design costs with the baseline and contact already known. Estimating a residual by subtracting two uncertain numbers requires their covariance and independent control of the prompt channel. A zero-frequency finite difference cannot uniformly calibrate X′(0) or X″(0) in the gapless class. We replace that step with a different physical reading rather than claiming such a calibration.

**Compact mixed protocol.** A trusted derivative drive and an absolute metric response suffice for an alternative. Convolve four truncated exponential rise densities of durations 5,10,20,40 in model units. Drive with the cumulative rise, then weight the in-drive reply by twice its derivative. A single pole at k=0 yields |p̂(√s)|². At spatial momentum k it yields k²/(s+k²)+s|p̂(√(s+k²))|²/(s+k²). Positivity, the Fourier formula and convexity give a lower bound of 1/L(s), L=∏(1+a²s), a=1,2,4,8. This dominates the fractional force kernel at b≥20. The [full proof](infrared/README.md) includes compact spatial smearing and arbitrary adaptive controls. For the earlier five-mass example the .01-radian budget passes with spatial rms K=.01, 75 units of time and 46,575,291,005 independent trials at calibrated unit noise. The .1 case fails certification. An unknown local bias of 10⁻⁴ is enough to destroy this guarantee.

## Extension to the signed tree

A mixed path in the metric tree need not have positive residues. Subtracting massless exchange, write dᵢⱼ(s) for the residues of the gravitational propagator itself. Calibrate the known massless prompt term of qDᵢᵢ, including its sign. It contributes exactly one in the normalized cumulative-rise reading. With that term removed, measure Yᵢ=∫H(s) dᵢᵢ(s) at each endpoint using its *own* local ports. H is the positive kernel above. For a common set of calibrated mode shapes, positivity of the residue matrix and Cauchy–Schwarz imply

    |∫ k(b√s) dᵢⱼ(s)| ≤ ∫ H(s) √(dᵢᵢ(s)dⱼⱼ(s)) ≤ √(YᵢYⱼ).

The density notation uses a common dominating measure. Different spatial profiles also work if their respective lower bounds on the kick kernel hold, by applying Cauchy–Schwarz with the kick itself first. Include measurement uncertainty using simultaneous nonnegative upper endpoints. No assumption of a positive mixed sign is necessary. A signed cross reading by itself can vanish while the diagonal force remains large. This answers the practical issue introduced by opposite site assignment.

For the fitted tree, k=0 and the same rise, [the output](checks.log) is 8.519×10⁻⁷ on either diagonal and −3.428×10⁻⁸ across leaves. The diagonal upper bound gives at most 7.093×10⁻⁶ radians with the parent's 4.004 log 8 multiplier. These values already use the gravitational weights, so no additional g² factor belongs here. Interacting clocks, finite synchronized drive sources, stress of transducers and a secure prompt calibration are still required. The [readout rival](readout/README.md) demonstrates the cost of trusting the wrong location in the detector.
